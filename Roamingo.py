import pandas as pd

# ---------- Load already scraped files ----------
df_mobinex = pd.read_excel("mobinex_packages_wide.xlsx")
df_roamingo = pd.read_excel("roamingo_packages_full.xlsx")
df_globalcell = pd.read_excel("globalcell_packages.xlsx")

# ---------- Country normalization map ----------
country_map = {
    "ამერიკა": "ამერიკა",
    "აშშ": "ამერიკა",
    "ანგილა": "ანგილა",
    "ანგილია": "ანგილა",
    "ახალი ზელანდია": "ახალი ზელანდია",
    "Ახალი ზელანდია": "ახალი ზელანდია",
    "ბაჰამა": "ბაჰამა",
    "ბაჰამის კუნძულები": "ბაჰამა",
    "ბელარუსია": "ბელარუსია",
    "ბელორუსია": "ბელარუსია",
    "ბოსნია და ჰერცეგოვინა": "ბოსნია და ჰერცეგოვინა",
    "ბოსნია და ჰერცოგოვინა": "ბოსნია და ჰერცეგოვინა",
    "ბურკინა ფასო": "ბურკინა ფასო",
    "ბურკინა-ფასო": "ბურკინა ფასო",
    "გაერთიანებული სამეფო": "დიდი ბრიტანეთი",
    "დიდი ბრიტანეთი": "დიდი ბრიტანეთი",
    "გვადალუპეს კუნძულები": "გვადელუპა",
    "გვადელუპა": "გვადელუპა",
    "გვინეა ბისაუ": "გვინეა ბისაუ",
    "გვინეა-ბისაუ": "გვინეა ბისაუ",
    "გრენლანდია": "გრენლანდია",
    "გრინლანდია": "გრენლანდია",
    "დომინიკელთა რესპუბლიკა": "დომინიკის რესპუბლიკა",
    "დომინიკის რესპუბლიკა": "დომინიკის რესპუბლიკა",
    "ემირატები": "არაბთა გაერთიანებული საამიროები",
    "არაბთა გაერთიანებული საამიროები": "არაბთა გაერთიანებული საამიროები",
    "კაბო ვერდე": "კაბო ვერდე",
    "კაბო-ვერდე": "კაბო ვერდე",
    "კაიმანის კუნძულები": "კაიმანის კუნძულები",
    "კეიმანის კუნძულები": "კაიმანის კუნძულები",
    "კონგო": "კონგოს დემოკრატიული რესპუბლიკა",
    "კონგოს დემოკრატიული რესპუბლიკა": "კონგოს დემოკრატიული რესპუბლიკა",
    "კოსტა რიკა": "კოსტა რიკა",
    "კოსტა-რიკა": "კოსტა რიკა",
    "ლიეტვუა": "ლიეტვუა",
    "ლიეტუვა": "ლიეტვუა",
    "ლიხტენშტაინი": "ლიხტენშტაინი",
    "ლიხტენშტეინი": "ლიხტენშტაინი",
    "მავრიკი": "მავრიკი",
    "მავრიკია": "მავრიკი",
    "პაპუა ახალ გვინეა": "პაპუა ახალი გვინეა",
    "პაპუა ახალი გვინეა": "პაპუა ახალი გვინეა",
    "პუერტო რიკო": "პუერტო რიკო",
    "პუერტო-რიკო": "პუერტო რიკო",
    "რეიუნიონი": "რეიუნიონი",
    "რეუნიონი": "რეიუნიონი",
    "სეიშელი": "სეიშელი",
    "სეიშელის კუნძულები": "სეიშელი",
    "სენტ-ვინსენტი და გრენადინები": "სენტ ვინსენტი და გრენადინები",
    "სენტ ვინსენტი და გრენადინები": "სენტ ვინსენტი და გრენადინები",
    "სენტ-კიტსი და ნევისი": "სენტ კიტსი და ნევისი",
    "სენტ კიტსი და ნევისი": "სენტ კიტსი და ნევისი",
    "სერბეთი": "სერბეთი",
    "სერბია": "სერბეთი",
    "ტრინიდად და ტობაგო": "ტრინიდად და ტობაგო",
    "ტრინიდადი და ტობაგო": "ტრინიდად და ტობაგო",
    "ფარერის კუნძულები": "ფარერის კუნძულები",
    "ფაროს კუნძულები": "ფარერის კუნძულები",
    "ფრანგული გვიანა": "ფრანგული გვინეა",
    "ფრანგული გვინეა": "ფრანგული გვინეა",
    "კატარი": "ყატარი",
    "ყატარი": "ყატარი",
    "ჩეხეთი": "ჩეხეთი",
    "ჩეხეთის რესპუბლიკა": "ჩეხეთი",
    "ჯერზი": "ჯერსი",
    "ჯერსი": "ჯერსი"
}

# ---------- GB sizes ----------
gb_sizes = ["1გბ", "2გბ", "3გბ", "5გბ", "10გბ", "20გბ", "30გბ", "ულიმიტო"]

# ---------- Rename columns to include provider ----------
df_mobinex_renamed = df_mobinex.rename(columns={gb: f"{gb} Mobinex" for gb in gb_sizes if gb in df_mobinex.columns})
df_roamingo_renamed = df_roamingo.rename(columns={gb: f"{gb} Roamingo" for gb in gb_sizes if gb in df_roamingo.columns})
df_globalcell_renamed = df_globalcell.rename(columns={gb: f"{gb} Globalcell" for gb in gb_sizes if gb in df_globalcell.columns})

# ---------- Normalize country names ----------
for df in [df_mobinex_renamed, df_roamingo_renamed, df_globalcell_renamed]:
    df["Country"] = df["Country"].map(lambda x: country_map.get(x, x))

# ---------- Merge datasets ----------
merged = pd.merge(df_globalcell_renamed, df_mobinex_renamed, on="Country", how="outer")
merged = pd.merge(merged, df_roamingo_renamed, on="Country", how="outer")

# ---------- Sort countries ----------
merged = merged.sort_values("Country").reset_index(drop=True)

# ---------- Build columns with blank separators ----------
final_columns = ["Country"]
for gb in gb_sizes:
    for provider in ["Globalcell", "Mobinex", "Roamingo"]:
        col_name = f"{gb} {provider}"
        if col_name in merged.columns:
            final_columns.append(col_name)
    # Add a truly blank column after each GB group
    merged[""] = ""
    final_columns.append("")

merged = merged[final_columns]

# ---------- Save final table ----------
merged.to_excel("combined_all_providers.xlsx", index=False)
print("✅ Full combined table saved as combined_all_providers.xlsx")
