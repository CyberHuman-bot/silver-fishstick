try :
    num = int(input("Enter a number : "))
except ValueError as ex :
    print("Exception", ex)
finally :
    print("Code finished")