import requests
from bs4 import BeautifulSoup
import pandas as pd

# ---------- MOBINEX SCRAPER ----------
def scrape_mobinex():
    print("Scraping Mobinex...")
    base_url = "https://mobinex.ge/ka/local"
    html = requests.get(base_url).text
    soup = BeautifulSoup(html, "lxml")

    country_links = {}
    for link in soup.find_all("a", class_="country"):
        country_name = link.text.strip()
        country_url = link["href"]
        if country_url.startswith("/"):
            country_url = "https://mobinex.ge" + country_url
        country_links[country_name] = country_url

    all_data = []

    for country, url in country_links.items():
        html_country = requests.get(url).text
        soup_country = BeautifulSoup(html_country, "lxml")
        packages = soup_country.find_all("div", class_="item package-box local")

        for package in packages:
            try:
                sim_tag = package.find("span", class_="pinTop")
                package_sim = sim_tag.text.strip() if sim_tag else ""
                if "eSIM" not in package_sim:
                    continue  # keep only eSIM

                title_tag = package.find("span", class_="box-title")
                if title_tag:
                    title_text = title_tag.get_text(separator="|").strip()
                    if "-" in title_text:
                        package_gb, package_duration = [t.strip() for t in title_text.split("-", 1)]
                    else:
                        package_gb, package_duration = title_text, ""
                else:
                    package_gb, package_duration = "", ""

                price_tag = package.find("div", class_="price show")
                if price_tag:
                    price_span = price_tag.find_all("span")
                    package_price = price_span[1].text.strip() if len(price_span) >= 2 else ""
                else:
                    package_price = ""

                all_data.append({
                    "Country": country,
                    "GB": package_gb,
                    "Price": package_price,
                    "Provider": "Mobinex"
                })
            except Exception as e:
                print("Mobinex package error:", e)
                continue

    df = pd.DataFrame(all_data)
    print("Mobinex rows scraped:", len(df))
    return df


# ---------- MAIN FUNCTION ----------
def main():
    df_mobinex = scrape_mobinex()

    if df_mobinex.empty:
        print("❌ No Mobinex data scraped. Exiting.")
        return

    # Clean price
    df_mobinex["Price"] = df_mobinex["Price"].str.replace("₾", "").str.replace(",", ".").str.strip()
    df_mobinex["Price"] = pd.to_numeric(df_mobinex["Price"], errors="coerce")
    df_mobinex = df_mobinex.dropna(subset=["Price"])

    # Keep only selected GB
    gb_map = {
        "1 GB": "1გბ",
        "2 GB": "2გბ",
        "3 GB": "3გბ",
        "5 GB": "5გბ",
        "10 GB": "10გბ",
        "15 GB": "15გბ",
        "20 GB": "20გბ",
        "30 GB": "30გბ",
        "Unlimited": "ულიმიტო"
    }
    df_mobinex["GB_clean"] = df_mobinex["GB"].map(gb_map)
    df_mobinex = df_mobinex.dropna(subset=["GB_clean"])

    # Take only minimum price per country + GB
    df_mobinex = df_mobinex.groupby(["Country", "GB_clean"], as_index=False)["Price"].min()

    # Pivot to wide format
    df_mobinex["GB_Provider"] = df_mobinex["GB_clean"] + " Mobinex"
    final = df_mobinex.pivot(index="Country", columns="GB_Provider", values="Price").reset_index()

    # Order columns
    gb_order = ["1გბ","2გბ","3გბ","5გბ","10გბ","15გბ","20გბ","30გბ","ულიმიტო"]
    columns_sorted = ["Country"]
    for gb in gb_order:
        col = gb + " Mobinex"
        if col in final.columns:
            columns_sorted.append(col)

    final = final[columns_sorted]

    # Save Excel
    final.to_excel("mobinex_packages_wide.xlsx", index=False)
    print("✅ Wide table saved as mobinex_packages_wide.xlsx with data!")


if __name__ == "__main__":
    main()
