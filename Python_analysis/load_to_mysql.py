import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    # password="1234",
    password="Smruti@2004",
    database="aqi_project"
)

cursor = conn.cursor()

data = pd.read_csv("../Data/city_day.csv")

# Convert NaN to None (MySQL NULL)
data = data.replace({pd.NA: None})
data = data.where(pd.notnull(data), None)

for _, row in data.iterrows():
    sql = """
    INSERT INTO air_quality_data
    (city, date, pm25, pm10, no2, so2, co, o3, aqi)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        row["City"] if pd.notna(row["City"]) else None,
        row["Date"] if pd.notna(row["Date"]) else None,
        row["PM2.5"] if pd.notna(row["PM2.5"]) else None,
        row["PM10"] if pd.notna(row["PM10"]) else None,
        row["NO2"] if pd.notna(row["NO2"]) else None,
        row["SO2"] if pd.notna(row["SO2"]) else None,
        row["CO"] if pd.notna(row["CO"]) else None,
        row["O3"] if pd.notna(row["O3"]) else None,
        row["AQI"] if pd.notna(row["AQI"]) else None
    )

    cursor.execute(sql, values)

conn.commit()

print("Data inserted successfully")