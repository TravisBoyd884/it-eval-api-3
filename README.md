# [WeatherBoyd] - Common Waste Coding Challenge Submission

## 🏗️ Project Overview

This application combines the OpenWeather One Call API and the Unsplash API
to present users with a clean and readable dashboard of the weather in the city
they input.

## 🚀 How to Run This Project

### Prerequisites

- Users will need Python3

### Installation Steps

## 🔑 API Setup

OpenWeather:

1. Sign up at [https://home.openweathermap.org/users/sign_up](https://home.openweathermap.org/users/sign_up)
2. After logging in, go to your profile and then API Keys
3. Copy your default key or generate a new one. Use this as OPEN_WEATHERMAP_KEY

Unsplash:

1. Go to [https://unsplash.com/developers](https://unsplash.com/developers) and log in
2. Create a new Application
3. Copy your Access Key. Use this as UNSPLASH_ACCESS_KEY

### Then:

```bash
# Clone the repo
git clone git@github.com:TravisBoyd884/it-eval-api-3.git

# Create and activate virtual environment
python -m venv ./venv
source ./venv/bin/activate

# Install dependencies
pip install poetry
poetry install
pip install --upgrade flask requests


# Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# Initialize the database
flask --app ./src/weatherboyd init-db

# Run the application
flask --app ./src/weatherboyd run
```

## ✅ Features Implemented

- [x] Basic weather data fetching
- [x] Image fetching based on weather
- [x] Clean UI for city input
- [x] Error handling for invalid cities
- [x] Authentication

## 🤖 AI Assistance Used

- **Tool used:** ChatGPT

I used ChatGPT as a coding assistant while developing this project. It helped me in two main ways:

Documentation support.

Code assistance – providing logic and examples for:

Integrating the Unsplash API to fetch images related to the current weather and city.

Building the Plotly graph using OpenWeatherMap hourly data to visualize temperature, humidity, clouds, and precipitation.

While the final implementation and integration decisions were my own, ChatGPT was used to speed up development and improve clarity in both code and documentation.

## 🏗️ Architecture & Design Decisions

### Technology choices and why

I chose Flask as the backend framework because it is lightweight, easy to set up, and flexible for building a small web application. For rendering pages I used Jinja templates, which integrate naturally with Flask and make it simple to pass weather data and images into HTML. To source data, I used the OpenWeather API for accurate and detailed weather information, and the Unsplash API to provide location- and weather-based images, which adds a more engaging user experience.

### Code structure

The project is organized with a src/ folder containing the main Flask app and supporting modules. Routes are grouped using Flask blueprints (e.g., weather.py) to keep the logic modular. Templates are stored separately and rendered with Jinja. Configuration values such as API keys are stored in a .env file to keep secrets out of version control.

Interesting technical decisions
A few notable decisions include:

Using Plotly to build an interactive graph of hourly weather data (temperature, humidity, clouds, and precipitation).

Writing logic to combine OpenWeather’s current conditions with Unsplash image queries, so the background photo reflects both the city and the weather.

Restricting city input to U.S. cities with state codes for more reliable geocoding results.

## 🐛 Known Issues / Limitations

If I had more time, I would fully implement the current location feature, which is not working in the current version of the application. This would involve integrating browser geolocation with the backend so that the app can automatically detect and display weather data based on the user’s position.

I would also create a suite of unit tests to verify core logic such as input parsing, API request handling, and data formatting. In addition, I would add integration tests to ensure the end-to-end flow — from fetching weather data to rendering graphs and images — works correctly. These improvements would make the application more complete, reliable, and easier to maintain.

Further, I would store user locations in a database to fetch locations they frequently use in order to get responses faster.

## 📸Video

[Watch the demo on YouTube](https://www.youtube.com/watch?v=1xdnH9F0h-M)

## 🎯 What I Learned

Through building this project, I learned how to integrate multiple third-party APIs into a Flask application and handle the differences between them. I became more comfortable working with Flask and Jinja, particularly in organizing routes, passing data into templates, and keeping configuration values safe with environment variables.

I also learned how to use Plotly to create interactive visualizations, which helped me understand how to process and present time-series data like hourly weather conditions. While working with the Unsplash API, I practiced writing logic to make image queries context-aware, combining both the city and current weather to improve the user experience.

Finally, I gained experience in thinking about project structure, error handling, and user input validation — skills that will carry over intofuture projects and make me a stronger developer.
