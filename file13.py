import json
import csv

json_data = '[{"id": 1, "name": "Rahul", "score": 90}, {"id": 2, "name": "Sneha", "score": 95}]'
data = json.loads(json_data)

file_name = "output.csv"

with open(file_name, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

with open(file_name, "r") as f:
    print(f.read())