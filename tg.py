import requests
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from telebot import types

API_KEY = " "
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
TOKEN = ' '

EMOJI_CODE = {
    "200": "⛈️", "201": "⛈️", "202": "⛈️", "210": "🌩️", "211": "🌩️", 
    "212": "🌩️", "221": "🌩️", "230": "⛈️", "231": "⛈️", "232": "⛈️",
    
    # Морось (Drizzle)
    "300": "🌦️", "301": "🌦️", "302": "🌧️", "310": "🌦️", "311": "🌧️",
    "312": "🌧️", "313": "🌧️", "314": "🌧️", "321": "🌦️",
    
    # Дождь (Rain)
    "500": "🌦️", "501": "🌧️", "502": "🌧️", "503": "🌧️", "504": "🌧️",
    "511": "🌨️", "520": "🌦️", "521": "🌧️", "522": "🌧️", "531": "🌧️",
    
    # Снег (Snow)
    "600": "❄️", "601": "❄️", "602": "❄️", "611": "🌨️", "612": "🌨️",
    "613": "🌨️", "615": "🌨️", "616": "🌨️", "620": "🌨️", "621": "❄️",
    "622": "❄️",
    
    # Атмосфера (Mist, Fog, Dust, etc.)
    "701": "🌫️", "711": "💨", "721": "🌫️", "731": "🌪️", "741": "🌫️",
    "751": "🌪️", "761": "🌪️", "762": "🌋", "771": "💨", "781": "🌪️",
    
    # Ясно (Clear)
    "800": "☀️",
    
    # Облачно (Clouds)
    "801": "🌤️", "802": "⛅", "803": "☁️", "804": "☁️"
}

bot = telebot.TeleBot(TOKEN)

Keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
Keyboard.add(KeyboardButton("Получить погоду", request_location=True))
Keyboard.add(KeyboardButton("О проекте"))

def get_weather(lat, lon):
    try:
        params = {
            "lat": lat,
            "lon": lon,
            "units": "metric",
            "lang": "ru",
            "appid": API_KEY
        }

        response = requests.get(WEATHER_URL, params).json()
        if response.get("cod") != 200:
            return "❌ Не удалось получить данные. Проверьте настройки API."

        weather_id = str(response["weather"][0]["id"])
        emoji = EMOJI_CODE.get(weather_id, "🌡️")
        city_name = response["name"]
        description = response["weather"][0]["description"].capitalize()
        temp = response["main"]["temp"]
        feels_like = response["main"]["feels_like"]
        humidity = response["main"]["humidity"]

        message = f"Погода в {city_name}\n"
        message += f"{emoji} {description}, {round(temp)}°C\n"
        message += f"Ощущается как {round(feels_like)}°C\n"
        message += f"Влажность {humidity}%"

        return message
    except Exception as e:
        print(f"Ошибка: {e}")
        return "⚠️ Произошла ошибка при подключении к сервису погоды."

@bot.message_handler(commands=["start"])
def send_welcome(message: types.Message):
    text = "Отправь мне свое местоположение, и я отправлю погоду"
    bot.send_message(message.chat.id, text, reply_markup=Keyboard)


@bot.message_handler(content_types=["location"])
def send_weather(message: types.Message):
    lon = message.location.longitude
    lat = message.location.latitude
    result = get_weather(lat, lon)
    bot.send_message(message.chat.id, result, reply_markup=Keyboard)


@bot.message_handler(regexp="О проекте")
def send_about(message: types.Message):
    about_text = "Телеграм бот для определения погоды в вашем городе или регионе\n\n"
    about_text += "Автор: Алияров Али\n"
    about_text += "Создан: 9.03.2026\n"
    about_text += "Используемые API: API сайта Openweathermap и API ключ от аккаунта на этом сайте\n"
    
    bot.send_message(message.chat.id, about_text, reply_markup=Keyboard)


bot.infinity_polling()