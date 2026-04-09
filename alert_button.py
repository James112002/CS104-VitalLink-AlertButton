import time
import RPi.GPIO as GPIO
import requests   # <-- ADD THIS

# Telegram info
BOT_TOKEN = "8602112698:AAEKx5G2-QBKjICIoXNiNFpdmKPv4LyM1YU"
CHAT_ID = "8458468800"

def send_telegram_alert():
    url = f"https://api.telegram.org/bot8602112698:AAEKx5G2-QBKjICIoXNiNFpdmKPv4LyM1YU/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": "Someone pressed the alert button!"
    }
    requests.post(url, data=data)

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

button_pressed = False

while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone pressed the alert button!")
        send_telegram_alert()   # <-- ADD THIS LINE
        button_pressed = True

    elif GPIO.input(7) == GPIO.LOW:
        button_pressed = False

    time.sleep(0.1)
