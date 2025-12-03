from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd
import joblib
import os

def load_data(file_path):
    data = pd.read_csv(file_path)
    return data

def preprocess_data(data):
    # Implement preprocessing steps such as cleaning and feature extraction
    # For example, converting text to lowercase, removing punctuation, etc.
    data['text'] = data['text'].str.lower().str.replace('[^\w\s]', '')
    return data

def train_model(X_train, y_train):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.naive_bayes import MultinomialNB

    vectorizer = TfidfVectorizer()
    X_train_vectorized = vectorizer.fit_transform(X_train)

    model = MultinomialNB()
    model.fit(X_train_vectorized, y_train)

    return model, vectorizer

def save_model(model, vectorizer, model_path, vectorizer_path):
    joblib.dump(model, model_path)
    joblib.dump(vectorizer, vectorizer_path)

def main():
    data_file_path = os.path.join('data', 'job_postings.csv')
    model_path = os.path.join('models', 'job_model.pkl')
    vectorizer_path = os.path.join('models', 'vectorizer.pkl')

    data = load_data(data_file_path)
    data = preprocess_data(data)

    X = data['text']
    y = data['label']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model, vectorizer = train_model(X_train, y_train)

    save_model(model, vectorizer, model_path, vectorizer_path)

    # Evaluate the model
    X_test_vectorized = vectorizer.transform(X_test)
    predictions = model.predict(X_test_vectorized)
    accuracy = accuracy_score(y_test, predictions)
    print(f'Model accuracy: {accuracy:.2f}')

if __name__ == '__main__':
    main()