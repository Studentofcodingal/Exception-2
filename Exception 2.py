try:
    num1 = int(input("Enter a number : "))
    num2 = int(input("Enter a number : "))
    result = num1/num2
    result1 = 100/num1*num2
    print("Result is : ", result)
except ZeroDivisionError:
    print("Division by 0 = not allowed")
except ValueError:
    print("Pls enter numerical value")
except NameError as ex:
    print("THe exception is ", ex)
except:
    print("error occured")
finally:
    print("I will execute no matter what happens")