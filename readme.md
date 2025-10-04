# 🌤️ Weather App - KivyMD

A feature-rich weather application built with KivyMD that provides real-time weather data using the OpenWeatherMap API.

*📱 Built entirely on mobile - showcasing API integration and dynamic UI development*

## ✨ Features

- **Real-time Weather Data** - Live data from OpenWeatherMap API
- **Comprehensive Weather Details** - Temperature, humidity, feels-like, min/max temps
- **Dynamic Weather Icons** - 50+ weather conditions mapped to appropriate icons
- **City Search** - Global city weather lookup
- **Error Handling** - Proper validation for invalid cities
- **Beautiful UI** - Material Design with dark theme
- **Responsive Design** - Adapts to different screen sizes

## 🛠️ Tech Stack

- **Python 3** - Core programming language
- **KivyMD** - Material Design components
- **Requests** - API integration
- **OpenWeatherMap API** - Weather data source

## 🚀 Installation & Usage

### Prerequisites
```bash
pip install kivymd requests
```

API Setup

1. Get Free API Key:
   · Visit OpenWeatherMap
   · Sign up for a free account
   · Get your API key from the dashboard
2. Configure the App:
   · Open main.py
   · Replace "your_api_key_here" with your actual API key
   · Save the file
3. Run the Application:

```bash
python main.py
```

📊 Weather Data Displayed

· Current Temperature (°C)
· Weather Description (clear sky, rain, etc.)
· Feels Like Temperature
· Humidity Percentage
· Minimum & Maximum Temperatures
· Dynamic Weather Icons

🎨 Comprehensive Icon System

The app features detailed icon mapping for 50+ weather conditions:

· ☀️ Clear sky → Sunny icon (yellow)
· 🌧️ Rain conditions → Rainy icons (blue, varying intensities)
· ⛈️ Thunderstorms → Lightning icons (gray)
· ❄️ Snow conditions → Snowflake icons (white)
· 🌫️ Fog/Mist/Haze → Fog icons (gray)
· ☁️ Cloud conditions → Cloudy/Partly cloudy icons (gray)

💡 Technical Implementation

Secure API Integration

```python
api_key = "your_api_key_here"  # Secure placeholder
url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"
```

Temperature Conversion

```python
# Convert Kelvin to Celsius
temperature = int(weather_data["main"]["temp"] - 273.15)
```

Dynamic UI Updates

· Real-time data binding with Kivy properties
· Conditional icon and color changes based on weather conditions
· Comprehensive error state management


🎯 Usage Instructions

1. Launch the application
2. Enter a city name in the search field
3. Click "See Weather" button
4. View comprehensive weather information with appropriate icons

🔧 Error Handling

· Invalid City Names - Clear "City Not Found" message
· Empty Input - Prevents API call with empty fields
· API Errors - Graceful fallback with user-friendly messages

🤝 Contributing

Contributions are welcome! Feel free to:

· Add weather forecasts (5-day, hourly)
· Implement location-based weather detection
· Add more weather visualizations (charts, graphs)
· Enhance the UI/UX design
· Add weather alerts and notifications

---

A professional-grade weather application demonstrating real API integration and dynamic UI development - Bringing comprehensive weather data to your fingertips! 🌈

```

## 📋 **requirements.txt:**
```txt
kivymd
requests
```