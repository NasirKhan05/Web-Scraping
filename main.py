
import requests
from bs4 import BeautifulSoup
import pandas as pd
from io import StringIO

# 1. Website URL
url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"

# 2. Request headers
headers = {
    "User-Agent": "NasirLearningProject/1.0 (educational scraper)"
}

# 3. Send request
response = requests.get(
    url,
    headers=headers,
    timeout=20
)

response.raise_for_status()

print("Connected successfully!")

# 4. Parse HTML
soup = BeautifulSoup(
    response.text,
    "html.parser"
)

# 5. Find all Wikipedia tables
tables = soup.find_all(
    "table",
    class_="wikitable"
)

print("Tables found:", len(tables))

# 6. Find our target company table
target_table = None

for table in tables:

    headings = [
        th.get_text(" ", strip=True)
        for th in table.find_all("th")
    ]

    heading_text = " ".join(headings).lower()

    if (
        "rank" in heading_text
        and "industry" in heading_text
        and "revenue" in heading_text
        and "employees" in heading_text
    ):
        target_table = table
        break

if target_table is None:
    raise ValueError("Company table not found!")

print("Company table found!")

# 7. Convert HTML table to DataFrame
df = pd.read_html(
    StringIO(str(target_table))
)[0]

# 8. Display extracted data
print("\nFirst five companies:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

# 9. Export CSV
df.to_csv(
    "output/us_largest_companies.csv",
    index=False
)

df.to_csv(
    "D:/BSSE Data/Atomata Theory/us_largest_companies.csv",
    index=False
)

# 10. Export Excel
df.to_excel(
    "output/us_largest_companies.xlsx",
    index=False
)

print("\nCSV and Excel files saved successfully!")

print(df.to_string(index=False))


df = pd.read_html(
    StringIO(str(target_table))
)[0]

# Print ALL rows and columns
print("\n========== COMPLETE COMPANIES TABLE ==========\n")

print(df.to_string(index=False))

print("\n==============================================")
print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))