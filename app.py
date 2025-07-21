from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_weather_secret_key'

# Mock weather data
# In a real application, you would fetch this from a weather API
mock_weather_data = {
    "london": {
        "city": "London",
        "temperature": 18,
        "condition": "Partly Cloudy",
        "humidity": 70,
        "wind_speed": 15,
        "icon": "cloudy.png",
        "forecast": [
            {"day": "Tomorrow", "temp": 20, "cond": "Sunny", "icon": "sunny.png"},
            {"day": "Day After", "temp": 17, "cond": "Rainy", "icon": "rainy.png"}
        ]
    },
    "new york": {
        "city": "New York",
        "temperature": 25,
        "condition": "Clear Sky",
        "humidity": 60,
        "wind_speed": 10,
        "icon": "sunny.png",
        "forecast": [
            {"day": "Tomorrow", "temp": 26, "cond": "Clear Sky", "icon": "sunny.png"},
            {"day": "Day After", "temp": 22, "cond": "Partly Cloudy", "icon": "cloudy.png"}
        ]
    },
    "tokyo": {
        "city": "Tokyo",
        "temperature": 28,
        "condition": "Thunderstorms",
        "humidity": 85,
        "wind_speed": 20,
        "icon": "stormy.png",
        "forecast": [
            {"day": "Tomorrow", "temp": 25, "cond": "Rainy", "icon": "rainy.png"},
            {"day": "Day After", "temp": 27, "cond": "Partly Cloudy", "icon": "cloudy.png"}
        ]
    },
    "chennai": {
        "city": "Chennai",
        "temperature": 32,
        "condition": "Humid",
        "humidity": 90,
        "wind_speed": 8,
        "icon": "sunny.png",
        "forecast": [
            {"day": "Tomorrow", "temp": 33, "cond": "Sunny", "icon": "sunny.png"},
            {"day": "Day After", "temp": 31, "cond": "Partly Cloudy", "icon": "cloudy.png"}
        ]
    }
}

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_info = None
    city_name = ""
    if request.method == 'POST':
        city_name = request.form.get('city_name', '').strip().lower()
        if city_name in mock_weather_data:
            weather_info = mock_weather_data[city_name]
        else:
            flash(f"Weather data for '{city_name.title()}' not found. Try London, New York, Tokyo, or Chennai.", 'warning')
    
    # Pre-populate with a default city if no post request or city not found
    if not weather_info and "london" in mock_weather_data:
        weather_info = mock_weather_data["london"]
        city_name = "london" # For the input field value

    return render_template('index.html', weather=weather_info, city_name_input=city_name.title())

@app.route('/weather/<city>')
def weather_detail(city):
    city_key = city.lower()
    weather_info = mock_weather_data.get(city_key)
    
    if weather_info:
        return render_template('weather_detail.html', weather=weather_info)
    else:
        flash(f"Weather data for '{city.title()}' not found.", 'danger')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5026)