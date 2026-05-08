import pyshorteners

url = input("Apna bada URL yahan paste karein: ")

# TinyURL service ka use karke

s = pyshorteners.Shortener()
short_url = s.tinyurl.short(url)

print(f"\n Aapka chota link: {short_url}")