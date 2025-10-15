from src.recommender import AnimeRecommender
from src.vector_store import VectorStoreBuilder
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger 
from utils.custom_exception import CustomException
import sys

from dotenv import load_dotenv
load_dotenv()

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self, persist_dir: str='chroma-db'):
        try:
            logger.info("Initializing Anime Recommendation Pipeline")

            vector_build = VectorStoreBuilder(csv_path='../data/preprocessed_anime.csv', persist_dir=persist_dir)
            retriever = vector_build.load_vector_store().as_retriever()
            self.recommender = AnimeRecommender(retriever, GROQ_API_KEY, MODEL_NAME)

            logger.info("Anime Recommendation Pipeline initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing Anime Recommendation Pipeline: {e}")
            raise CustomException("Error initializing Anime Recommendation Pipeline", e)
    
    def recommend(self, query: str):
        try:
            logger.info(f"Recommending anime for query: {query}")
            result, source_documents = self.recommender.get_recommendations(query)
            logger.info(f"Recommendation: {result}")
            return result, source_documents
        except Exception as e:
            logger.error(f"Error recommending anime: {e}")
            raise CustomException("Error recommending anime", e)