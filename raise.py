try : 
    global age
    age = int(input("enter your age : "))
    if age<18 :
        raise ValueError
    else :
        print("GREAT")
except ValueError:
    print("AgeError: age", age, "is not allowed")