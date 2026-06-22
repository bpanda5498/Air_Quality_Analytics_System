# Air Quality Monitoring and Pollution Trend Visualization
# Project: AQI Analysis Dashboard
# Author: Smrutishree Samanta
# Cities Compared: Delhi and Shillong
# Tools Used: Python, Pandas, Matplotlib
# Dataset: city_day.csv (Air Quality Dataset)

import pandas as pd

# Load dataset
data = pd.read_csv("../data/city_day.csv")

# Filter Delhi and Shillong
cities = data[
    data["City"].str.contains("Delhi", case=False) |
    data["City"].str.contains("shill", case=False)
]

print(cities["City"].unique())

print(cities.head())

# Save filtered data
cities.to_csv("delhi_shillong_data.csv", index=False)

print("Filtered data saved successfully!")
print(cities[cities["City"].str.contains("shill", case=False)].head())

import matplotlib.pyplot as plt

# Calculate average AQI for each city
avg_aqi = cities.groupby("City")["AQI"].mean()

print(avg_aqi)

# -------- BAR GRAPH --------
plt.figure()

avg_aqi.plot(kind="bar")

plt.title("Average AQI Comparison")
plt.xlabel("City")
plt.ylabel("Average AQI")
plt.xticks(rotation=0)

plt.savefig("../Charts/average_aqi_comparison.png")

plt.show()


# -------- TREND GRAPH --------

# Convert Date column to datetime
cities["Date"] = pd.to_datetime(cities["Date"])

# Sort data
cities = cities.sort_values("Date")

plt.figure()

for city in cities["City"].unique():
    city_data = cities[cities["City"] == city]
    plt.plot(city_data["Date"], city_data["AQI"], label=city)

plt.title("AQI Trend Comparison")
plt.xlabel("Date")
plt.ylabel("AQI")
plt.legend()

plt.savefig("../Charts/aqi_trend_comparison.png")
plt.show()


# -------- PM2.5 COMPARISON --------

pm25_avg = cities.groupby("City")["PM2.5"].mean()

plt.figure()

pm25_avg.plot(kind="bar")

plt.title("Average PM2.5 Comparison")
plt.xlabel("City")
plt.ylabel("PM2.5 Level")

plt.xticks(rotation=0)

plt.savefig("../Charts/pm25_comparison.png")
plt.show()


# -------- TOP POLLUTANTS IN DELHI --------

delhi_data = cities[cities["City"].str.contains("Delhi", case=False)]

pollutants = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]

pollution_avg = delhi_data[pollutants].mean()

plt.figure()

pollution_avg.plot(kind="bar")

plt.title("Average Pollutant Levels in Delhi")
plt.xlabel("Pollutant")
plt.ylabel("Average Level")

plt.xticks(rotation=0)

plt.savefig("../Charts/delhi_pollutants.png")
plt.show()