f = open("Employee.txt", "w")
f.write("Employee Report System\n")
f.write("Yugvendra ,    Role - Developer")
f.write("Rohit sharma ,  Role - Tester")
f.write("Name -Ankit Paliwal    Role - Designer")
f.close()

f = open("Employee.txt", "r")
print(f.read())
f.close()

f = open("Employee.txt", "a")
f.write("\nName -Ankur Prajapati,    Role - Full Stck developer")
f.write("\nName -Nilesh Jain,    Role - Manager")
f.close()

f = open("Employee.txt", "r")
print(f.read())
f.close()