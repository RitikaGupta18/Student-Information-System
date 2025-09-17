import oracledb as orc
import sys
sys.path.append("D:/ practice coding")
from Namevalidationprocess import validate
from Namevalidationexcept import ZeroLengthError, SpaceError, InvalidNameError
class Student():
    def getStudval(self):
        self.sno=int(input("Enter Student Number:"))
        self.name=validate(input("Enter Student Name:"))
        self.cgpa=float(input("Enter Student CGPA:"))
        self.cllg=validate(input("Enter Student College:"))
    def insertstuddata(self):
        while(True):
            try:
                self.getStudval()
                con = orc.connect("system/tiger@localhost/orcl")
                cur = con.cursor()
                iq = "insert into student values(%d,'%s',%f,'%s')"
                cur.execute(iq % (self.sno, self.name, self.cgpa,self.cllg))
                con.commit()
                print("{} Record Inserted".format(cur.rowcount))
                ch = input("Do you want to Insert Another Record(yes/no):")
                if (ch == 'no'):
                    print("Thanks for using this Program")
                    break

            except orc.DatabaseError as db:
                print("Problem with Oracle Database", db)
            except ValueError:
                print("Don't Enter Alphanum, str and symbols")
            except ZeroLengthError:
                print("\t You must enter your Student name and College name")
            except SpaceError:
                print("\tDon't enter space for Student name and College name")
            except InvalidNameError:
                print("\tStudent Name and College name is invalid")


#main program
#s=Student()
#s.insertstuddata()



