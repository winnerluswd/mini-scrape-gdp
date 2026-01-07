# clean_and_analyze.py
import pandas as pd
import re

def clean_gdp_value(s):
    if pd.isna(s):
        return None
    s = re.sub(r"\[.*?\]", "", str(s))
    s = s.replace(",", "").replace("—", "").replace("–", "").strip()
    try:
        return float(s)
    except:
        return None

def clean_country_name(s):
    if pd.isna(s):
        return s
    # remove bracket footnotes like [1], [n 1], etc.
    return re.sub(r"\[.*?\]", "", str(s)).strip()

if __name__ == "__main__":
    df = pd.read_csv("data/gdp_raw.csv")

    # Clean country names and GDP values
    df["Country"] = df["Country"].apply(clean_country_name)
    df["GDP_value"] = df["GDP_raw"].apply(clean_gdp_value)

    # Remove aggregate rows like 'World'
    df = df[~df["Country"].str.lower().isin(["world", "total", "global", "region"])]

    # Drop rows without numeric GDP
    df_clean = df.dropna(subset=["GDP_value"]).copy()
    df_clean = df_clean.sort_values("GDP_value", ascending=False)

    df_clean.to_csv("data/gdp_clean.csv", index=False, encoding="utf-8")

    print("Cleaned rows:", len(df_clean))
    print("\nSummary statistics for GDP_value:")
    print(df_clean["GDP_value"].describe())

    print("\nTop 5 countries by GDP:")
    print(df_clean[["Country", "GDP_value"]].head(5))
