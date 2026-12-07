from tracemalloc import start

from converter import user_input,convert_units
"""
This Program converts units of measurement from one unit to another. It takes user input for the value and the units to convert from and to, and then performs the conversion using the convert_units function.

Author: Jon Yamamoto
Date: December 02 2026
"""
def main():
  
  if not hasattr(start, "has_run"):
        print("Welcome to the Unit Converter!")
        start.has_run = True
  while True:
      print(convert_units(*user_input()))
      continue_prompt = input("Would you like to convert another unit? (y/n): ")
      if continue_prompt.lower() != 'y':
          print("Thank you for using the Unit Converter!")
          break
  

if __name__ == "__main__":
  main()
