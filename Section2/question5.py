class Login:
    __password = "python@123"
    __attempts = 3
    
    def login(self,password):
        status = True
        if password == self.__password:
            print("Login Successfull")
        else : status = False
        
        try: 
            status == True
        except: 
            self.__attempts -= 1
            print("Incorrect Password, You have",self.__attempts,"Attempts left")

            try: 
                self.__attempts != 0
            except:
                print("Account Locked Error : Your Account has been locked")
            finally:
                print("Try After Some Time")
            
login = Login()

password = input("Enter Your Password : ")
login.login(password)