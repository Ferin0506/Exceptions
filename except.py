try:
    num1, num2=eval(input("Please enter 2 numbers seperated by a comma: "))
    result=num1/num2
    print("Result is", result)

#Using multiple except blocks for different types of errors
except ZeroDivisionError:
    print("DIvision by zero is error")

except SyntaxError:
    print("Comma is missing. Enter numbers seperated by commas like this 1, 2")

except:
    print("Wrong Input")

else:
    print("No exceptions")

finally:
    print("This will excute no matter what")