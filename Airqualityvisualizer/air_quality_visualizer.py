
# Assignment 5 - Air Quality Visualizer (fresh code)
# Author: payal
# Date: [DD-MM-YYYY]

from pathlib import Path
import csv
import statistics
import matplotlib.pyplot as plt
from typing import List, Dict

DATA: List[Dict[str, str]] = []


def load_csv(filename: str) -> bool:
    """Load CSV file into global DATA. Returns True if loaded."""
    global DATA
    p = Path(filename)
    if not p.exists():
        print(" File not found:", filename)
        return False
    try:
        with p.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            DATA = [row for row in reader]
        if not DATA:
            print(" File loaded but contains no rows.")
            return False
        print(" Data loaded successfully. Rows:", len(DATA))
        return True
    except Exception as e:
        print(" Error loading CSV:", e)
        return False


def preview(n: int = 5) -> None:
    """Show first n rows."""
    if not DATA:
        print(" No data loaded. Use option 1 to load a CSV file.")
        return
    print(f"\n--- Preview (first {n} rows) ---")
    headers = list(DATA[0].keys())
    print(" | ".join(headers))
    print("-" * 60)
    for row in DATA[:n]:
        print(" | ".join(row.get(h, "") for h in headers))
    print("-" * 60)


def unique_cities() -> List[str]:
    """Return sorted list of unique cities in data."""
    cities = sorted({row.get("City", "").strip() for row in DATA if row.get("City", "").strip()})
    return cities


def show_city_stats(city: str) -> None:
    """Show max/min/avg AQI for a city (case-insensitive)."""
    if not DATA:
        print(" Load data first.")
        return
    values = []
    for r in DATA:
        if r.get("City", "").strip().lower() == city.strip().lower():
            a = r.get("AQI", "").strip()
            try:
                values.append(int(a))
            except Exception:
                continue
    if not values:
        print(" No numeric AQI values found for city:", city)
        return
    print(f"\n AQI stats for {city.strip().title()}:")
    print("Count:", len(values))
    print("Max:", max(values))
    print("Min:", min(values))
    print("Mean:", round(statistics.mean(values), 2))
    if len(values) > 1:
        print("Median:", statistics.median(values))


def plot_city(city: str) -> None:
    """Plot AQI vs Date for city using matplotlib."""
    if not DATA:
        print(" Load data first.")
        return
    filtered = [r for r in DATA if r.get("City", "").strip().lower() == city.strip().lower()]
    if not filtered:
        print(" City not found:", city)
        return
    dates = [r.get("Date", "").strip() for r in filtered]
    values = []
    for r in filtered:
        try:
            values.append(int(r.get("AQI", "").strip()))
        except Exception:
            values.append(None)
    # remove rows where AQI is not integer
    dates_clean = []
    values_clean = []
    for d, v in zip(dates, values):
        if v is not None:
            dates_clean.append(d)
            values_clean.append(v)
    if not values_clean:
        print(" No numeric AQI values to plot for", city)
        return
    plt.figure(figsize=(8,4))
    plt.plot(dates_clean, values_clean, marker='o', linestyle='-')
    plt.title(f"AQI Trend for {city.strip().title()}")
    plt.xlabel("Date")
    plt.ylabel("AQI")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    print(" Plotting — close the plot window to continue.")
    plt.show()


def menu() -> None:
    while True:
        print("\n==== AIR QUALITY VISUALIZER ====")
        print("1. Load CSV file (e.g. aqi_data.csv)")
        print("2. Preview data (first 5 rows)")
        print("3. List available cities")
        print("4. City AQI statistics (max/min/avg)")
        print("5. Plot AQI trend for a city")
        print("0. Exit")
        ch = input("Enter choice (0-5): ").strip()
        if ch == "1":
            fname = input("Enter CSV filename (with extension): ").strip()
            load_csv(fname)
        elif ch == "2":
            preview(5)
        elif ch == "3":
            if not DATA:
                print(" Load data first.")
            else:
                print("Cities found:", ", ".join(unique_cities()))
        elif ch == "4":
            city = input("Enter city name (case-insensitive): ").strip()
            show_city_stats(city)
        elif ch == "5":
            city = input("Enter city name to plot: ").strip()
            plot_city(city)
        elif ch == "0":
            print(" Exiting. Goodbye!")
            break
        else:
            print(" Invalid choice. Enter 0-5.")


if __name__ == "_main_":
    menu()