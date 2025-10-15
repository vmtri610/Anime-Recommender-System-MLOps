from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException
import os
from pathlib import Path

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Building Anime Recommendation Pipeline")
        
        # Get the project root directory (parent of pipeline/)
        project_root = Path(__file__).parent.parent
        original_csv = project_root / 'data' / 'anime_with_synopsis.csv'
        preprocessed_csv = project_root / 'data' / 'preprocessed_anime.csv'
        chroma_dir = project_root / 'chroma-db'
        
        data_loader = AnimeDataLoader(
            original_csv=str(original_csv), 
            preprocessed_csv=str(preprocessed_csv)
        )
        data_loader.load_and_preprocess_data()
        logger.info("Data loaded and preprocessed successfully")

        vector_build = VectorStoreBuilder(
            csv_path=str(preprocessed_csv), 
            persist_dir=str(chroma_dir)
        )
        vector_build.build_and_save_vector_store()
        logger.info("Vector store built and saved successfully")
        logger.info("Anime Recommendation Pipeline built successfully")
    except Exception as e:
        logger.error(f"Error building Anime Recommendation Pipeline: {e}")
        raise CustomException("Error building Anime Recommendation Pipeline", e)

if __name__ == "__main__":
    main()