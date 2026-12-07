import time
import RPi.GPIO as GPIO
import requests
import os
from dotenv import load_dotenv

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

print("Alert button monitoring system is now active. Press Ctrl+C to stop.")

button_pressed = False

load_dotenv()

bot_token = os.getenv("bot_token")
chat_id = os.getenv("chat_id")
URL = f"https://api.telegram.org/bot9068149010:AAEnC0PIjyyAI81U8zpG7UYBLKG-bOFhqY0/sendMessage"

try:
    while True:
        if GPIO.input(7) == GPIO.HIGH and not button_pressed:
            print("Someone pressed the alert button!")
            resp = requests.post(
                 URL,
                 json={
                     "chat_id":chat_id,
                     "text": "Someone pressed the alert button!"
                 },
            )
            print(resp.status_code, resp.text)
            button_pressed = True
        elif GPIO.input(7) == GPIO.LOW:
            button_pressed = False
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nMonitoring stopped.")
    GPIO.cleanup()
