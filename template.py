
# Import packages
import sys
import os
import pyperclip
sys.path.append(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
# Get the name of the current Python file
day = str(os.path.basename(__file__))[-4:-3]
year = str(os.path.dirname(__file__)).split("\\")[-2]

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
   user = input(f"{value}\nCopy to clipboard? [Y/n]")
   if user.lower().strip() != "y":
      print("Not copied")
   else:
      try:
         pyperclip.copy(value)
      except:
         print("Failed to copy to clipboard")
      else:
         print("Answer copied to clipboard")

# Part A
class solver:
   def __init__(self,lines:list[str]):
      newLines:list[str] = []
      for line in lines:
         newLines.append(line.strip())
      self.lines = newLines
   def print(self):
      for line in self.lines:
         print(line)
   class partA:
      def __init__(self, solver_instance: "solver"):
         self.solver = solver_instance

solver(lines).print()
#copy_to_clipboard(solver.partA(solver(lines)))