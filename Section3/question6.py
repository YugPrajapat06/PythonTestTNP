f = open("report.txt", "w")
f.write("Student Report System")
f.close()

while True:
    name = input("Enter Your Name : ")
    marks= int(input("Enter Your Marks : "))
    
    f = open("report.txt", "a")
    f.write("\nName : ",name,"      ","Marks : ",marks)
    f.close()
    print("Data Added successfully")
    
    choise = input("Are you want to add more data (y/n) : ")
    if choise == "n" or choise == "N":
        break
    