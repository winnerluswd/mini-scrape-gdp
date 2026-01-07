# scrape_gdp.py
import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"

def scrape_table(url):
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    r = requests.get(url, headers=headers, timeout=15)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")
    table = soup.find("table", class_="wikitable")
    rows = table.find_all("tr")
    records = []

    for row in rows[1:]:
        cols = row.find_all(["th", "td"])
        if len(cols) >= 2:
            country = cols[0].get_text(strip=True)
            gdp = cols[1].get_text(strip=True)
            records.append({
                "Country": country,
                "GDP_raw": gdp
            })

    return pd.DataFrame(records)

if __name__ == "__main__":
    df = scrape_table(URL)
    df.to_csv("data/gdp_raw.csv", index=False, encoding="utf-8")
    print("Saved data/gdp_raw.csv — rows:", len(df))
