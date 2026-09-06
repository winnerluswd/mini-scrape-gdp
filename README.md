# GDP Web Scraping & Data Processing Pipeline

A end-to-end Python data pipeline that retrieves nominal GDP data from the web, parses structured records from HTML, cleans and validates the extracted values, and produces an analysis-ready CSV dataset.

The project separates **data acquisition** from **data transformation**, providing a moving external web data through raw and processed stages.

## Pipeline

```text
Wikipedia GDP table
        |
        v
HTTP request (Requests)
        |
        v
HTML parsing (BeautifulSoup)
        |
        v
222 raw records
        |
        v
data/gdp_raw.csv
        |
        v
Cleaning + validation (Pandas / regex)
        |
        +-- remove citation annotations
        +-- normalize country names
        +-- normalize numeric GDP values
        +-- filter aggregate rows
        +-- discard non-numeric records
        +-- sort by GDP
        |
        v
213 cleaned records
        |
        v
data/gdp_clean.csv
