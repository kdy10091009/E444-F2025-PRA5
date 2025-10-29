import requests

url = "http://127.0.0.1:8000/predict"  

test_texts = {
    "fake1": "Breaking: Scientists confirm the Earth is flat according to shocking new study",
    "fake2": "You won't believe what the president said about aliens today",
    "real1": "The government announced new healthcare funding plan today",
    "real2": "University of Toronto researchers develop new AI model",
}

for name, text in test_texts.items():
    response = requests.post(url, json={"message": text})
    print(f"{name}: {text[:50]} → {response.json()}")
