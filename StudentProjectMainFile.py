from StudentProjectMenu import Menu
from StudentProjectCreate import Table
from StudentProjectAdd import Student
from StudentProjectDelete import Delete
from StudentProjectUpdate import Update
from StudentProjectSearch import Search
from StudentProjectView import View

class St:
    pass

# Main program
s = St()

while True:
    try:
        m = Menu()
        m.menu()
        ch = int(input("Enter Your Choice: "))
        match ch:
            case 1:
                s1 = Table()
                s1.createtablestudent()
            case 2:
                student = Student()
                student.insertstuddata()
            case 3:
                d = Delete()
                d.deletedata()
            case 4:
                u = Update()
                u.updatedata()
            case 5:
                s = Search()
                s.detailsearch()
            case 6:
                v = View()
                v.viewstudentdata()
            case 7:
                print("Thanks For using This Application")
                break
            case _:
                print("Your Selection of choice is Wrong---try again")
    except ValueError:
        print("Don't Try to enter Alphanumeric, str, or symbols")
