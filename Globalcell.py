import time
import random
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# ---------- Countries mapping (Georgian → English URL) ----------
countries_mapping =countries_mapping = {
    "ავსტრალია": "Australia",
    "ავსტრია": "Austria",
    "ავღანეთი": "Afghanistan",
    "აზერბაიჯანი": "Azerbaijan",
    "ალბანეთი": "Albania",
    "ალჟირი": "Algeria",
    "ამერიკის შეერთებული შტატები": "United%20States",
    "ანგილა": "Anguilla",
    "ანდორა": "Andorra",
    "ანტიგუა და ბარბუდა": "Antigua%20and%20Barbuda",
    "არაბთა გაერთიანებული საამიროები": "United%20Arab%20Emirates",
    "არგენტინა": "Argentina",
    "ახალი ზელანდია": "New%20Zealand",
    "ბანგლადეში": "Bangladesh",
    "ბარბადოსი": "Barbados",
    "ბაჰამის კუნძულები": "Bahamas",
    "ბაჰრეინი": "Bahrain",
    "ბელარუსი": "Belarus",
    "ბელგია": "Belgium",
    "ბელიზი": "Belize",
    "ბენინი": "Benin",
    "ბოლივია": "Bolivia",
    "ბოსნია და ჰერცეგოვინა": "Bosnia%20and%20Herzegovina",
    "ბრაზილია": "Brazil",
    "ბრიტანეთის ვირჯინის კუნძულები": "British%20Virgin%20Islands",
    "ბულგარეთი": "Bulgaria",
    "გაბონი": "Gabon",
    "გაერთიანებული სამეფო": "United%20Kingdom",
    "გაიანა": "Guyana",
    "განა": "Ghana",
    "გერმანია": "Germany",
    "გვატემალა": "Guatemala",
    "გიბრალტარი": "Gibraltar",
    "გრენადა": "Grenada",
    "დანია": "Denmark",
    "დომინიკა": "Dominica",
    "დომინიკის რესპუბლიკა": "Dominican%20Republic",
    "ეგვიპტე": "Egypt",
    "ეკვადორი": "Ecuador",
    "ელ სალვადორი": "El%20Salvador",
    "ერაყი": "Iraq",
    "ესპანეთი": "Spain",
    "ესტონეთი": "Estonia",
    "ვენესუელა": "Venezuela",
    "ვიეტნამი": "Vietnam",
    "ზამბია": "Zambia",
    "თურქეთი": "Turkey",
    "იამაიკა": "Jamaica",
    "იაპონია": "Japan",
    "ინდოეთი": "India",
    "ინდონეზია": "Indonesia",
    "იორდანია": "Jordan",
    "ირანი": "Iran",
    "ირლანდია": "Ireland",
    "ისლანდია": "Iceland",
    "ისრაელი": "Israel",
    "იტალია": "Italy",
    "კაბო-ვერდე": "Cape%20Verde",
    "კაიმანის კუნძულები": "Cayman%20Islands",
    "კამბოჯა": "Cambodia",
    "კანადა": "Canada",
    "კატარი": "Qatar",
    "კენია": "Kenya",
    "კვიპროსი": "Cyprus",
    "კიურასაო": "Curacao",
    "კოლუმბია": "Colombia",
    "კონგოს დემოკრატიული რესპუბლიკა": "Congo%20Dem.%20Rep",
    "კონგოს რესპუბლიკა": "Congo%20Republic",
    "კოსოვო": "Kosovo",
    "კოსტა რიკა": "Costa%20Rica",
    "ლაოსი": "Laos",
    "ლატვია": "Latvia",
    "ლიტვა": "Lithuania",
    "ლიხტენშტაინი": "Liechtenstein",
    "ლუქსემბურგი": "Luxembourg",
    "მადაგასკარი": "Madagascar",
    "მავრიკი": "Mauritius",
    "მაკაო, ჩინეთი": "Macao%20China",
    "მაკედონია": "Macedonia",
    "მალავი": "Malawi",
    "მალაიზია": "Malaysia",
    "მალდივები": "Maldives",
    "მალტა": "Malta",
    "მაროკო": "Morocco",
    "მექსიკა": "Mexico",
    "მოზამბიკი": "Mozambique",
    "მოლდოვა": "Moldova",
    "მონაკო": "Monaco",
    "მონსერატი": "Montserrat",
    "მონტენეგრო": "Montenegro",
    "მონღოლეთი": "Mongolia",
    "ნეპალი": "Nepal",
    "ნიგერი": "Niger",
    "ნიგერია": "Nigeria",
    "ნიდერლანდები": "Netherlands",
    "ნიდერლანდების ანტილები": "Netherlands%20Antilles",
    "ნიკარაგუა": "Nicaragua",
    "ნორვეგია": "Norway",
    "ომანი": "Oman",
    "პაკისტანი": "Pakistan",
    "პალესტინის ტერიტორია": "Palestinian%20Territory",
    "პანამა": "Panama",
    "პარაგვაი": "Paraguay",
    "პერუ": "Peru",
    "პოლონეთი": "Poland",
    "პორტუგალია": "Portugal",
    "პუერტო-რიკო": "Puerto%20Rico",
    "რეუნიონი": "Reunion",
    "რუანდა": "Rwanda",
    "რუმინეთი": "Romania",
    "რუსეთის ფედერაცია": "Russian%20Federation",
    "საბერძნეთი": "Greece",
    "სამხრეთ აფრიკა": "South%20Africa",
    "სამხრეთ კორეა": "South%20Korea",
    "საუდის არაბეთი": "Saudi%20Arabia",
    "საფრანგეთი": "France",
    "საქართველო": "Georgia",
    "სენეგალი": "Senegal",
    "სენტ-ვინსენტი და გრენადინები": "Saint%20Vincent%20and%20Grenadines",
    "სენტ-კიტსი და ნევისი": "Saint%20Kitts%20and%20Nevis",
    "სენტ-ლუსია": "Saint%20Lucia",
    "სერბეთი": "Serbia",
    "სინგაპური": "Singapore",
    "სლოვაკეთი": "Slovakia",
    "სლოვენია": "Slovenia",
    "სომხეთი": "Armenia",
    "სუდანი": "Sudan",
    "სურინამი": "Suriname",
    "ტაივანი": "Taiwan",
    "ტაილანდი": "Thailand",
    "ტანზანია": "Tanzania",
    "ტაჯიკეთი": "Tajikistan",
    "ტერკსისა და კაიკოსის კუნძულები": "Turks%20and%20Caicos%20Islands",
    "ტრინიდადი და ტობაგო": "Trinidad%20and%20Tobago",
    "ტუნისი": "Tunisia",
    "უგანდა": "Uganda",
    "უზბეკეთი": "Uzbekistan",
    "უკრაინა": "Ukraine",
    "უნგრეთი": "Hungary",
    "ურუგვაი": "Uruguay",
    "ფარერის კუნძულები": "Faroe%20Islands",
    "ფილიპინები": "Philippines",
    "ფინეთი": "Finland",
    "ფრანგული გვიანა": "French%20Guiana",
    "ფრანგული პოლინეზია": "French%20Polynesia",
    "ქუვეითი": "Kuwait",
    "ყაზახეთი": "Kazakhstan",
    "ყირგიზეთი": "Kyrgyzstan",
    "შვედეთი": "Sweden",
    "შვეიცარია": "Switzerland",
    "შრი-ლანკა": "Sri%20Lanka",
    "ჩადი": "Chad",
    "ჩეხეთის რესპუბლიკა": "Czech%20Republic",
    "ჩილე": "Chile",
    "ჩინეთი": "China",
    "ხორვატია": "Croatia",
    "ჰონგ-კონგი": "Hong%20Kong",
    "ჰონდურასი": "Honduras"
}
# ---------- Map GB to wide-format column names ----------
gb_map = {
    "1 GB": "1გბ Globalcell",
    "2 GB": "2გბ Globalcell",
    "3 GB": "3გბ Globalcell",
    "5 GB": "5გბ Globalcell",
    "10 GB": "10გბ Globalcell",
    "20 GB": "20გბ Globalcell",
    "30 GB": "30გბ Globalcell",
    "Unlimited": "ულიმიტო Globalcell"
}

