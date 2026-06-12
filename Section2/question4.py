class AgeVerification:
    def set_age(age):
        age = 0
        print("Age Verification")
        try:
            age = int(input("Enter Your age in Numers Only : "))
        except:
            print("Only use integer for Your Age")
        
        finally:
            
            if age< 0:
                print("Value Error : Age can not be Negative")
            elif age<18 :
                print("Under Age Error: Age can not be less than 18")
            elif age > 100 :
                print("Invalid Age Error : Age can not be greater than 100")
            else:
                print("Valid Age, Your age is : ", age)
                
verify = AgeVerification()
verify.set_age()