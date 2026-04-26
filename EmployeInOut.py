class Employe:
    def __init__(self):
       print("Employee created")
    def __del__(self):
        print("destructer called")

def createobject():
    print("making object")
    obj=Employe()
    print("function end")
    return obj


print("calling create object function")
obj1=createobject()
print("Program Ends")
