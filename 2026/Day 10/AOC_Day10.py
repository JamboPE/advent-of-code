# Advent of Code 2026 Day 10
# Import packages
import sys
import os
import pyperclip
sys.path.append(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
# Get the name of the current Python file
day = str(os.path.basename(__file__)).replace("AOC_Day","").replace(".py","")
try:
   year = str(os.path.dirname(__file__)).split("\\")[-2] # Windows file paths
except IndexError: # lol linux moment
   year = str(os.path.dirname(__file__)).split("/")[-2] # Linux file paths
   
option = input("""What input file should I use?
0: dev_input
1: input
Option (0/1): """)
if option == "1":
   inputFile = f"{year}/Day {day}/input"
else:
   inputFile = f"{year}/Day {day}/dev_input"

with open(inputFile,"r") as input_file:
   lines = input_file.readlines()
   input_file.close()

def copy_to_clipboard(value:str):
   user = input(f"{value}\nCopy to clipboard? [y/N]")
   if user.lower().strip() != "y":
      print("Not copied")
   else:
      try:
         pyperclip.copy(value)
      except:
         print("Failed to copy to clipboard")
      else:
         print("Answer copied to clipboard")

class solver:
   def __init__(self,lines:list[str]):
      mapLines:list[str] = []
      maps:list[list[str]] = []
      for line in lines:
         line = line.strip()
         if line == "":
            maps.append(mapLines)
            mapLines:list[str] = []
         else:
            mapLines.append(line)
      maps.append(mapLines)
      self.maps = maps
   def print(self):
      for maze in self.maps:
         for line in maze:
            print(line)
         print("")
   class partA:
      def __init__(self, solver_instance: "solver"):
         self.solver = solver_instance

solver(lines).print()
#copy_to_clipboard(solver.partA(solver(lines)))