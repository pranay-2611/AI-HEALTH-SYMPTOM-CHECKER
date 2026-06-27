import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

class SymptomChecker:
    def __init__(self, dataset_path):
        self.dataset_path = dataset_path
        self.data = None
        self.model = None

    def load_data(self):
        self.data = pd.read_csv(self.dataset_path)
        self.data["symptoms"] = self.data["symptoms"].str.lower()
        return self.data

    def train_model(self):
        x = self.data["symptoms"]
        y = self.data["disease"]

        self.model = Pipeline([
            ("vectorizer", CountVectorizer()),
            ("classifier", MultinomialNB())
        ])

        self.model.fit(x, y)

    def predict(self, user_symptoms):
        user_symptoms = user_symptoms.lower()

        disease = self.model.predict([user_symptoms])[0]

        probability = self.model.predict_proba([user_symptoms])[0]
        confidence = round(np.max(probability) * 100, 2)

        row = self.data[self.data["disease"] == disease].iloc[0]

        precautions = [
            row["precaution_1"],
            row["precaution_2"],
            row["precaution_3"]
        ]

        return disease, confidence, precautions