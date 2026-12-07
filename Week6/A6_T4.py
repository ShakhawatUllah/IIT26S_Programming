print("Program starting.")
print("This program analyses a list of names from a file.")

filename = input("Insert filename to read: ")

print(f'Reading names from "{filename}".')

names = ""

with open(filename, "r") as file:
    for line in file:
        name = line.strip()
        if name != "":
            names += name + ";"

print("Analysing names...")

name_list = names.split(";")
name_list = name_list[:-1]

name_count = len(name_list)

shortest_name = min(name_list, key=len)
longest_name = max(name_list, key=len)

total_length = 0
for name in name_list:
    total_length += len(name)

average_length = total_length / name_count

print("Analysis complete!")
print("#### REPORT BEGIN ####")
print(f"Name count - {name_count}")
print(f"Shortest name - {len(shortest_name)} chars")
print(f"Longest name - {len(longest_name)} chars")
print("Average name - {:.2f} chars".format(average_length))
print("#### REPORT END ####")

print("Program ending.")