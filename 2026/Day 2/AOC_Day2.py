# Advent of Code 2026 Day 2
# Import packages
import sys
import os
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
   program = input_file.read()
   input_file.close()

# Part A
class solver:
   def __init__(self,program:str):
      self.program = program
   def print(self):
      print(self.program)
   def generate_future_waypoints(self, currentColour:str) -> list[str]: # return the next values of the repeating pattern
      pattern = ["r","o","y","g","b","v","r","o","y","g","b","v"]
      for waypointIndex in range(len(pattern)):
         if pattern[waypointIndex] == currentColour.lower().strip():
            return pattern[waypointIndex+1:waypointIndex+7]
      raise ValueError(f"Current colour '{currentColour}' not found in pattern 'roygbv'")
   def next_waypoint_distance(self,nextColour:str, currentColour:str) -> int: # find the distance to the next given value in the repeating pattern
      travel = 0
      for waypoint in self.generate_future_waypoints(currentColour):
         travel += 1
         if waypoint == nextColour.lower().strip():
            return travel
      raise ValueError(f"Current colour '{nextColour}' not found in pattern 'roygbv'")
   
   class partA:
      def __init__(self, solver_instance: "solver"):
         self.solver = solver_instance
      def main(self,pattern:str) -> int:  # work out distance travelled by given set of instructions
         currentWaypoint = "r"
         distance = 0
         for colourInstruction in pattern.strip():
            distance += self.solver.next_waypoint_distance(colourInstruction,currentWaypoint)
            currentWaypoint = colourInstruction
         return distance

print(solver.partA(solver(program)).main(program))