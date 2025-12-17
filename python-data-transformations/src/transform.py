import csv

data = []

with open('input.csv', mode='r', newline='') as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        data.append(row)

print(data)