fileContent = open("testinput", "r")

input = []

for line in fileContent:
    if line != "\n":
        input.append(line.strip())

for content in input:
    print(content)
