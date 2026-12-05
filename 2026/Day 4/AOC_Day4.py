# Advent of Code 2026 Day 4
# Import packages
import sys
import os
import pyperclip
import math

sys.path.append(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
# Get the name of the current Python file
day = str(os.path.basename(__file__))[-4:-3]
print(str(os.path.dirname(__file__)))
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
   lines = input_file.readlines() ### remvoe \n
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
      def check_pattern(self,pattern:str,targetBarcode:str) -> bool:
         newBarcode = ""
         while len(newBarcode) < len(targetBarcode):
            newBarcode += pattern
         for characterNo in range(len(targetBarcode)):
            if not (newBarcode[characterNo] == targetBarcode[characterNo] or targetBarcode[characterNo] == "?"):
               return False
         return True
      def guess_pattern(self,targetBarcode:str) -> str:
         patternGuess = ""
         for character in targetBarcode:
            patternGuess += character
            if self.check_pattern(patternGuess,targetBarcode):
               print(f"{patternGuess}: {targetBarcode}")
               return patternGuess
         raise ValueError(f"Failed to find a pattern for {targetBarcode}, got to trying pattern: {patternGuess}")
      def how_many_question_marks(self) -> int:
         maxQuestionMarks = 0
         for line in self.solver.lines:
            numQuestionMarks = 0
            for character in line:
               if character == "?":
                  numQuestionMarks += 1
            if numQuestionMarks > maxQuestionMarks:
               maxQuestionMarks = numQuestionMarks
         return maxQuestionMarks
      def main(self) -> int:
         pattermLenthSum = 0
         for line in self.solver.lines:
            pattermLenthSum += len(self.guess_pattern(line))
         return pattermLenthSum

#print(solver.partA(solver(lines)).how_many_question_marks())
#solver.partA(solver(lines)).check_pattern("rgb",lines[0])
copy_to_clipboard(solver.partA(solver(lines)).main())