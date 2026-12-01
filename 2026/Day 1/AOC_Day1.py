# Advent of Code 2026 Day 1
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
   lines = input_file.readlines()
   input_file.close()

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
   def get_ID_frequencies(self) -> dict[int,int]:
      tally: dict[int,int] = {}
      for line in self.lines:
         if int(line) not in tally:
            tally[int(line)] = 1
         else:
            tally[int(line)] += 1
      return tally
   class partA:
      def __init__(self, solver_instance: "solver"):
         self.solver = solver_instance
      def get_most_common_ID(self,numberFrequencies:dict[int,int]) -> int:
         mostFreq = None
         for number in numberFrequencies: mostFreq = number; break # Get first value in dict
         if mostFreq == None: raise ValueError("Dictionary of frequency of numbers is empty?") 
         for number,freq in numberFrequencies.items():
            if freq > numberFrequencies[mostFreq]:
               mostFreq = number
         return mostFreq
      def three_most_common_IDs(self) -> tuple[int,int,int]:
         frequencies = self.solver.get_ID_frequencies() # get dict of frequency of each ID
         firstMostCommon = self.get_most_common_ID(frequencies) # get most common ID
         frequencies.pop(firstMostCommon) # remove 1st most common ID to get 2nd most common
         secondMostCommon = self.get_most_common_ID(frequencies) # get 2nd most common ID
         frequencies.pop(secondMostCommon) # remove 2nd most common ID to get 3rd most common
         thirdMostCommon = self.get_most_common_ID(frequencies) # get 3rd most common ID
         return firstMostCommon,secondMostCommon,thirdMostCommon         
    
      def main(self) -> None: # solves the task for part A
         first,second,third = self.three_most_common_IDs()
         print(f"The three most common IDs are: {first}, {second}, and {third}")
         print(f"Multiplying them together gives: {first*second*third}")

   class partB:
      def __init__(self, solver_instance: "solver"):
         self.solver = solver_instance
      def get_least_common_ID(self,numberFrequencies:dict[int,int]) -> int:
         leastFreq = None
         for number in numberFrequencies: leastFreq = number; break # Get first value in dict
         if leastFreq == None: raise ValueError("Dictionary of frequency of numbers is empty?") 
         for number,freq in numberFrequencies.items():
            if freq < numberFrequencies[leastFreq]:
               leastFreq = number
         return leastFreq
      def three_least_common_IDs(self) -> tuple[int,int,int]:
         frequencies = self.solver.get_ID_frequencies() # get dict of frequency of each ID
         firstLeastCommon = self.get_least_common_ID(frequencies) # get least common ID
         frequencies.pop(firstLeastCommon) # remove 1st least common ID to get 2nd least common
         secondLeastCommon = self.get_least_common_ID(frequencies) # get 2nd least common ID
         frequencies.pop(secondLeastCommon) # remove 2nd least common ID to get 3rd least common
         thirdLeastCommon = self.get_least_common_ID(frequencies) # get 3rd least common ID
         return firstLeastCommon,secondLeastCommon,thirdLeastCommon         
      
      def main(self) -> None: # solves the task for part A
         first,second,third = self.three_least_common_IDs()
         print(f"The three least common IDs are: {first}, {second}, and {third}")
         print(f"Multiplying them together gives: {first*second*third}")

#solver.partA(solver(lines)).main() # Solve part A
solver.partB(solver(lines)).main() # Solve part B