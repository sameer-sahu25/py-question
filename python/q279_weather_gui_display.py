"""
Question 279 (Medium)
Display temperature, humidity and weather description in a GUI.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
requires requests: pip install requests

The API key is read from the OPENWEATHER_API_KEY environment variable.
"""

import os
import sys
import requests
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)
from PyQt5.QtCore import Qt

API_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city, api_key):
    params = {"q": city, "appid": api_key, "units": "metric"}
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather Info")
        self.resize(360, 260)

        self.city_input = QLineEdit("London")
        self.fetch_btn = QPushButton("Get Weather")
        self.fetch_btn.clicked.connect(self.show_weather)

        self.result = QLabel("Enter a city and click Get Weather.")
        self.result.setWordWrap(True)
        self.result.setAlignment(Qt.AlignTop)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("City:"))
        layout.addWidget(self.city_input)
        layout.addWidget(self.fetch_btn)
        layout.addWidget(self.result)
        self.setLayout(layout)

    def show_weather(self):
        city = self.city_input.text().strip()
        api_key = os.environ.get("OPENWEATHER_API_KEY")
        if not api_key:
            self.result.setText(
                "Missing API key.\nSet OPENWEATHER_API_KEY and restart.")
            return

        try:
            data = fetch_weather(city, api_key)
        except Exception as exc:
            # Friendly failure message for any network/API error.
            self.result.setText(f"Could not fetch weather for '{city}':\n{exc}")
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        desc = data["weather"][0]["description"]
        self.result.setText(
            f"City: {data.get('name')}\n"
            f"Temperature: {temp} \u00b0C\n"
            f"Humidity: {humidity} %\n"
            f"Description: {desc.capitalize()}"
        )


def main():
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
