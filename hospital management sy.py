class patient:
    def __init__(self, name, age,registration_number):
        self.name = name
        self.age = age
        self.registration_number = registration_number

    def display(self):
        print("Patient Name:", self.name)
        print("Patient Age:", self.age)
        print("registration number : ",self.registration_number)
patients = {}
while True:
    print("========================================")
    print(" 1 - get details ")
    print(" 2 - update detail ")
    print(" 3 - display detail ")
    print(" 4 - delete details ")
    print(" 5 - exit ")
    print("========================================")

    n = int(input("enter the number to display : "))

    if n == 1 :
        name = input("enter the name of the patient : ")
        age = input("enter the age of the patient : ")
        registration_number = input("enter the number to the patient : ")
        patients[registration_number] = patient(registration_number,name,age)
        print(" Details is created ")

    elif n == 2 :
        registration_number = input("enter the number of the patient : ")
        if registration_number in patients:
            phone_no = input("enter the phone number : ")
            address = input("enter the address : ")
            patients[registration_number].phone_no = phone_no
            patients[registration_number].address = address
            print("detail is updated")
        else:
            print(" number is not fount ")
    
    elif n == 3 :
        registration_number = input(" enter the number of the patient : ")
        if registration_number in patients :
            patients[registration_number].display()
        else:
            print("invail reg number ")
    
    elif n == 4 :
        registration_number = input("enter the number of the patient : ")
        if registration_number in patients :
            del patients[registration_number]
            print(" detail is deleted ")
        else:
            print("invail reg number ")
    
    elif n == 5 :
        print("exiting")
        break

    else :
        print("enter the given ")