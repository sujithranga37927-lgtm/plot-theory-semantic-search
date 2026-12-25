import pandas as pd

df = pd.read_json("data/News_Category_Dataset_v3.json", lines=True)

cats = ["TECH", "BUSINESS", "SPORTS", "POLITICS", "SCIENCE"]
df = df[df["category"].isin(cats)]

df = df[["headline", "short_description", "category", "link"]]
df = df.dropna()
df = df[df["headline"] != ""]
df = df[df["short_description"] != ""]
df = df.drop_duplicates()

df["text"] = df["headline"] + ". " + df["short_description"]
df = df.rename(columns={"headline": "title", "link": "url"})

df = df.groupby("category").head(100)
df = df.reset_index(drop=True)
df["id"] = df.index + 1
df = df[["id", "title", "text", "category", "url"]]

df.to_csv("data/clean_news.csv", index=False)

print("Total rows:", len(df))
print(df["category"].value_counts())