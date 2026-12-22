"""Build the Olympics + schooling + population dataset.
Usage: python build_master.py <raw_folder> <output_folder>
Needs: pip install pandas pyreadr
"""
import sys, os
import pandas as pd
import pyreadr

raw, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)

# Cleaning log: every step is printed and saved with row counts
log = []
def step(msg):
    print(msg)
    log.append(msg)

# Olympic athletes
oly = pyreadr.read_r(os.path.join(raw, "olympic_athletes.rda"))["olympic_athletes"]
step(f"1. Loaded raw Olympic data: {len(oly):,} rows, {oly.shape[1]} columns")

n = len(oly)
oly = oly[oly["year"].astype(int) >= 1990].copy()   # schooling data starts in 1990
oly["year"] = oly["year"].astype(int)
step(f"2. Kept Games from 1990 onward (schooling data starts in 1990): removed {n - len(oly):,}, left {len(oly):,}")

text_cols = ["name", "team", "noc", "sex", "sport", "event", "season", "city_english", "medal"]
for c in text_cols:
    oly[c] = oly[c].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
oly["sex"] = oly["sex"].str.upper()
oly["noc"] = oly["noc"].str.upper()
step("3. Standardized text columns (trimmed spaces, single spaces, upper case for sex and country codes)")

oly["age"] = pd.to_numeric(oly["age"], errors="coerce")
n = len(oly)
oly = oly[oly["age"].between(10, 80) | oly["age"].isna()]
step(f"4. Converted age to a number; removed ages outside 10-80: removed {n - len(oly):,}")

n = len(oly)
oly = oly.drop_duplicates()
oly = oly.drop_duplicates(subset=["id", "year", "event"])
step(f"5. Removed duplicate rows (same athlete, Games and event): removed {n - len(oly):,}")

n = len(oly)
oly = oly[oly["noc"].notna()]
step(f"6. Removed rows with no country code (cannot be joined): removed {n - len(oly):,}")

# Physically impossible height or weight is set to empty, the row is kept
bmi = oly["weight"] / (oly["height"] / 100) ** 2
bad_h = (oly["height"] < 100) | (oly["height"] > 250)
bad_w = (oly["weight"] < 25) | (oly["weight"] > 250)
bad_b = (bmi < 12) | (bmi > 60)
bad = bad_h | bad_w | bad_b
oly.loc[bad, ["height", "weight"]] = float("nan")
step(f"7. Set height and weight to empty where impossible (height outside 100-250 cm, weight outside 25-250 kg, or BMI outside 12-60): {int(bad.sum()):,} rows")
oly["bmi"] = (oly["weight"] / (oly["height"] / 100) ** 2).round(1)

oly["medal_won"] = oly["medal"].notna().astype(int)
oly["medal"] = oly["medal"].fillna("None")
# One medal per country, Games, event and medal type, so team events are not counted per athlete
first = ~oly[oly["medal_won"] == 1].duplicated(["year", "season", "event", "noc", "medal"])
oly["medal_counted"] = 0
oly.loc[first[first].index, "medal_counted"] = 1
step(f"8. Blank medal set to 'None'. Athlete medals: {int(oly['medal_won'].sum()):,}, distinct country-event medals: {int(oly['medal_counted'].sum()):,}")

# Medal data from 2018 onward is incomplete (far fewer golds than events), so flag it
oly["medal_data_complete"] = (oly["year"] <= 2016).astype(int)
step("9. Added medal_data_complete (1 for Games up to 2016). From 2018 onward the source has fewer gold medals than events, so medal charts should use 1992-2016 or note this")

miss = oly[["age", "height", "weight", "bmi"]].isna().mean() * 100
step("10. Missing values kept empty, not filled (filling would invent data): "
     + ", ".join(f"{c} {v:.1f}%" for c, v in miss.items()))

