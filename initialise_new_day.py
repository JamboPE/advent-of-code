from datetime import datetime
import os
import requests
import credentials

current_day = datetime.now().day
current_year = datetime.now().year

if datetime.now().hour < 5:
    current_day -= 1

option = input("Time travel? (y/N)")
if str(option).lower().strip() == "y":
    current_year = int(input(f"Please give the desired year in the format '{current_year}': "))
    current_day = int(input(f"Please give the desired day in the format '{current_day}': "))

directory = f"{current_year}/Day {current_day}"
python_file = directory + f"/AOC_Day{current_day}.py"

def create_file(file_name:str):
    try:
        created_file = open(file_name, "x")
    except:
        print("Uhh boss,",file_name,"already exists")
        exit()
    created_file.close()

if datetime.now().month != 12 or current_day < 1 or current_day > 25:
    print("It's not Advent yet!")
    exit()

try:
    os.mkdir(str(current_year))
except:
    print(current_year,"folder found")
else:
    print("Created",current_year,"folder")

try:
    os.mkdir(directory)
except:
    print("Uhh boss,",directory,"already exists")
    exit()
create_file(python_file)
create_file(directory + "/dev_input")

py_file = open(python_file, "w")
py_file.write(f"# Advent of Code {current_year} Day {current_day}")
template = open("template.py", "r")
py_file.write(template.read())
template.close()
py_file.close()

input_file = f"{directory}/input"
with open(input_file, "w") as f:
    f.write(requests.get(f"https://adventofcode.com/{current_year}/day/{current_day}/input",headers={"cookie": credentials.cookie}).text)

print("Done!")