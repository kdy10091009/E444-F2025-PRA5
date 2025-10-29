import pickle

with open("basic_classifier.pkl", "rb") as f:
    model = pickle.load(f)
with open("count_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

texts = [
    "Aliens just arrived on Earth",
    "The government announced new tax policies today",
    "Donald Trump buys the moon",
    "Breaking: scientists found life on Venus",
]

X = vectorizer.transform(texts)
preds = model.predict(X)
print(list(zip(texts, preds)))