# NOC to ISO3 (codes not listed here already match)
NOC2ISO = {
 'ALG':'DZA','ANG':'AGO','ANT':'ATG','ARU':'ABW','BAH':'BHS','BAN':'BGD','BAR':'BRB','BER':'BMU',
 'BHU':'BTN','BIZ':'BLZ','BOT':'BWA','BRN':'BHR','BRU':'BRN','BUL':'BGR','BUR':'BFA','CAM':'KHM',
 'CAY':'CYM','CGO':'COG','CHA':'TCD','CHI':'CHL','COD':'COD','CRC':'CRI','CRO':'HRV','DEN':'DNK',
 'ESA':'SLV','FIJ':'FJI','GAM':'GMB','GER':'DEU','GRE':'GRC','GRN':'GRD','GUA':'GTM','GUI':'GIN',
 'GUM':'GUM','HAI':'HTI','HON':'HND','INA':'IDN','IRI':'IRN','ISV':'VIR','IVB':'VGB','KSA':'SAU',
 'KUW':'KWT','LAT':'LVA','LBA':'LBY','LES':'LSO','LIB':'LBN','MAD':'MDG','MAS':'MYS','MAW':'MWI',
 'MGL':'MNG','MON':'MCO','MRI':'MUS','MTN':'MRT','MYA':'MMR','NED':'NLD','NEP':'NPL','NGR':'NGA',
 'NCA':'NIC','NIG':'NER','OMA':'OMN','PAR':'PRY','PHI':'PHL','PLE':'PSE','POR':'PRT','PUR':'PRI',
 'RSA':'ZAF','SAM':'WSM','SEY':'SYC','SIN':'SGP','SKN':'KNA','SLO':'SVN','SOL':'SLB','SRI':'LKA',
 'SUD':'SDN','SUI':'CHE','SVG':'VCT','VIN':'VCT','TAN':'TZA','TGA':'TON','TOG':'TGO','TPE':'TWN',
 'UAE':'ARE','URU':'URY','VAN':'VUT','VIE':'VNM','ZAM':'ZMB','ZIM':'ZWE','GBS':'GNB','GEQ':'GNQ',
 'KOS':'XKX','ROC':'RUS','EUN':'RUS','SCG':'SRB','TCH':'CZE','LIE':'LIE','MAR':'MAR','HKG':'HKG',
 'PRK':'PRK','KOR':'KOR','COR':'PRK','AHO':'ANT','ROT':'', 'EOR':'', 'AIN':'', 'IOA':'',
}
oly["iso3"] = oly["noc"].map(lambda n: NOC2ISO.get(n, n)).replace("", pd.NA)

# Our World in Data files: Entity, Code, Year, value
def find(name):
    """Accept both underscore and hyphen file names."""
    for n in (name, name.replace("_", "-")):
        p = os.path.join(raw, n)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"{name} not found in {raw}")

def load(name, col):
    d = pd.read_csv(find(name))
    d = d.rename(columns={d.columns[1]: "iso3", d.columns[2]: "year"})
    vals = d.columns[3:]
    d[col] = d[vals[0]]
    for v in vals[1:]:
        d[col] = d[col].fillna(d[v])
    return d[["iso3", "year", col]].dropna(subset=["iso3", col])

edu = load("schooling_both.csv", "schooling_both") \
    .merge(load("schooling_girls.csv", "schooling_girls"), on=["iso3", "year"], how="outer") \
    .merge(load("schooling_boys.csv", "schooling_boys"), on=["iso3", "year"], how="outer")
edu["schooling_gap"] = edu["schooling_boys"] - edu["schooling_girls"]
pop = load("population.csv", "population")

# Join on country and year (Games after the last data year use the latest year)
max_year = int(min(edu["year"].max(), pop["year"].max()))
oly["join_year"] = oly["year"].clip(upper=max_year)
m = oly.merge(edu.rename(columns={"year": "join_year"}), on=["iso3", "join_year"], how="left") \
       .merge(pop.rename(columns={"year": "join_year"}), on=["iso3", "join_year"], how="left")

# Derived fields
m["age_group"] = pd.cut(m["age"], [0, 17, 22, 27, 32, 40, 100],
                        labels=["<=17", "18-22", "23-27", "28-32", "33-40", "41+"])
m["education_band"] = pd.cut(m["schooling_both"], [0, 7, 10, 13, 30],
                             labels=["Low (<7 yrs)", "Medium (7-10)", "High (10-13)", "Very high (13+)"])
m["is_female"] = (m["sex"] == "F").astype(int)

# Join report for the cleaning log
step(f"11. Joined schooling and population on country and year. Final master file: {len(m):,} rows, {m.shape[1]} columns")
step(f"    Unmatched schooling: {m['schooling_both'].isna().sum():,} rows ({m['schooling_both'].isna().mean():.1%}), kept with empty values")
step(f"    Unmatched population: {m['population'].isna().sum():,} rows ({m['population'].isna().mean():.1%}), kept with empty values")
print("top unmatched codes:\n", m[m["schooling_both"].isna()]["noc"].value_counts().head(15))

m.to_csv(os.path.join(out, "olympics_education_master.csv"), index=False)

# Country-year summary for maps and scatter plots
cy = m.groupby(["iso3", "year", "season"]).agg(
    team=("team", lambda t: t.mode().iloc[0]),
    athletes=("id", "nunique"), medals=("medal_counted", "sum"), athlete_medals=("medal_won", "sum"),
    schooling_both=("schooling_both", "first"), schooling_girls=("schooling_girls", "first"),
    schooling_boys=("schooling_boys", "first"), population=("population", "first")).reset_index()
keys = ["iso3", "year", "season"]
fem = m[m["is_female"] == 1].groupby(keys)["id"].nunique().rename("female_athletes").reset_index()
cy = cy.merge(fem, on=keys, how="left")
cy["female_athletes"] = cy["female_athletes"].fillna(0)
cy["female_share"] = cy["female_athletes"] / cy["athletes"]
cy["athletes_per_million"] = cy["athletes"] / cy["population"] * 1e6
cy["medals_per_million"] = cy["medals"] / cy["population"] * 1e6
cy.to_csv(os.path.join(out, "country_year_summary.csv"), index=False)
step(f"12. Country-year summary: {len(cy):,} rows")
open(os.path.join(out, "cleaning_log.txt"), "w").write("\n".join(log))