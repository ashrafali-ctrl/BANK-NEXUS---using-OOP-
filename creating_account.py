#account creation
from datetime import datetime
import random
class CreateAccount:
    def __init__(self,database,hashing):
        self.database=database
        self.hashing=hashing
        self.customer_info()

        
    def customer_info(self):
                while True:
                    self.cname=input("Enter your Name => ").strip()
                    if self.cname == "" or self.cname.isdigit():
                        print('!----- INVALID NAME ENTERED -----!')
                    else:
                        break
                while True:    
                    self.fname=input("Enter your Father Name => ").strip()
                    if self.fname == '' or self.fname.isdigit():
                        print('!----- INVALID NAME ENTERED -----!')
                    else:
                        break
                self.DOB()
                if not self.mobile_num():
                    input('press ENTER to continue ...')
                    self.creating_status=False
                    return 
                self.creating_status=True
                self.address=input("Enter you Address => ")
                self.customer_id_generation()
                self.account_number()
                if not self.validate():
                    input('press ENTER to continue ...')
                    self.creating_status = False
                    return 
                self.creating_status=True
                
                print("=> Your account ID is ", self.account_id)
                self._coded_pin=self.hashing.creating_pin(self)
                self.account_type='SAVINGS'
                self.intial_deposite()
                self.account_status='ACTIVE'
                self.time()
                input('=> Press ENTER to continue ...')
                self.account_info()
                input('=> PRESS ENTER TO STORE DATA INTO DATA-BASE : ')
                return True
    
    def account_number(self):
        account_number=random.randint(1000000000,9999999999)
        self.account_id=str(account_number)

    def validate_account_id(self):
        while True:
            self.data=self.database.fetch_single_record('accounts','account_id',self.account_id)
            if  self.data is False:
                return False
            if self.data is not None:
                self.account_number()
            else:
                return True
    
    def intial_deposite(self):
        while True:
            self.amount=input("Intial Deposite = ")
            if self.amount.isdigit():
                self.amount=int(self.amount)
                if self.amount >= 1:
                    print(f"--- You deposited {self.amount} /- in your account as Intial Deposite --- ")
                    break
                else:
                    print("!- AMOUNT MUST BE GREATER THAN ZERO -!")
            else:
                print("!- INVALID -!")


    def customer_id_generation(self):
        self.customer_id = "C" + str(random.randint(1, 9999)).zfill(4)

    def validating_customer_id(self):
        while True:
            self.data=self.database.fetch_single_record('customers','customer_id',self.customer_id)
            if self.data is False:
                return False
            if self.data is not None:
                self.customer_id_generation()
            else:
                return True
    
    def DOB(self):
        while True:
            try:
                date_of_birth=input("Enter your date of birth (DD-MM-YYYY): ")
                self.date_of_birth=datetime.strptime(date_of_birth, "%d-%m-%Y").date()
            except ValueError:
                print("!--- INVALID DATE FORMATE ENTERED ---!")
            else:
                if self.date_of_birth > datetime.now().date():
                    print("!--- DATE OF BIRTH CANNOT BE IN THE FUTURE ---!")
                    continue
                print("Your Date of Birth : ",self.date_of_birth)
                break

    def mobile_num(self):
        while True:
            self.phone_number=input("Enter your phone number : ")
            self.phone_number=self.phone_number.strip()
            if self.phone_number.isdigit() and len(self.phone_number) == 10 and self.phone_number[0] in "6789":
                self.data=self.database.fetch_single_record('customers','phone_number',self.phone_number)
                if self.data is False:
                    return False
                if self.data is None:
                    return True
                else:
                    print("!--- PHONE NUMBER ALREADY EXISTS ---!")
            else:
                print("!----- INVALID DATA ENTERED -----!")
    
    def time(self):
        self.created_at= datetime.now()

    def validate(self):
            if not self.validating_customer_id():
                return False
            if not self.validate_account_id():
                return False
            return True

    def details_into_file(self, pin):
        """Append the account identifiers and PIN to the owner's local record."""
        with open("customers_info.txt", "a", encoding="utf-8") as customers_info:
            customers_info.write(str([[self.customer_id, self.account_id, pin]]) + "\n")

    def account_info(self):
        print("+" + "-" * 48 + "+")
        print("|" + " " * 15 + "ACCOUNT INFORMATION" + " " * 14 + "|")
        print("+" + "-" * 48 + "+")

        print(f"| Account Holder ID   : {self.customer_id:<25}|")
        print(f"| Account Holder Name : {self.cname:<25}|")
        print(f"| Father's Name       : {self.fname:<25}|")
        print(f"| Date of Birth       : {self.date_of_birth!s:<25}|")
        print(f"| Phone Number        : {self.phone_number!s:<25}|")
        print(f"| Address             : {self.address:<25}|")
        print(f"| Account ID          : {self.account_id:<25}|")
        print(f"| Account Type        : {self.account_type:<25}|")
        print(f"| Account Balance     : {self.amount:<25}|")
        print(f"| Account Status      : {self.account_status:<25}|")
        print(f"| Account Created At  : {self.created_at!s:<25}|")

        print("+" + "-" * 48 + "+")