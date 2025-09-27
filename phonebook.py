import csv

file = open("phonebook.csv", "a")

name = input("Name: ")
number = input("Number: ")

writer = csv.writer(file)
writer.writerow( [name,number])

file.close()





# people = [
# {"name":"Yullia","number": "+1 623 7653 7537"}
# {"name": "David","numbr":"+1 234 344 3443"}
# {"name": "john","number":"+1 345 678 4332"}
# ]

# name = input("Name: ")
# for person in people:
#     if person["name"] == name:
#         number == person["number"]
#         print(f"found {number}")
#         break
# else:
#     print("not found")
# names =["Yuliia","David","John"]

# name = input("Name: ")

# for n in names:
#     if name == n:
#         print("Found")
#         break
# else:
#     print("Not found")