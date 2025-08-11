"""
Joel Rosario
CVS Reacder and Graphing
This program can read Cvs files in this case the Fred
unemployment data. Uses enumerate() to the header, parse dates with datetime, and plots the unemployment data.

"""


import csv
from pathlib import Path
from datetime import datetime

import matplotlib.pyplot as plt




def read_unployment_csv(filename):
    """Reads in the file and pulls the data for ploting"""
    
    path = Path(filename)

    text = path.read_text(encoding="utf-8").strip()
    lines = text.splitlines()

    # List of line to the reader
    reader = csv.reader(lines)

    # Header analysis
    header_row = next(reader)
    print("Header (index: name)")
    for index, column_header in enumerate(header_row):
        print(index, column_header)

    # Data
    dates, rates = [], []
    for row in reader:
     
        if len(row) < 2:
            continue
        try:
            date = datetime.strptime(row[0], "%Y-%m-%d")
            rate = float(row[1])
        except ValueError:
            continue
        dates.append(date)
        rates.append(rate)

    return dates, rates


def plot_unemployment(dates, rates):
    """Plots the data and set the y and x-axis"""
    plt.figure(figsize=(10, 6))
    plt.plot(dates, rates, linewidth=2)

    plt.title("U.S. Unemployment Rate", fontsize=16)
    plt.xlabel("Date", fontsize=12)
    plt.ylabel("Unemployment Rate (%)", fontsize=12)
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


def main():
    file = Path("fred_data") / "UNRATE.csv"
    dates, rates = read_unployment_csv(file)
    plot_unemployment(dates, rates)


if __name__ == "__main__":
    main()