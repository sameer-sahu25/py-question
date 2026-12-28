"""
Question 280 (Medium)
Handle invalid city names, network failures and API errors.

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
    """Fetch weather and translate errors into clear, user-friendly strings."""
    if not api_key:
        raise RuntimeError("API key missing. Set OPENWEATHER_API_KEY.")

    params = {"q": city, "appid": api_key, "units": "metric"}
    try:
        response = requests.get(API_URL, params=params, timeout=10)
    except requests.exceptions.Timeout:
        raise RuntimeError("The request timed out. Please try again.")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("Network error. Check your internet connection.")
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Unexpected network problem: {exc}")

    # Handle HTTP status codes explicitly.
    if response.status_code == 404:
        raise RuntimeError(f"City '{city}' was not found. Check the spelling.")
    if response.status_code == 401:
        raise RuntimeError("Invalid API key. Please check OPENWEATHER_API_KEY.")
    if response.status_code == 429:
        raise RuntimeError("Too many requests. Please wait and try again.")
    if response.status_code != 200:
        raise RuntimeError(f"API error (status {response.status_code}).")

    return response.json()


class RobustWeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather (Robust Error Handling)")
        self.resize(380, 240)

        self.city_input = QLineEdit("London")
        self.fetch_btn = QPushButton("Get Weather")
        self.fetch_btn.clicked.connect(self.show_weather)

        self.result = QLabel("Ready.")
        self.result.setWordWrap(True)
        self.result.setAlignment(Qt.AlignTop)

        layout = QVBoxLayout()
        layout.addWidget(self.city_input)
        layout.addWidget(self.fetch_btn)
        layout.addWidget(self.result)
        self.setLayout(layout)

    def show_weather(self):
        city = self.city_input.text().strip()
        if not city:
            self.result.setText("Please enter a city name.")
            return

        try:
            data = fetch_weather(city, os.environ.get("OPENWEATHER_API_KEY"))
        except RuntimeError as exc:
            self.result.setText(str(exc))  # already a friendly message
            return

        self.result.setText(
            f"{data.get('name')}: {data['main']['temp']} \u00b0C, "
            f"{data['weather'][0]['description']}"
        )


def main():
    app = QApplication(sys.argv)
    window = RobustWeatherApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
