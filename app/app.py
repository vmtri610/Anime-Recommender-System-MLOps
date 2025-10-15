import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommendation System", layout="wide")
load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

pipeline = init_pipeline()

st.title("Anime Recommendation System")

query = st.text_input("Enter your query", placeholder="Enter your query here")
if query:
    with st.spinner("Recommending anime..."):
        result, source_documents = pipeline.recommend(query)
        st.write(result)
        st.write(source_documents)