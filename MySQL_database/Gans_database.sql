DROP DATABASE IF EXISTS Gans_cities;

CREATE DATABASE Gans_cities;

USE Gans_cities;

-- Cities Table
DROP TABLE IF EXISTS cities;

CREATE TABLE cities (
	city_id INT AUTO_INCREMENT,
    City VARCHAR (100) NOT NULL,
    Country VARCHAR (100) NOT NULL,
    Latitude FLOAT,
    Longitude FLOAT,
    PRIMARY KEY (city_id));
 
-- Population/Facts table 
DROP TABLE IF EXISTS facts;
  
CREATE TABLE facts(
	fact_id INT AUTO_INCREMENT,
    Population INT,
    year_data_retrieved DATE,
    city_id INT,
    PRIMARY KEY (fact_id),
    FOREIGN KEY (city_id) REFERENCES cities(city_id));
    
-- Weather table

DROP TABLE IF EXISTS weather;
CREATE TABLE weather(
	weather_id INT AUTO_INCREMENT,
    City VARCHAR (100) NOT NULL,
    Forecast_time DATETIME,
    Temprature FLOAT,
    Humidity FLOAT,
    Rain FLOAT,
    Snow FLOAT,
    Time_retrieved DATE,
    city_id INT,
    PRIMARY KEY (weather_id),
    FOREIGN KEY (city_id) REFERENCES cities(city_id));
    
    -- Airports table

DROP TABLE IF EXISTS airports;
CREATE TABLE airports (
	icao VARCHAR (10) NOT NULL,
    iata VARCHAR (10) NOT NULL,
    airport_name VARCHAR (100) NOT NULL,
    city_name VARCHAR (50) NOT NULL,
    city_id INT,
    PRIMARY KEY (icao),
    FOREIGN KEY (city_id) REFERENCES cities(city_id));
    
-- Flights table

DROP TABLE IF EXISTS flights;    
CREATE TABLE flights (
	flight_id INT AUTO_INCREMENT,
    number VARCHAR (20) NOT NULL,
    icao VARCHAR (10) NOT NULL,
    arrival_time DATETIME,
    departure_airport VARCHAR (20),
	PRIMARY KEY (flight_id),
    FOREIGN KEY (icao) REFERENCES airports(icao));


    
    
SELECT *
FROM cities;

SELECT *
FROM facts;
    
SELECT *
FROM weather;

SELECT *
FROM airports;

SELECT *
FROM flights;