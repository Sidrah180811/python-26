class IOSString():
    def __init__(self):
        self.str=""

    def getString(self):
        self.str=input("Enter a string")

    def printString(self):
        print("String in uppercase is: ",self.str.upper())

ob= IOSString()

ob.getString()
ob.printString()

ob1=IOSString()

ob1.getString()
ob1.printString()
