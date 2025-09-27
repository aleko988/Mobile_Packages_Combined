# Mobile Packages Combined

This project combines mobile data package prices from three Georgian telecom providers — **Globalcell**, **Mobinex**, and **Roamingo** — into a single Excel file for easy comparison.

---

## 🗂 Project Overview

The script loads previously scraped Excel files from each provider and performs the following tasks:

1. **Normalize country names**: Handles variations in country names (e.g., "აშშ" → "ამერიკა").
2. **Standardize GB packages**: Converts all package sizes to a consistent format (1გბ, 2გბ, …, Unlimited).
3. **Merge provider data**: Combines Globalcell, Mobinex, and Roamingo into one table.
4. **Add blank separators**: Inserts a blank column after each GB group for readability.
5. **Save combined file**: Outputs the final table to `combined_all_providers.xlsx`.

---

## 📂 Files

- `combine.py` – Python script to merge and process the data.
- `mobinex_packages_wide.xlsx` – Scraped Mobinex packages.
- `roamingo_packages_full.xlsx` – Scraped Roamingo packages.
- `globalcell_packages.xlsx` – Scraped Globalcell packages.
- `combined_all_providers.xlsx` – Final combined Excel file (generated after running the script).

---

## ⚡ How to Run

1. Install required Python packages if you haven't:

```bash
pip install pandas openpyxl
