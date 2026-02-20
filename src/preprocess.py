import pandas as pd
import os
from sklearn.model_selection import train_test_split

def preprocess():
    # Load dataset
    df = pd.read_csv('data/dataset.csv')
    
    # Split data
    train, test = train_test_split(df, test_size=0.3, random_state=42)
    
    # Save processed data
    train.to_csv('data/processed/train.csv', index=False)
    test.to_csv('data/processed/test.csv', index=False)
    print("Preprocess: Data split and saved to data/processed/")

if __name__ == "__main__":
    preprocess()