# plot-theory-semantic-search

Semantic news search engine built for the BCS PLOT-THEORY project at IIT Kanpur. It searches 500 news articles in two ways so we can compare them side by side:

- **TF-IDF:** matches the exact words in your query.
- **Transformer (`sentence-transformers/all-MiniLM-L6-v2`):** matches the meaning of your query, even if you use different words.

## Dataset

We used the HuffPost News Category Dataset (`News_Category_Dataset_v3.json`) and cleaned it down to **500 articles** in `data/clean_news.csv` — 100 each from `TECH`, `BUSINESS`, `SPORTS`, `POLITICS`, and `SCIENCE`.

The columns are `id, title, text, category, url`. The longest article is 53 words, well within the model's 256-token limit.

*(Do not reorder the rows in `clean_news.csv` after creating `embeddings.npy`, otherwise the articles will not match their embeddings.)*

## Folder Structure

app.py                                  Streamlit search app
requirements.txt                        Python dependencies
data/
  clean_news.csv                        Cleaned 500-article dataset
  embeddings.npy                        Precomputed article embeddings
notebooks/
  eda.ipynb                             Data exploration
  evaluation.ipynb                      TF-IDF vs Transformer comparison
  labels_to_fill.csv                    Manual relevance labels (1 or 0)
  raw_rankings.csv                      Saved top 5 results for each query
  precision_at_5_comparison.png         Bar chart comparing Precision@5
src/
  preprocess.py                         Data cleaning and sampling
  embedder.py                           Article and query embeddings
  tfidf_baseline.py                     Keyword search (TF-IDF)
  retriever.py                          Semantic search (cosine similarity)

## Setup (Windows)

git clone https://github.com/sujithranga37927-lgtm/plot-theory-semantic-search.git
cd plot-theory-semantic-search
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

## How to Run

The cleaned dataset and embeddings are already included in `data/`, so you can run the project directly:

1. Start the app: `streamlit run app.py`
2. Open the evaluation: `jupyter notebook notebooks/evaluation.ipynb`

*(Optional)* If you want to rebuild the dataset or embeddings from scratch:
- Put `News_Category_Dataset_v3.json` in `data/` and run `python src/preprocess.py`.
- Run `python src/embedder.py` to recreate `data/embeddings.npy`.

## Evaluation Method & Results

In `notebooks/evaluation.ipynb`, we tested both search methods on three types of queries: exact keywords, paraphrases, and ambiguous/broad topics.

1. Each query is run through both searches, taking the top 5 articles.
2. Each article is labelled relevant (`1`) or not relevant (`0`) by hand.
3. **Precision@5** = relevant articles in the top 5, divided by 5.
4. The average across all queries is compared for TF-IDF and Transformer search.

**Overall Mean Precision@5:**
- **TF-IDF:** 0.49
- **Transformer:** 0.61

The Transformer model performed better on paraphrased and ambiguous queries, while both tied on exact keyword queries (chart saved at `notebooks/precision_at_5_comparison.png`).

## Limitations

- **Small subset:** Only 500 sampled articles (100 per category across 5 topics) are indexed rather than the full ~210k HuffPost dataset.
- **Short text only:** The dataset provides headlines and short descriptions rather than full article bodies, which limits deeper context.
- **Truncation at 256 tokens:** Articles longer than 256 tokens are truncated rather than chunked.
- **Brute-force search:** Cosine similarity is computed linearly across all embeddings with NumPy, which is fast for 500 articles but would require an approximate nearest-neighbor index (e.g., FAISS) at larger scale.
- **Subjective evaluation:** Relevance labels for Precision@5 were assigned manually on a small set of queries.

## Team

- **Sujith Ranga** — Data preprocessing & EDA
- **Bharat** — Embeddings
- **Shripad & Shubham** — TF-IDF baseline & semantic retriever
- **Jamal** — Evaluation & benchmarking
- **Soham** — Streamlit UI & documentation