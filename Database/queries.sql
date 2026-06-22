-- Count total rows
SELECT COUNT(*)
FROM air_quality_data;

-- Average AQI by city
SELECT city, AVG(aqi) AS average_aqi
FROM air_quality_data
GROUP BY city;

-- Delhi vs Shillong comparison
SELECT city, AVG(aqi) AS avg_aqi
FROM air_quality_data
WHERE city IN ('Delhi', 'Shillong')
GROUP BY city;

-- Pollutant comparison
SELECT city,
AVG(pm25) AS avg_pm25,
AVG(pm10) AS avg_pm10,
AVG(no2) AS avg_no2,
AVG(so2) AS avg_so2,
AVG(co) AS avg_co,
AVG(o3) AS avg_o3
FROM air_quality_data
GROUP BY city;


-- Count total rows
SELECT COUNT(*)
FROM air_quality_data;

-- Average AQI by city
SELECT city, AVG(aqi) AS average_aqi
FROM air_quality_data
GROUP BY city;

-- Delhi vs Shillong comparison
SELECT city, AVG(aqi) AS avg_aqi
FROM air_quality_data
WHERE city IN ('Delhi', 'Shillong')
GROUP BY city;

-- Pollutant comparison
SELECT city,
AVG(pm25) AS avg_pm25,
AVG(pm10) AS avg_pm10,
AVG(no2) AS avg_no2,
AVG(so2) AS avg_so2,
AVG(co) AS avg_co,
AVG(o3) AS avg_o3
FROM air_quality_data
GROUP BY city;

SELECT * FROM air_quality_data;

SELECT DISTINCT city FROM air_quality_data;

SELECT * 
FROM air_quality_data
LIMIT 5;

SELECT Date, AQI 
FROM air_quality_data 
WHERE City='Delhi'
LIMIT 5;

CREATE TABLE cities (
    city_id INT AUTO_INCREMENT PRIMARY KEY,
    city_name VARCHAR(50)
);

select*from cities;

SELECT * FROM air_quality_data;

describe  air_quality_data;
ALTER TABLE air_quality_data
ADD city_id INT;

ALTER TABLE air_quality_data
ADD FOREIGN KEY (city_id) REFERENCES cities(city_id);

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50)
);

select*from users;

INSERT INTO users (username, password)
VALUES ('smruti', '2004');

INSERT INTO cities (city_name) VALUES 
('Delhi'), ('Mumbai'), ('Chennai'), ('Shillong');

