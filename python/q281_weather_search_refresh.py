"""
Question 281 (Medium)
Add a city search field and a refresh button; keep the API key out of source
control.

Solution for Python Logic-Building Question Bank

requires PyQt5: pip install PyQt5
requires requests: pip install requests

SECURITY NOTE
-------------
The API key is NEVER written in the source code. It is read at run time from
the OPENWEATHER_API_KEY environment variable, so the file can be safely
committed to version control. Add a .env or exported variable locally instead.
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
    QHBoxLayout,
)
from PyQt5.QtCore import Qt

API_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_api_key():
    return os.environ.get("OPENWEATHER_API_KEY")


def fetch_weather(city, api_key):
    if not api_key:
        raise RuntimeError("Missing OPENWEATHER_API_KEY environment variable.")
    params = {"q": city, "appid": api_key, "units": "metric"}
    try:
        response = requests.get(API_URL, params=params, timeout=10)
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Network problem: {exc}")
    if response.status_code == 404:
        raise RuntimeError(f"City '{city}' not found.")
    response.raise_for_status()
    return response.json()


class WeatherSearchApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather Search")
        self.resize(400, 260)

        # Last successfully searched city, used by the refresh button.
        self.last_city = "London"

        self.city_input = QLineEdit(self.last_city)
        self.city_input.setPlaceholderText("Enter a city name")

        search_btn = QPushButton("Search")
        search_btn.clicked.connect(self.search)
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.refresh)

        buttons = QHBoxLayout()
        buttons.addWidget(search_btn)
        buttons.addWidget(refresh_btn)

        self.result = QLabel("Search for a city to see its weather.")
        self.result.setWordWrap(True)
        self.result.setAlignment(Qt.AlignTop)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("City search:"))
        layout.addWidget(self.city_input)
        layout.addLayout(buttons)
        layout.addWidget(self.result)
        self.setLayout(layout)

    def search(self):
        city = self.city_input.text().strip()
        if not city:
            self.result.setText("Please enter a city name.")
            return
        self.last_city = city
        self.load_weather(city)

    def refresh(self):
        # Re-fetch weather for the most recent city, using the text field
        # if it still matches (or fall back to the stored last city).
        city = self.city_input.text().strip() or self.last_city
        self.load_weather(city)

    def load_weather(self, city):
        try:
            data = fetch_weather(city, get_api_key())
        except Exception as exc:
            self.result.setText(f"Could not load weather for '{city}':\n{exc}")
            return

        self.result.setText(
            f"City: {data.get('name')}\n"
            f"Temperature: {data['main']['temp']} \u00b0C\n"
            f"Humidity: {data['main']['humidity']} %\n"
            f"Description: {data['weather'][0]['description'].capitalize()}"
        )


def main():
    app = QApplication(sys.argv)
    window = WeatherSearchApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
