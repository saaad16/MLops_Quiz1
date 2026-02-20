# Feature branch update
import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

def train_model():
    # Load processed data
    train_data = pd.read_csv('data/processed/train.csv')
    X_train = train_data[['feature1']]
    y_train = train_data['target']

    # Train Logistic Regression
    model = LogisticRegression()
    model.fit(X_train, y_train)

    # Save the model
    joblib.dump(model, 'models/logistic_model.pkl')
    
    # Print results for screenshot
    predictions = model.predict(X_train)
    acc = accuracy_score(y_train, predictions)
    print(f"Training Complete.")
    print(f"Model saved to models/logistic_model.pkl")
    print(f"Training Accuracy: {acc * 100:.2f}%")

if __name__ == "__main__":
    train_model()