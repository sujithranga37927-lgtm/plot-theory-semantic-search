# plot-theory-semantic-search

Semantic news search engine built for the BCS PLOT-THEORY project, comparing Transformer embeddings with TF-IDF.

## Objective

Search a set of 500 news articles in two ways and compare the results:

- **TF-IDF** matches the words in your query.
- **Transformer** (`sentence-transformers/all-MiniLM-L6-v2`) matches the meaning of your query.

## Dataset

`data/clean_news.csv` has 500 articles, 100 each from TECH, BUSINESS, SPORTS, POLITICS and SCIENCE.
Columns: `id, title, text, category, url`. Do not reorder rows after creating embeddings.
The longest article is 53 words, well within the model's 256-token limit.

## Folder structure

```
app.py                      Streamlit app
requirements.txt            Dependencies
data/clean_news.csv         Cleaned dataset
data/embeddings.npy         Article embeddings
notebooks/eda.ipynb         Data exploration
notebooks/evaluation.ipynb  TF-IDF vs Transformer evaluation
src/preprocess.py           Data cleaning
src/embedder.py             Article and query embeddings
src/tfidf_baseline.py       Keyword search
src/retriever.py            Semantic search
```

## Setup (Windows)

```
git clone https://github.com/sujithranga37927-lgtm/plot-theory-semantic-search.git
cd plot-theory-semantic-search
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

1. Optional, only to rebuild the dataset: put `News_Category_Dataset_v3.json` (HuffPost News Category Dataset) in `data/`, then run `python src/preprocess.py`.
2. Optional, the embeddings are already included: rebuild with `python src/embedder.py`
3. Start the app: `streamlit run app.py`
4. Open the evaluation: `jupyter notebook notebooks/evaluation.ipynb`

## Evaluation method

`notebooks/evaluation.ipynb` compares the two searches on test queries of different styles (exact keywords, paraphrases and broad topics).

1. Each query is run through both searches, taking the top 5 articles.
2. Each article is labelled relevant (1) or not relevant (0) by hand.
3. Precision@5 = relevant articles in the top 5, divided by 5.
4. The average across all queries is compared for TF-IDF and Transformer search.
