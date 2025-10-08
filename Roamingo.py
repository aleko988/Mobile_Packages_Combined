import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# ---------- Setup Chrome ----------
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# ---------- Open countries page ----------
driver.get("https://roamingo.com/ka/countries")
time.sleep(5)

# ---------- Get all country links ----------
all_countries = driver.find_elements(By.CSS_SELECTOR, "div._countries-container_1um4m_14 a._country-card_1um4m_20")
# Skip regions
skip_names = ["აზია", "აფრიკა", "ოკეანეთი", "ჩრდილოეთ ამერიკა", "სამხრეთ ამერიკა",
              "ახლო აღმოსავლეთი", "ევროპა + თურქეთი", "გლობალური"]

country_links = [(c.find_element(By.CSS_SELECTOR, "span._country-name_1um4m_46").text, c.get_attribute("href"))
                 for c in all_countries if c.find_element(By.CSS_SELECTOR, "span._country-name_1um4m_46").text not in skip_names]

print(f"Total countries to scrape: {len(country_links)}")

all_data = []

def scrape_cards(country_name):
    """Scrape sim cards from current tab (GB or Unlimited)"""
    sim_cards = driver.find_elements(By.CSS_SELECTOR, "div._sim-cards_1d99c_46 > div")
    results = []
    for card in sim_cards:
        try:
            gb_elem = card.find_element(By.CSS_SELECTOR, "div._title_l4vzx_46")
            gb = gb_elem.text.strip()

            # Normalize unlimited
            if "ულიმიტო" in gb:
                gb = "Unlimited"

            # Get price
            try:
                price_elem = card.find_element(By.CSS_SELECTOR, "div._salePrice_l4vzx_92")
            except:
                price_elem = card.find_element(By.CSS_SELECTOR, "div._originalPrice_l4vzx_86")

            price_str = "".join([c for c in price_elem.text if c.isdigit() or c == "."])
            if not price_str:
                continue
            price = float(price_str)

            results.append({"Country": country_name, "GB    ": gb, "Price": price})
        except:
            continue
    return results


for idx, (name, link) in enumerate(country_links, start=1):
    print(f"\n➡️ Scraping #{idx} — {name} ...")
    driver.get(link)
    time.sleep(3)

    # ---------- Scrape GB tab ----------
    try:
        gb_button = driver.find_element(By.XPATH, "//button[contains(text(),'გიგაბაიტები')]")
        gb_button.click()
        time.sleep(2)
    except:
        pass
    all_data.extend(scrape_cards(name))

    # ---------- Scrape Unlimited tab ----------
    try:
        unlimited_button = driver.find_element(By.XPATH, "//button[contains(text(),'ულიმიტო')]")
        unlimited_button.click()
        time.sleep(2)
        unlimited_data = scrape_cards(name)
        if unlimited_data:
            print(f"   ✅ Found {len(unlimited_data)} Unlimited packages")
        all_data.extend(unlimited_data)
    except:
        print("   ⚠️ No Unlimited tab")

    # If no packages at all, fill empty placeholders
    if not any(d["Country"] == name for d in all_data):
        print("   ⚠️ No packages at all (filling empty row)")
        for gb_text in ["1 GB","2 GB","3 GB","5 GB","10 GB","20 GB","30 GB","Unlimited"]:
            all_data.append({"Country": name, "GB": gb_text, "Price": None})

driver.quit()

# ---------- Process Data ----------
df = pd.DataFrame(all_data)

# Map GB text to column names
gb_map = {
    "1 GB": "1გბ Roamingo",
    "2 GB": "2გბ Roamingo",
    "3 GB": "3გბ Roamingo",
    "5 GB": "5გბ Roamingo",
    "10 GB": "10გბ Roamingo",
    "20 GB": "20გბ Roamingo",
    "30 GB": "30გბ Roamingo",
    "Unlimited": "ულიმიტო Roamingo"
}

df["GB_col"] = df["GB"].map(gb_map)

# Keep min price per country & GB
df_grouped = df.groupby(["Country", "GB_col"], as_index=False)["Price"].min()

# Pivot to wide format
wide_df = df_grouped.pivot(index="Country", columns="GB_col", values="Price").reset_index()

cols_order = ["Country","1გბ Roamingo","2გბ Roamingo","3გბ Roamingo","5გბ Roamingo",
              "10გბ Roamingo","20გბ Roamingo","30გბ Roamingo","ულიმიტო Roamingo"]
wide_df = wide_df[[c for c in cols_order if c in wide_df.columns]]

# Save to Excel
wide_df.to_excel("roamingo_packages_full.xlsx", index=False)
print("\n✅ Excel saved as roamingo_packages_full.xlsx (with Unlimited if available)")
