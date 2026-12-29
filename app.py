"""Streamlit search page for PLOT-THEORY. Run with: streamlit run app.py"""
import re

import streamlit as st

st.set_page_config(page_title="PLOT-THEORY News Search", layout="wide")

TFIDF = "TF-IDF (keywords)"
SEMANTIC = "Transformer (meaning)"


@st.cache_resource(show_spinner="Loading the search engine (slow only the first time)...")
def load_search(mode):
    # Imported here so that one unfinished retriever does not break the other.
    if mode == TFIDF:
        from src.tfidf_baseline import search_tfidf
        return search_tfidf
    from src.retriever import search_semantic
    return search_semantic


@st.cache_data(show_spinner="Searching...")
def run_search(mode, query, top_k):
    return load_search(mode)(query, top_k=top_k)


def escape(text):
    """Stop characters such as $ or * in headlines being read as formatting."""
    return re.sub(r"([\\`*_\[\]<>#$~|])", r"\\\1", str(text))


def show_results(mode, query, top_k):
    try:
        results = run_search(mode, query, top_k)
    except Exception as error:
        st.error(f"{mode} search could not run: {error}")
        return
    if not results:
        st.info("No matching articles. Try different words.")
    for hit in results:
        with st.container(border=True):
            st.markdown(f"**[{escape(hit['title'])}]({hit['url']})**")
            st.caption(f"{hit['category']}  |  Similarity: {hit['score']:.4f}")
            st.write(escape(hit["preview"]))


st.title("PLOT-THEORY News Search")
st.write("Search 500 news articles by keywords or by meaning.")

query = st.text_input("What are you looking for?", placeholder="e.g. central bank raises borrowing costs")
view = st.radio("Search mode", [SEMANTIC, TFIDF, "Compare both"], horizontal=True)
top_k = st.slider("Number of results", 1, 10, 5)

query = query.strip()
if not query:
    st.info("Type a query above and press Enter.")
elif view == "Compare both":
    for column, mode in zip(st.columns(2), [TFIDF, SEMANTIC]):
        with column:
            st.subheader(mode)
            show_results(mode, query, top_k)
else:
    show_results(view, query, top_k)
