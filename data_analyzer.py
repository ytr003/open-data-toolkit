
import csv
import statistics

def analyze_csv(filename, column):
    values = []

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                values.append(float(row[column]))
            except (ValueError, KeyError):
                continue

    if not values:
        return {"error": "No valid numerical data found"}

    return {
        "count": len(values),
        "total": sum(values),
        "average": statistics.mean(values),
        "minimum": min(values),
        "maximum": max(values),
        "median": statistics.median(values)
    }

if __name__ == "__main__":
    result = analyze_csv("sample.csv", "value")

    for key, value in result.items():
        print(f"{key}: {value}")
