import csv

file_name = "data.csv"

with open(file_name, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "City"])
    writer.writerow(["1", "Rahul", "Pune"])
    writer.writerow(["2", "Sneha", "Mumbai"])
    writer.writerow(["3", "Amit", "Delhi"])

row_count = 0
with open(file_name, "r") as f:
    reader = csv.reader(f)
    for row in reader:
        row_count += 1

print(row_count)