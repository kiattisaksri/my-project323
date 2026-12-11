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
        self.temperature_label = QLabel("70°", self)
        self.emoji_label = QLabel("🔆", self)
        self.description_label = QLabel("Sunny", self)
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
                font-size: 50px;
                font-weight: bold;
            }
            #city_input {
                min-height: 40px;
                padding: 4px;
            }
            #temperature_label {
                font-size: 48px;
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
                font-size: 30px;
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
        #city = self.city_input.text().strip()
        #api_key = os.getenv("eb933aaa7e6b509a8ed253660266fa10")
        
        #print(data)
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            if data["cod"]== 200:
                self.display_weather(data)
        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred : {response.status_code} - {response.reason}")
            match response.status_code:
                case 400:
                    print("Bad request. Please check the city name and try again.")
                case 401:
                    print("Unauthorized. Please check your API key.")
                case 403:
                    print("Forbidden. You do not have permission to access this resource.")
                case 404:
                    print("City not found. Please check the city name and try again.")
                case 500:
                    print("Internal server error. Please try again later.")
                case 502:
                    print("Bad gateway. Please try again later.")    
                case 503:
                    print("Service unavailable. Please try again later.")
                case 504:
                    print("Gateway timeout. Please try again later.")    
                case _:
                    print(f"An unexpected error occurred\n{http_err}. Please try again later.")


        except requests.exceptions.ConnectionError: :        
            print("Connection error occurred. Please check your internet connection.")
        except requests.exceptions.Timeout:
            print("Request timed out. Please try again later."):
        except requests.exceptions.RequestException:
            print("An error occurred while making the request.")                 
        except requests.exceptions.TooManyRedirects:
            print("Too many redirects.")    
        except requests.exceptions.RequestException as e:
            print(f"An error occurred while making the request: {e}")                 

                

    def display_weather(data):
        temperature = round(data["main"]["temp"])
        weather_id = data["weather"][0]["id"]
        description = data["weather"][0]["description"].title()

        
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

