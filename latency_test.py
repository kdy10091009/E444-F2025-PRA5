import requests
import time
import csv

url = "http://127.0.0.1:8000/predict"

test_cases = {
    "fake1": "Breaking: Scientists confirm the Earth is flat according to shocking new study",
    "fake2": "You won't believe what the president said about aliens today",
    "real1": "The government announced new healthcare funding plan today",
    "real2": "University of Toronto researchers develop new AI model",
}

for name, text in test_cases.items():
    times = []
    for i in range(100):
        start = time.time()
        res = requests.post(url, json={"message": text})
        end = time.time()
        latency_ms = (end - start) * 1000
        times.append(latency_ms)

    with open(f"{name}_latency.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["call_number", "latency_ms"])
        for i, t in enumerate(times, 1):
            writer.writerow([i, t])

    print(f"{name} done. Average latency: {sum(times)/len(times):.2f} ms")
