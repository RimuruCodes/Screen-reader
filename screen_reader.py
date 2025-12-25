import time
import pyautogui
import pytesseract
from PIL import Image


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

running = True
screenshot = pyautogui.screenshot()


screenshot.save("screen.png")
cropped_image = screenshot.crop((0, 100, 1920, 1000)) 
cropped_image = Image.open("screen.png")

auto=0
while auto == 0:
        screenshot = pyautogui.screenshot()
        text = pytesseract.image_to_string(cropped_image, config='--psm 6')
        print("TEXT FOUND ON SCREEN:")
        print(text)
        time.sleep(60)