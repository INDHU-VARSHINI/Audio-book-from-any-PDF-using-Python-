import pyttsx3
from PyPDF2 import PdfReader
from tkinter.filedialog import askopenfilename

# Select PDF file
book = askopenfilename(filetypes=[("PDF Files", "*.pdf")])

# Read PDF using updated PyPDF2
reader = PdfReader(book)
pages = len(reader.pages)

# Initialize TTS engine
player = pyttsx3.init()

# Extract and speak text page by page
for i in range(pages):
    page = reader.pages[i]
    text = page.extract_text()
    if text:
        player.say(text)

player.runAndWait()
