import pandas as pd

class AnimeDataLoader:
    def __init__(self, original_csv: str, preprocessed_csv: str):
        self.original_csv = original_csv
        self.preprocessed_csv = preprocessed_csv

    def load_and_preprocess_data(self):
        df = pd.read_csv(self.original_csv, encoding='utf-8')
        df = df.dropna()
        df = df.drop_duplicates()
        required_columns = ['Name','Genres', 'sypnopsis']
        df = df[required_columns]
        df['combined_info'] = (
            'Title: ' + df['Name'] + ' | Genres: ' + df['Genres'] + ' | Overview: ' + df['sypnopsis']
        )
        df[['combined_info']].to_csv(self.preprocessed_csv, index=False, encoding='utf-8')
        return self.preprocessed_csv
   