class IOSstring:
    def _init_(self):
        self.str=""
    def getString(self):
        self.str=input("Enter a string:")
    def printString(self):
        print(self.str.upper())

ob=IOSstring()
ob.getString()
ob.printString()  