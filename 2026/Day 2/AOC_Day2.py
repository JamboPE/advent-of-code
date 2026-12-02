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
   program = input_file.read().strip()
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
      def main(self,program:str) -> int:  # work out distance travelled by given set of instructions
         currentWaypoint = "r"
         distance = 0
         for colourInstruction in program.strip():
            distance += self.solver.next_waypoint_distance(colourInstruction,currentWaypoint)
            currentWaypoint = colourInstruction
         return distance

   class partB:
      def __init__(self, solver_instance: "solver", currentWaypoint:str="r"):
         self.solver = solver_instance
         self.currentWaypoint = currentWaypoint
      def remove_instruction(self,instruction:str) -> None:
         #print(f"Removing {instruction} from below, current waypoint: {self.currentWaypoint}\n{self.solver.program}")
         newProgram = ""
         for charIndex in range(len(self.solver.program)):
            if self.solver.program[charIndex] == instruction.lower().strip():
               newProgram += self.solver.program[charIndex+1:]
               break
            newProgram += self.solver.program[charIndex]
         if len(self.solver.program) != len(newProgram) + 1:
            raise ValueError(f"Failed to remove '{instruction}' from program\nOld: {self.solver.program}\nNew: {newProgram}")
         self.solver.program = newProgram
      def furthest_distance(self) -> int:
         furthest:list[str|int] = ["error",0]
         for possibleInstruction in ["r","o","y","g","b","v"]:
            possibleTravel = self.solver.next_waypoint_distance(possibleInstruction,str(self.currentWaypoint))
            if possibleTravel > int(furthest[1]) and possibleInstruction in self.solver.program:
               furthest = [possibleInstruction,possibleTravel]
         if furthest[0] == "error" or furthest[1] == 0:
            raise ValueError(f"Failed to find a next way point using the current waypoint {self.currentWaypoint} and the remaining instructions:\n{self.solver.program}")
         else:
            self.currentWaypoint = furthest[0]
            self.remove_instruction(str(furthest[0]))
            return int(furthest[1])

      def main(self) -> int:  # work out the longest distance that can be travelled by the values given in a set of instructions
         distance = 0
         while len(self.solver.program) > 0:
            #print(f"Current waypoint: {self.currentWaypoint}, remaining instructions: {self.solver.program}")
            distance += self.furthest_distance()
         return distance

#print(solver.partA(solver(program)).main(program))
print(solver.partB(solver(program)).main())