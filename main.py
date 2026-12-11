import os
import sys
import requests
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget
)

class WeatherWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        self.city_label = QLabel("Enter a city to see its weather: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get weather", self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        #self.status_label = QLabel("", self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setMinimumWidth(320)

        layout = QVBoxLayout(self)
        layout.addWidget(self.city_label)
        layout.addWidget(self.city_input)
        layout.addWidget(self.get_weather_button)
        layout.addWidget(self.temperature_label)
        layout.addWidget(self.emoji_label)
        layout.addWidget(self.description_label)
        # layout.addWidget(self.status_label)
        self.setLayout(layout)
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")
        self.setStyleSheet("""
            QLabel, QPushButton {
                font-family: Segoe UI;
                font-size: 18px;
            }
            #city_label {
                font-size: 45px;
                font-weight: bold;
            }
            #city_input {
                min-height: 40px;
                padding: 4px;
            }
            #temperature_label {
                font-size: 40px;
                font-weight: bold;
            }
            #emoji_label {
                font-size: 100px;
                font-family: Segoe UI Emoji;
            }
            #description_label {
                font-size: 24px;
            }
            QLineEdit#city_input {
                font-size: 45px;
                font-weight: bold;
            }
            QPushButton {
                min-height: 60px;
                font-size: 40px;
                font-weight: bold;
            }

        """)

        self.get_weather_button.clicked.connect(self.get_weather)
        self.city_input.returnPressed.connect(self.get_weather)

    def get_weather(self):
        api_key ="eb933aaa7e6b509a8ed253660266fa10"
        city = self.city_input.text()
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"        
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            if data["cod"]== 200:
                
                self.display_weather(data)
        except requests.exceptions.HTTPError as http_err:
            #print(f"HTTP error occurred : {response.status_code} - {response.reason}")
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\n Please check the city name and try again")
                case 401:
                    self.display_error("Unauthorized:\n Please check your API key.")
                case 403:
                    self.display_error("Forbidden:\n You do not have permission to access this resource.")
                case 404:
                    self.display_error("City not found:\n Please check the city name and try again.")
                case 500:
                    self.display_error("Internal server error:\n Please try again later.")
                case 502:
                    self.display_error("Bad gateway:\n Please try again later.")    
                case 503:
                    self.display_error("Service unavailable:\n Please try again later.")
                case 504:
                    self.display_error("Gateway timeout:\n Please try again later.")    
                case _:
                    self.display_error(f"An unexpected error occurred\n{http_err}. Please try again later.")


        except requests.exceptions.ConnectionError:         
            self.display_error("Connection error:\n Please check your internet connection.")
        except requests.exceptions.Timeout:
            self.display_error("Request timed out: Please try again later.")                      
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects:\n Check th URL.")    
        except requests.exceptions.RequestException as e:
            self.display_error(f"Request Error:\n while making the request: {e}")                 

    def display_error(self, message):
        self.temperature_label.setText(message) 
        self.emoji_label.clear()
        self.description_label.clear()   

    def display_weather(self, data):
        temperature_c = round(data["main"]["temp"] - 273.15)  # Convert from Kelvin to Celsius
        temperature_f = round((temperature_c * 9/5) + 32)  # Convert from Celsius to Fahrenheit
        self.temperature_label.setText(f"{temperature_c}°C / {temperature_f}°F")
        weather_id = data["weather"][0]["id"]
        self.emoji_label.setText(self.weather_emoji(weather_id))
        weather_description = data["weather"][0]["description"].capitalize()
        self.description_label.setText(weather_description)
    @staticmethod
    def weather_emoji(weather_id):
        if 200 <= weather_id < 300:
            return "🌩️"
        if 300 <= weather_id < 400:
            return "🌧️"
        if 500 <= weather_id < 600:
            return "🌦️"
        if 600 <= weather_id < 700:
            return "🌨️"
        if 700 <= weather_id < 800:
            return "🌀"
        if weather_id == 800:
            return "🌞"
        return "☁️"
        
'''
        if not city:
            self.description_label.setText("Please enter a city")
            return

        if not api_key:
            self.description_label.setText("Set OPENWEATHER_API_KEY")
            return

        try:
            response = requests.get(
                "https://api.openweathermap.org/data/2.5/weather",
                params={"q": city, "appid": api_key, "units": "metric"},
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()
            print(data)

            temperature = round(data["main"]["temp"])
            weather_id = data["weather"][0]["id"]
            description = data["weather"][0]["description"].title()

            self.temperature_label.setText(f"{temperature}°C")
            self.description_label.setText(description)
            #self.emoji_label.setText(self.weather_emoji(weather_id))
        except requests.RequestException:
            self.temperature_label.setText("--")
            self.emoji_label.setText("❔")
            self.description_label.setText("Weather unavailable")

    @staticmethod
    def weather_emoji(weather_id):
        if 200 <= weather_id < 300:
            return "⛈"
        if 300 <= weather_id < 400:
            return "🌦"
        if 500 <= weather_id < 600:
            return "🌧"
        if 600 <= weather_id < 700:
            return "❄"
        if 700 <= weather_id < 800:
            return "🌫"
        if weather_id == 800:
            return "🔆"
        return "☁"
'''

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WeatherWindow()
    window.show()
    sys.exit(app.exec_())

