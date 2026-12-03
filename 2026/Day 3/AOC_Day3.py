# Advent of Code 2026 Day 3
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

def copy_to_clipboard(value:int|str):
   user = input(f"{value}\nCopy to clipboard? [y/N]")
   if user.lower().strip() != "y":
      print("Not copied")
   else:
      try:
         pyperclip.copy(str(value))
      except:
         print("Failed to copy to clipboard")
      else:
         print("Answer copied to clipboard")

DEBUG = False

class Solver:
   def __init__(self,grid:list[str]):
      newGrid:list[list[str]] = []
      for line in grid:
         lineList:list[str] = []
         for character in line.strip():
            lineList.append(character)
         newGrid.append(lineList)
      self.grid = newGrid
      self.part_A = Solver.PartA(self)
      self.part_B = Solver.PartB(self)
   def print(self):
      for line in self.grid:
         print(line)
   def main(self,part:str="A") -> int:
      squares = 0
      for y in range(len(self.grid)):
         for x in range(len(self.grid[0])):
            # try not to hit the sides of the 2D array
            if len(self.grid) > len(self.grid[0]):
               maxSquareLength = len(self.grid[0]) - 1
            else:
               maxSquareLength = len(self.grid) - 1
            maxXLength = maxSquareLength - x
            maxYLength = maxSquareLength - y
            if maxXLength < maxYLength:
               maxSquareLength = maxXLength
            else:
               maxSquareLength = maxYLength
            ##
            for squareLength in range(1,maxSquareLength+1):
               if self.part_A.check_square(squareLength,x,y) == True:
                  squares += 1
            if part.lower().strip() == "b":
               newSquares = self.part_B.check_square(x,y)
               squares += newSquares
      return squares
   class PartA:
      def __init__(self, solver_instance: "Solver"):
         self.solver = solver_instance
      def check_square(self,sideLength:int,x:int,y:int) -> bool:
         # [y][x] <- order for 2D list
         if ( # Check if this is a square
               self.solver.grid[y][x] == "#" # top left
               and self.solver.grid[y][x+sideLength] == "#" # top right
               and self.solver.grid[y+sideLength][x] == "#" # bottom left
               and self.solver.grid[y+sideLength][x+sideLength] == "#" # bottom right
            ):
            return True
         else:
            return False
   class PartB:
      def __init__(self, solver_instance: "Solver"):
         self.solver = solver_instance
      def check_square(self,topLeftX:int,topLeftY:int) -> int:
         count = 0
         # [y][x] <- order for 2D list
         for deltaY in range(1,len(self.solver.grid)):
            for deltaX in range(1,len(self.solver.grid[0])):
               try:
                  if (
                     topLeftY+deltaY < 0 or topLeftX+deltaX < 0
                     or topLeftY+deltaX < 0 or topLeftX-deltaY < 0
                     or topLeftY+deltaY+deltaX < 0 or topLeftX+deltaX-deltaY < 0
                  ):
                     continue
                  topLeftValue = self.solver.grid[topLeftY][topLeftX]
                  topRightValue = self.solver.grid[topLeftY+deltaY][topLeftX+deltaX]
                  bottomLeftValue = self.solver.grid[topLeftY+deltaX][topLeftX-deltaY]
                  bottomRightValue = self.solver.grid[topLeftY+deltaY+deltaX][topLeftX+deltaX-deltaY]
                  if not( topLeftValue=="#" and topRightValue=="#" and bottomLeftValue=="#" and bottomRightValue=="#" ):
                     continue
                  if DEBUG:
                     print(f"\nTop Left: {topLeftX} {topLeftY} - {topLeftValue}") 
                     print(f"Top Right: {topLeftX+deltaX} {topLeftY+deltaY} - {topRightValue}")
                     print(f"Bottom Left: {topLeftX-deltaY} {topLeftY+deltaX} - {bottomLeftValue}")
                     print(f"Bottom Right: {topLeftY+deltaY+deltaX} {topLeftX+deltaX-deltaY} - {bottomRightValue}")
                  count += 1
               except IndexError:
                  continue
         return count

#Solver(lines).print()
copy_to_clipboard(Solver(lines).main("B"))
#Solver(lines).PartB(Solver(lines)).check_square(4,0)