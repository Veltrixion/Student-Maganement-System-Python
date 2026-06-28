Student_Details = {}

while True:
    print("Add Student ==> 1")
    print("View All Students ==> 2")
    print("Search Student ==> 3")
    print("Find Topper ==> 4")
    print("Calculate Average Marks ==> 5")
    print("Exit ==> 6")

    choose = int(input("Enter your Choice:"))

    if(choose == 1):
        print("\n---------Selected Add Student---------")
        
        name = str(input("Enter Student's Name:"))
        roll_no = int(input("Enter the Roll no. of Student:"))
        age = int(input("Enter the age of the Student:"))
        eng = float(input("Enter English Subject Marks:"))
        maths = float(input("Enter Maths Subject Marks:"))
        science = float(input("Enter science Subject Marks:"))

        Student_Details[roll_no] = {
            "Name" : name,
            "Age" : age,
            "Marks" :[eng , maths, science]
            }


    elif(choose == 2):
        print("\n------------Selected View All Students-----------")

        if not Student_Details:
            print("No Student Details Found!!!")

        else:
            for i in Student_Details:
                print("Name:", Student_Details[i]["Name"])
                print("Roll No:", i)
                print("Age:", Student_Details[i]["Age"])
                print("English Marks:", Student_Details[i]["Marks"][0])
                print("Maths Marks:", Student_Details[i]["Marks"][1])
                print("Science Marks:", Student_Details[i]["Marks"][2])
                print()

    
    elif(choose == 3):
        print("\n-----------Selected Search Students-----------")

        query = roll_no
        query = int(input("Enter the Roll no. of the Student to be searched:"))

        if(query in Student_Details):
            print("Roll No:", query)
            print("Name:", Student_Details[query]["Name"])
            print("Age:", Student_Details[query]["Age"])
            print("English Marks:", Student_Details[query]["Marks"][0])
            print("Maths Marks:", Student_Details[query]["Marks"][1])
            print("Science Marks:", Student_Details[query]["Marks"][2])
            print()


        else:
            print("NO STUDENT FOUND!!!")


    elif(choose == 4):
        print("\n-----------Selected Find Topper-----------")

        if not Student_Details:
          print("No Students Added Yet!")

        else:
            Topper = None
            topper_Percentage = -1

            for Student in Student_Details:
                Percentage =((Student_Details[Student]["Marks"][0] + Student_Details[Student]["Marks"][1] + Student_Details[Student]["Marks"][2])/300) *100

                if Percentage > topper_Percentage:
                    topper_Percentage = Percentage
                    Topper = Student

            print("The Topper is:", Student_Details[Topper]["Name"])
            print("Roll No      :", Topper)
            print(f"Percentage   : {topper_Percentage:.2f}%")



    elif(choose == 5):
        print("\n------------Selected Calculate Average Percentage of Class----------")

        if not Student_Details:
            print("No Students Added Yet!")

        else:
            Total_Percentage_of_Class = 0
            for avg in Student_Details:

                Calculation = ((Student_Details[avg]["Marks"][0] + Student_Details[avg]["Marks"][1] + Student_Details[avg]["Marks"][2])/300)*100
                Total_Percentage_of_Class += Calculation

            Average = Total_Percentage_of_Class / len(Student_Details)
                
            print(f"Average Percentage of the Studnets is:{Average:.2f}%")

    
    elif(choose == 6):
        print("Program Exited Successfully!!!")

        break


    else:
        print("Entered Wrong Input!!!")



    


            


    