
from plyer import notification
import time

def start_reminder():
    # Jab program shuru ho toh ek baar confirm karein
    notification.notify(
        title = "MintNotify Active",
        message = "Sumit, ab main aapko har 1 ghante mein yaad dilaunga!",
        timeout = 5
    )

    while True:
        # 3600 second = 1 hour.
        time.sleep(3600)

        notification.notify(
            title = "💧 Pani Peelo, Sumit!",
            message = "Healthy rahne ke liye pani peena zaroori hai.",
            app_icon = None, # Aap yahan .ico file ka path de sakte hain
            timeout = 10
        )
        

if __name__ == "__main__":
    print("Reminder start ho gya hai...")
    start_reminder()