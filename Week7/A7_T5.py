import csv

print("Program starting.")

filename = input("Insert filename: ")

print(f'Reading file "{filename}".')

timestamps = []
analysis_helper = []
results = []

weekdays = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

# Create daily summary
for day in weekdays:
    analysis_helper.append({
        "Weekday": day,
        "Consumption": 0.0,
        "Cost": 0.0
    })

try:
    with open(filename, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file, delimiter=";")

        for row in reader:
            weekday = row["Weekday"].strip()
            hour = int(row["Hour"])
            consumption = float(row["Consumption(kWh)"])
            price = float(row["Price(€/kWh)"])

            timestamps.append((weekday, hour))

            cost = consumption * price

            # Add data to the correct weekday
            for day_data in analysis_helper:
                if day_data["Weekday"] == weekday:
                    day_data["Consumption"] += consumption
                    day_data["Cost"] += cost
                    break

    print("Analysing timestamps.")
    print("Displaying results.")

    print("### Electricity consumption summary ###")

    for day_data in analysis_helper:
        day = day_data["Weekday"]
        usage = day_data["Consumption"]
        cost = day_data["Cost"]

        results.append(
            f"-- {day} usage: {usage:.2f} kWh, cost {cost:.2f} €"
        )

    for result in results:
        print(result)

    print("### Electricity consumption summary ###")

except FileNotFoundError:
    print("Error: File not found.")

except (ValueError, KeyError) as error:
    print("Error:", error)

print("Program ending.")