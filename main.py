from kivymd.app import MDApp
from kivy.lang import Builder
import requests
from kivy.metrics import dp
from kivy.core.window import Window


api_key = "your_api_key_here"  # Replace with your OpenWeatherMap API key

class MyApp(MDApp):
	
	def see_weather(self):
		
		if self.root.ids.city_name.text != "":
		
			weather_data = self.get_weather(self.root.ids.city_name.text)
		
			if weather_data["cod"] != "404":
				temperature = weather_data["main"]
				description = weather_data["weather"]
				feels = int(temperature["feels_like"] - 273.15)
				temp_min = int(temperature["temp_min"] - 273.15)
				temp_max = int(temperature["temp_max"]-273.15)
				humidity = int(temperature["humidity"])

				self.root.ids.temp.text = f"{int(temperature["temp"])-int(273.15)}°C"
				self.root.ids.description.text = f"{description[0]["description"]}"
				self.root.ids.feels_like.text = f"Feels Like – {feels}°C"
				self.root.ids.humidity.text = f"Humidity – {humidity}"
				self.root.ids.temp_min.text = f"Temp Min – {temp_min}°C"
				self.root.ids.temp_max.text = f"Temp Max – {temp_max}°C"
				self.root.ids.city.text = f"[u]{weather_data["name"]}[/u]"
			
				if description[0]["description"] == "haze":
					self.root.ids.weather_icon.icon = "weather-hazy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "clear sky":
					self.root.ids.weather_icon.icon = "weather-sunny"
					self.root.ids.weather_icon.icon_color = "yellow"
				elif description[0]["description"] == "few clouds":
					self.root.ids.weather_icon.icon = "weather-cloudy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "broken clouds":
					self.root.ids.weather_icon.icon = "weather-partly-cloudy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "mist":
					self.root.ids.weather_icon.icon = "weather-tornado"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "rain":
					self.root.ids.weather_icon.icon = "weather-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "snow":
					self.root.ids.weather_icon.icon = "weather-snowy"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "thunderstorm":
					self.root.ids.weather_icon.icon = "weather-lightning"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "light rain":
					self.root.ids.weather_icon.icon = "weather-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "moderate rain":
					self.root.ids.weather_icon.icon = "weather-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "heavy intensity rain":
					self.root.ids.weather_icon.icon = "weather-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "very heavy rain":
					self.root.ids.weather_icon.icon = "weather-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "extreme rain":
					self.root.ids.weather_icon.icon = "weather-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "freezing rain":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
			
				elif description[0]["description"] == "light intensity shower rain":
					self.root.ids.weather_icon.icon = "weather-partly-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
			
				elif description[0]["description"] == "shower rain":
					self.root.ids.weather_icon.icon = "weather-partly-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
			
				elif description[0]["description"] == "heavy intensity shower rain":
					self.root.ids.weather_icon.icon = "weather-partly-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
			
				elif description[0]["description"] == "ragged shower rain":
					self.root.ids.weather_icon.icon = "weather-partly-rainy"
					self.root.ids.weather_icon.icon_color = "blue"
				
				elif description[0]["description"] == "thunderstrom with light rain":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				
				elif description[0]["description"] == "thunderstorm with rain":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "thunderstorm with heavy rain":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "light thunderstorm":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "heavy thunderstorm":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "ragged thunderstorm":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "thunderstorm with light dirzzle":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "thunderstorm with drizzle":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "thunderstorm with heavy drizzle":
					self.root.ids.weather_icon.icon = "weather-lightning-rainy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "scattered clouds":
					self.root.ids.weather_icon.icon = "weather-fog"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "overcast clouds":
					self.root.ids.weather_icon.icon = "weather-cloudy"
					self.root.ids.weather_icon.icon_color = "gray"
				elif description[0]["description"] == "light snow":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "heavy snow":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "sleet":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "light shower sleet":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "shower sleet":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "light rain and snow":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "rain and snow":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "light shower snow":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "shower snow":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "heavy shower snow":
					self.root.ids.weather_icon.icon = "snowflake"
					self.root.ids.weather_icon.icon_color = "white"
				elif description[0]["description"] == "light intensity drizzle":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "drizzle":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "heavy intensity drizzle":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "light intensity drizzle rain":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "drizzle rain":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "heavy intensity drizzle rain":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "shower rain and drizzle":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "heavy shower rain and drizzle":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "shower drizzle":
					self.root.ids.weather_icon.icon = "weather-pouring"
					self.root.ids.weather_icon.icon_color = "blue"
				elif description[0]["description"] == "fog":
					self.root.ids.weather_icon.icon = "weather-fog"
					self.root.ids.weather_icon.icon_color = "gray"

				self.root.ids.city_name.text = ""
			
			
			else:
				self.root.ids.temp.text = "[size=25]City Not\nFound[/size]"
				self.root.ids.city_name.text = ""
				self.root.ids.weather_icon.icon = ""
				self.root.ids.description.text = "Description"
				self.root.ids.city.text = f"[u]City Name[/u]"
				self.root.ids.humidity.text = f"Humidity –"
				self.root.ids.feels_like.text = "Feels Like –"
				self.root.ids.temp_min.text = "Temp Min –"
				self.root.ids.temp_max.text = "Temp Max –"
	
	@staticmethod
	def get_weather(city_name):
		url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"
		response = requests.get(url)
		response = response.json()
		
		return response

	def build(self):
		self.theme_cls.primary_palette = "Indigo"
		self.theme_cls.theme_style = "Dark"
		Window.size = (400, 680)
		return Builder.load_string("""

FloatLayout:
	
	MDLabel:
		markup: True
		text: "[u]Weather App[/u]"
		bold: True
		halign: "center"
		font_size: "40sp"
		pos_hint: {"center_y": .95}
		color: self.theme_cls.primary_color
		
	ScrollView:
		do_scroll_x: False
		sixe_hint_y: 1
		pos_hint: {"top": .9}
		BoxLayout:
			orientation : "vertical"
			size_hint_y: None
			height: self.minimum_height
			width: root.width
			padding: dp(20)
			spacing: dp(25)
			MDCard:
				size_hint: 1, None
				orientation: "vertical"
				elevation: 4
				padding: dp(15)
				spacing: dp(15)
				pos_hint: {"center_x": .5}
				adaptive_height: True
					
				MDLabel:
					markup: True
					id: city
					text: "[u]City Name[/u]"
					halign: "center"
					font_size: "35sp"
					size_hint_y: None
					height: self.texture_size[1]
					italic: True
					bold: True
					
				MDLabel:
					markup: True
					id: temp
					text: "[size=22]Enter City name\\nto check weather[/size]"
					bold: True
					halign: "center"
					font_size: "30sp"
					size_hint_y: None
					height: self.texture_size[1]
					#md_bg_color: "red"
					
				MDIconButton:
					id: weather_icon
					icon: ""
					pos_hint: {"center_x": .5}
					icon_size: "70sp"
					theme_icon_color: "Custom"
						
				MDLabel:
					id: description
					text: "Description"
					halign: "center"
					font_size: "20sp"
					size_hint_y: None
					height: self.texture_size[1]
					#md_bg_color: "red"
						
				MDTextField:
					id: city_name
					hint_text: "Search City"
					icon_left: "map-marker"
					size_hint_x: .8
					pos_hint: {"center_x": .5}
						
				MDRaisedButton:
					text: "See Weather"
					pos_hint: {"center_x": .5}
					size_hint_x: .5
					on_release: app.see_weather()
					
				BoxLayout:
					orientation: "vertical"
					size_hint_y : None
					height: self.minimum_height
					spacing: dp(10)
					padding: dp(10)
						
					MDLabel:
						id: humidity
						text: "Humidity  –"
						font_size: "15sp"
						size_hint_y : None
						height: self.texture_size[1]
						halign: "center"
					MDLabel:
						id: feels_like
						text: "Feels Like –"
						font_size: "15sp"
						size_hint_y : None
						height: self.texture_size[1]
						halign: "center"
					MDLabel:
						id: temp_min
						text: "Temp Min –"
						font_size: "15sp"
						size_hint_y : None
						height: self.texture_size[1]
						halign: "center"
					MDLabel:
						id: temp_max
						text: "Temp Max –"
						font_size: "15sp"
						size_hint_y : None
						height: self.texture_size[1]
						halign: "center"

""")

MyApp().run()