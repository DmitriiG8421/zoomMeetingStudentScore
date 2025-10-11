import csv

import pandas as pd

chat_file = open("meeting_saved_new_chat.txt", "r")
list_of_chat = chat_file.readlines()


list_of_names = []
for i in range(0, len(list_of_chat) - 1, 2):
    if list_of_chat[i].split()[2] != "Faruk":
        list_of_names.append(list_of_chat[i].split()[2])

list_of_names_distinct = list(set(list_of_names))

print(list_of_names_distinct)

all_values_of_students = []
for student in list_of_names_distinct:
    counter = 0
    for i in list_of_names:
        if i == student:
            counter = counter + 1
    all_values_of_students.append({"Name": student, "Points": counter})


fieldnames = ["Name", "Points"]
with open("spreadsheet_student_points.csv", mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()  # Write header row
    writer.writerows(all_values_of_students)  # Write data rows
