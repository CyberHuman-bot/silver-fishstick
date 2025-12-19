try : 
    n1, n2 = eval(input("Enter a number sepparated by a comma."))
    res = n1 / n2
    print("The result is ", res)
except ZeroDivisionError :
    print("DIVIDING BY ZERO IS A CRIME IN PY")
except SyntaxError :
    print("SEPARATE THE WITH A COMMA")
except :
    print("WRITE THE THING CORRECTLY")
else:
    print("WONDERFUL")
finally :
    print('Process 467 has been killed.')