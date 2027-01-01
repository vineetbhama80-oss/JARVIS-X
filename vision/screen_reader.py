import pyautogui
import pytesseract
from PIL import Image

def read_screen():
    screenshot = pyautogui.screenshot()
    text = pytesseract.image_to_string(screenshot)
    return text