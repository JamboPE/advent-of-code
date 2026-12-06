# Advent of Code 2026 Day 5
# Import packages
import sys
import os
import pyperclip
sys.path.append(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
# Get the name of the current Python file
day = str(os.path.basename(__file__))[-4:-3]
try:
   year = str(os.path.dirname(__file__)).split("\\")[-2] # Windows file paths
except IndexError: # lol linux moment
   year = str(os.path.dirname(__file__)).split("/")[-2] # Linux file paths
   
DEBUG = True

option = input("""What input file should I use?
0: dev_input
1: input
Option (0/1): """)
if option == "1":
   inputFile = f"{year}/Day {day}/input"
else:
   inputFile = f"{year}/Day {day}/dev_input"

with open(inputFile,"r") as input_file:
   buttons = input_file.read().strip()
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
   def __init__(self,buttons:list[str]):
      self.buttons:list[str] = buttons.split(" ")
   def print(self):
      for button in self.buttons:
         print(button)
   class partA:
      def __init__(self, solver_instance: "solver"):
         self.solver = solver_instance
      def A(self,number:int,displayedNumber:int) -> int:
         if displayedNumber == 0:
            displayedNumber = number
         else:
            displayedNumber = int(str(displayedNumber)+str(number))
         return displayedNumber
      def timesA(self,number:int,displayedNumber:int) -> int:
         displayedNumber = displayedNumber*number
         return displayedNumber
      def divideA(self,number:int,displayedNumber:int) -> int:
         return displayedNumber//number
      def AtoB(self,A:int,B:int,displayedNumber:int) -> int:
         return int(str(displayedNumber).replace(str(A),str(B)))
      def octal(self,displayedNumber:int) -> int:
         displayedNumber = int(oct(displayedNumber)[2:])
         return displayedNumber
      def backspace(self,displayedNumber:int) -> int:
         if len(str(displayedNumber)) > 1:
            displayedNumber = int(str(displayedNumber)[:-1])
         else:
            displayedNumber = 0
         return displayedNumber
      def get_number(self,button:str) -> int|str:
         try:
            return int(button.replace("[","").replace("]","").replace("*","").replace("/",""))
         except ValueError:
            return button.replace("[","").replace("]","").replace("*","").replace("/","")
      def run_function(self,button:str,displayedNumber:int) -> int:
         if "*" in button: return self.timesA(self.get_number(button),displayedNumber)
         elif "/" in button: return self.divideA(self.get_number(button),displayedNumber)
         elif "->" in button: return self.AtoB(int(self.get_number(button).split("->")[0].strip()),int(self.get_number(button).split("->")[1].strip()),displayedNumber)
         elif button == "[oct]": return self.octal(displayedNumber)
         elif button == "[bksp]": return self.backspace(displayedNumber)
         else: return self.A(self.get_number(button),displayedNumber)
      def main(self):
         resultNumbers:list[int] = [0]
         for button1 in self.solver.buttons:
            displayedNumber = self.run_function(button1,0)
            if displayedNumber not in resultNumbers:
               resultNumbers.append(displayedNumber)
               if DEBUG: print(displayedNumber,":",button1)
            for button2 in self.solver.buttons:
               displayedNumber2 = self.run_function(button2,displayedNumber)
               if displayedNumber2 not in resultNumbers:
                  resultNumbers.append(displayedNumber2)
                  if DEBUG: print(displayedNumber2,":",button1,button2)
               for button3 in self.solver.buttons:
                  displayedNumber3 = self.run_function(button3,displayedNumber2)
                  if displayedNumber3 not in resultNumbers:
                     resultNumbers.append(displayedNumber3)
                     if DEBUG: print(displayedNumber3,":",button1,button2,button3)
         if DEBUG:
            resultNumbers.sort()
            print("")
            for number in resultNumbers:
               print(number)
            print("")
         return sum(resultNumbers)



#solver(buttons).print()
#copy_to_clipboard(solver.partA(solver(buttons)))
copy_to_clipboard(solver.partA(solver(buttons)).main())
#print(solver.partA(solver(buttons)).run_function("[1->9]",81))
