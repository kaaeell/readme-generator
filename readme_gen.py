import os
import sys

# this program makes a readme file automatically
# i spent like 3 days on this :)
# how to use: python readme_gen.py (put your folder path after it)

def main():

    # get the folder from user
    if len(sys.argv) < 2:
        folder = input("enter your project folder path: ")
    else:
        folder = sys.argv[1]

    # check if folder exists
    if not os.path.exists(folder):
        print("error: folder not found")
        return

    print("scanning folder...")

    # find all python files
    python_files = []
    for filename in os.listdir(folder):
        if filename.endswith(".py"):
            python_files.append(filename)

    if len(python_files) == 0:
        print("no python files found :(")
        return

    print("found " + str(len(python_files)) + " python files")

    # get project name from folder
    project_name = os.path.basename(folder)

    # ask user for some info
    print("\nanswer these questions for your readme:")
    description = input("what does your project do? ")
    author = input("your name: ")
    how_to_run = input("how do you run it? (ex: python main.py): ")

    # check if there is a requirements.txt
    dependencies = []
    req_path = os.path.join(folder, "requirements.txt")
    if os.path.exists(req_path):
        req_file = open(req_path, "r")
        for line in req_file:
            line = line.strip()
            if line != "" and not line.startswith("#"):
                dependencies.append(line)
        req_file.close()
        print("found requirements.txt with " + str(len(dependencies)) + " packages")

    # look inside each python file for functions
    # i learned about this in class
    all_functions = []
    for file in python_files:
        filepath = os.path.join(folder, file)
        f = open(filepath, "r")
        lines = f.readlines()
        f.close()

        for line in lines:
            line = line.strip()
            if line.startswith("def "):
                # get just the function name
                func_name = line[4:]  # remove "def "
                func_name = func_name.split("(")[0]  # remove everything after (
                if not func_name.startswith("_"):  # skip private functions
                    all_functions.append(func_name + "() in " + file)

    # now build the readme string
    # i used a lot of \n for new lines
    readme = ""

    readme += "# " + project_name + "\n"
    readme += "\n"
    readme += "## About\n"
    readme += description + "\n"
    readme += "\n"

    readme += "## How to Install\n"
    readme += "1. clone the repo\n"
    readme += "```\n"
    readme += "git clone https://github.com/" + author + "/" + project_name + "\n"
    readme += "```\n"

    if len(dependencies) > 0:
        readme += "2. install requirements\n"
        readme += "```\n"
        readme += "pip install -r requirements.txt\n"
        readme += "```\n"
    readme += "\n"

    readme += "## How to Run\n"
    readme += "```\n"
    readme += how_to_run + "\n"
    readme += "```\n"
    readme += "\n"

    readme += "## Files\n"
    for file in python_files:
        readme += "- " + file + "\n"
    readme += "\n"

    # only add functions section if we found some
    if len(all_functions) > 0:
        readme += "## Functions\n"
        for func in all_functions:
            readme += "- " + func + "\n"
        readme += "\n"

    if len(dependencies) > 0:
        readme += "## Requirements\n"
        for dep in dependencies:
            readme += "- " + dep + "\n"
        readme += "\n"

    readme += "## Author\n"
    readme += "made by " + author + "\n"

    # save the file
    output_path = os.path.join(folder, "README.md")
    output_file = open(output_path, "w")
    output_file.write(readme)
    output_file.close()

    print("\ndone! README.md was created in " + folder)
    print("go check it out :)")

# run the main function
main()
