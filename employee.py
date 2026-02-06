class employee():
    def __init__(self):
        print("Object called...")

    def __del__(self):
        print("Destructor called")

def obj():
    print("Calling object function...")
    obj= employee()
    print("Function end")
    return obj

print("Program starts here")
o= obj()
print("Program ends")