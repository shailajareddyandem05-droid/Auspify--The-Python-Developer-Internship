# Weather Information App using Python

## Project Description

The Weather Information App is a Python-based application developed as part of my Python Developer Internship at Auspify Technologies.

I developed this project to make it easier for users to check weather information for different cities. Users can enter a city name and get the latest available weather details, including temperature, feels-like temperature, humidity, wind speed and weather conditions.

The application uses the Open-Meteo API to collect weather information and displays the results directly in the terminal. It also handles invalid city names and common connection errors.

## Features

- Search for weather information by city name.
- Retrieve the latest available weather data.
- Display city and country details.
- Show current temperature and feels-like temperature.
- Display weather conditions such as clear sky, rain and cloudy.
- Show humidity and wind speed.
- Handle invalid city names.
- Handle network and API errors.
- Allow users to search for multiple cities without restarting the application.

## Technologies Used

- **Programming Language:** Python
- **Code Editor:** Visual Studio Code
- **Library:** Requests
- **API:** Open-Meteo API
- **Data Format:** JSON

## APIs Used

This project uses two Open-Meteo services:

1. **Geocoding API:** Finds the latitude and longitude based on the entered city name.
2. **Weather API:** Uses the coordinates to retrieve the latest available weather information.

Both APIs can be used without an API key.

## How to Run the Application

Follow these steps to run the project on your computer.

### Step 1: Install Python

Download Python from the official website:

https://www.python.org/downloads/

### Step 2: Open the Project

Open the `Task_4_Weather_Application` folder in Visual Studio Code.

### Step 3: Install Required Library

Open the VS Code terminal and execute:

```bash
py -m pip install -r requirements.txt
```

### Step 4: Run the Application

Execute the following command:

```bash
py weather.py
```

### Step 5: Search for Weather Information

- Enter the name of a city.
- The application retrieves its location details.
- Weather information is fetched from the API.
- The results are displayed in the terminal.
- Enter another city to check its weather.
- Type `exit` to close the application.

## Sample Output

```text
====================================
       WEATHER INFORMATION APP
====================================

Enter city name (or type exit): Hyderabad

====================================
        WEATHER INFORMATION
====================================

City: Hyderabad
Country: India
Temperature: 23.8 °C
Feels Like: 25.4 °C
Condition: Clear Sky
Humidity: 65 %
Wind Speed: 12.4 km/h
Last Updated: API provided time

====================================
```

*Note: The values above are sample values. Actual weather information changes depending on the API response and location.*

## What I Learned

While working on this project, I gained practical experience in connecting Python applications with external APIs. I learned how to send HTTP requests, retrieve JSON data, work with city coordinates and display useful information to users.

I also improved my understanding of exception handling and learned how to manage errors such as invalid city names and network connection problems.

## Conclusion

Building this Weather Information App helped me understand how real-time data can be collected and used in Python applications. It was a valuable learning experience that improved my knowledge of API integration and practical Python development.

---

**Internship:** Python Developer Internship  
**Organization:** Auspify Technologies  
**Task:** Task 4 – Weather Information App