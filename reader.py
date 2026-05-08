import pyttsx3
import pypdf

def speak_pdf(file_path):
    # PDF load karein
    reader = pypdf.PdfReader(file_path)
    speaker = pyttsx3.init()

    #Sirf pehla page padhne ke liye
    page = reader.pages[0]
    text = page.extract_text()

    print("Reading your PDF...")
    speaker.say(text)
    speaker.runAndWait()

# Apne kisi PDF file ka naam yahan likhein
speak_pdf('/home/sumit/Downloads/jinja2.pdf')