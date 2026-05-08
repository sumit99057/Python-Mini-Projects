import psutil
from plyer import notification
import time
import os

def speak_alert(message):
    os.system(f'spd-say "{message}"')

def check_battery():
    print("Battery Monitor Start ho gya hai...")

    notification.notify(
        title = "Mint Battery Guard",
        message = "Main background mein aapki battery check kar raha hoon.",
        timeout = 5
    )

    while True:
        battery = psutil.sensors_battery()
        percent = battery.percent
        is_plugged = battery.power_plugged

        if percent <= 20 and not is_plugged:
            msg = f"Sumit, Battery is at {percent} percent. Charger lagao!"

            notification.notify(
                title = "🪫 Low Battery!",
                message = msg,
                timeout = 10
            )

            speak_alert("Low battery, Please connect your charger")

            time.sleep(300)

        time.sleep(60)

if __name__ == "__main__":
    check_battery()