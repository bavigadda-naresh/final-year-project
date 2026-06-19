import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("phishing_data.csv")

# Features and labels
urls = data["url"]
labels = data["label"]

# Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(urls)

# Train model
model = LogisticRegression()
model.fit(X, labels)

def predict_url(url):
    test = vectorizer.transform([url])
    result = model.predict(test)
    return result[0]