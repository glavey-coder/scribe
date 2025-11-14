import pyautogui
import time
import random
  
def move_mouse_randomly():
      # Get the screen width and height
      screen_width, screen_height = pyautogui.size()
  
      # Generate random coordinates within the screen boundaries
      x = random.randint(0, screen_width)
      y = random.randint(0, screen_height)
  
      # Move the mouse to the random coordinates
      pyautogui.moveTo(x, y, duration=0.5)
  
if __name__ == "__main__":
      try:
          while True:
              move_mouse_randomly()
              time.sleep(5)  # Wait for 5 seconds
      except KeyboardInterrupt:
          print("\nProgram terminated by user.")
