# Advent of Code 2026 Day 7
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

DEBUG = False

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
      newLines:list[str] = []
      for line in lines:
         newLines.append(line.strip())
      self.lines = newLines
   def print(self):
      for line in self.lines:
         print(line)
   def turn_instructions_into_dict(self) -> dict[str,str|list[int]]:
      instructionsDict:dict[str,str|list[int]] = {}
      for line in self.lines:
         if "," in line:
            try:
               int(str(" ".join(line.split(" ")[1:]).strip().replace("is at ","").replace(",","")))
               instructionsDict[line.split(" ")[0]] = [int(" ".join(line.split(" ")[1:]).strip().replace("is at ","").split(",")[0]) , int(" ".join(line.split(" ")[1:]).strip().replace("is at ","").split(",")[1])]
            except ValueError:
               instructionsDict[line.split(" ")[0]] = " ".join(line.split(" ")[1:]).strip().replace("is at ","")
         else:
            instructionsDict[line.split(" ")[0]] = " ".join(line.split(" ")[1:]).strip().replace("is at ","")
      return instructionsDict
   def translate_instruction(self,letter:str,instructionsDict:dict[str,str|list[int]]|None=None) -> dict[str,str|list[int]]:
      if instructionsDict == None: instructionsDict = self.turn_instructions_into_dict() # for testing individual functions during development
      instruction = instructionsDict[letter]
      if "from" not in instruction:
         raise ValueError(f"Instruction for {letter} is not a valid translation instruction: {instruction}")
      fromLetter = str(instruction).split("from ")[1]
      if type(instructionsDict[str(fromLetter)]) != list:
         raise ValueError(f"Coordinates for {fromLetter} haven't been calculated yet (needed for translation to {letter})")
      translation:list[int] = [int(str(instruction).split(" from")[0].replace("is ","").split(",")[0]),int(str(instruction).split(" from")[0].replace("is ","").split(",")[1])]
      x = int(instructionsDict[str(fromLetter)][0]) + translation[0]
      y = int(instructionsDict[str(fromLetter)][1]) + translation[1]
      instructionsDict[letter] = [x,y]
      return instructionsDict
   def between_instruction(self,letter:str,instructionsDict:dict[str,str|list[int]]|None=None):
      if instructionsDict == None: instructionsDict = self.turn_instructions_into_dict() # for testing individual functions during development
      instruction = instructionsDict[letter]
      if "between" not in instruction:
         raise ValueError(f"Instruction for {letter} is not a valid between instruction: {instruction}")
      betweenLetters:list[str] = [str(instruction).split("between ")[1].split(" and")[0].strip() , str(instruction).split(" and ")[1].strip()]
      for entry in betweenLetters:
         if type(instructionsDict[str(entry)]) != list:
            raise ValueError(f"Coordinates for {entry} haven't been calculated yet (needed to know {letter} is between it and another value)")
      x = ( int(instructionsDict[betweenLetters[0]][0]) + int(instructionsDict[betweenLetters[1]][0]) ) /2
      y = ( int(instructionsDict[betweenLetters[0]][1]) + int(instructionsDict[betweenLetters[1]][1]) ) /2
      instructionsDict[letter] = [int(x),int(y)] # I'm assuming there isn't decimal coordinates?
      return instructionsDict
   def sort_instructions(self) -> tuple[dict[str,list[int]|str], dict[str,str]]:
      # make dictionary (turning "is at" into coordinates)
      coordaintesDict:dict[str,list[int]|str] = self.turn_instructions_into_dict()
      # bruteforce the coordinates of all letters
      done = False
      remove:list[str] = []
      unsolved:dict[str,str] = {}
      while done == False:
         solved = 0
         for item in remove:
            unsolved[item] = coordaintesDict[item] # type: ignore <- vscode makes sad red lines
            coordaintesDict.pop(item)
            remove:list[str] = []
         for letter in coordaintesDict:
            if "from" in coordaintesDict[letter]:
               if str(coordaintesDict[letter]).split("from ")[1].strip() not in coordaintesDict:
                  remove.append(letter) # remove red herrings with no coordinates to be worked out
                  continue
               try:
                  coordaintesDict = self.translate_instruction(letter,coordaintesDict)
               except ValueError:
                  continue
            elif "between" in coordaintesDict[letter]:
               if str(coordaintesDict[letter]).split("between ")[1].split(" and")[0].strip() not in coordaintesDict or str(coordaintesDict[letter]).split(" and ")[1].strip() not in coordaintesDict:
                  remove.append(letter) # remove red herrings with no coordinates to be worked out
                  continue
               try:
                  coordaintesDict = self.between_instruction(letter,coordaintesDict)
               except ValueError:
                  continue
            elif type(coordaintesDict[letter]) == list:
               solved += 1
               if solved == len(coordaintesDict):
                  done = True
               continue
            else:
               raise ValueError(f"Unrecognised instruction for '{letter}': {coordaintesDict[letter]}")
      return coordaintesDict,unsolved
   class partA:
      def __init__(self, solver_instance: "solver"):
         self.solver = solver_instance
      def find_shovel(self) -> str:
         coordaintesDict, _ = self.solver.sort_instructions()
         return str(coordaintesDict['SHOVEL'][0])+","+str(coordaintesDict['SHOVEL'][1])
         
#listthingy = solver.partA(solver(lines)).translate_instruction("B")
#print(solver.partA(solver(lines)).between_instruction("D",listthingy))
print(solver.partA(solver(lines)).find_shovel())