# ---------- Function to setup Chrome ----------
def create_driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # options.add_argument("--headless=new")  # optional: run headless
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

# ---------- Scraping ----------
base_url = "https://globalcell.ge/packages/"
all_data = []

# Restart driver every N countries to avoid crashes
restart_every = 20
driver = create_driver()

for idx, (geo_name, eng_name) in enumerate(countries_mapping.items(), start=1):
    url = base_url + eng_name.replace(" ", "%20")
    print(f"\n➡️ Scraping {geo_name} → {url}")

    try:
        driver.get(url)
    except Exception as e:
        print(f"⚠️ Error loading {geo_name}: {e}")
        continue

    time.sleep(random.uniform(2, 4))  # random delay

    try:
        page_source = driver.page_source
        if "No packages found" in page_source:
            print(f"   ⚠️ No packages found for {geo_name}")
            continue

        plan_elements = driver.find_elements(By.CSS_SELECTOR, "div.sc-kwYMOK.gUZeFQ")
        if not plan_elements:
            print(f"   ⚠️ No plans found for {geo_name}")
            continue

        for plan in plan_elements:
            try:
                gb = plan.find_element(By.CSS_SELECTOR, "div.plan_info span").text.strip()
                price_text = plan.find_element(By.CSS_SELECTOR, "div.plan_price_info div").text.strip()
                price = float(price_text.replace("₾", "").replace(",", ".").strip())
                all_data.append({"Country": geo_name, "GB": gb, "Price": price})
            except Exception as e:
                print(f"   ⚠️ Plan parse error for {geo_name}: {e}")
                continue
    except Exception as e:
        print(f"⚠️ Error scraping {geo_name}: {e}")

    # Restart driver every N countries
    if idx % restart_every == 0:
        driver.quit()
        driver = create_driver()
        print("🔄 Browser restarted to prevent crash.")

# Close driver at the end
driver.quit()

# ---------- Create DataFrame ----------
df = pd.DataFrame(all_data)
if not df.empty:
    df["GB_col"] = df["GB"].map(gb_map)
    wide_df = df.pivot(index="Country", columns="GB_col", values="Price").reset_index()

    all_cols = ["Country"] + list(gb_map.values())
    for col in all_cols:
        if col not in wide_df.columns:
            wide_df[col] = ""

    wide_df = wide_df[all_cols]
    wide_df.to_excel("globalcell_packages.xlsx", index=False)
    print("\n✅ Excel saved as globalcell_packages.xlsx")
else:
    print("⚠️ No data scraped")
