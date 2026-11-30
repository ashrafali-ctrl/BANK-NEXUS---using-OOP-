#main program file
from creating_account import CreateAccount
from customer import CustomerOperations
from pin_security import PasswordCoding
from database_operations import DatabaseOperations

database = DatabaseOperations()
try:
    connection_status=database.check_connection()
    if not connection_status:
        print("!----- SORRY, FAILED TO CONNECT WITH DATABASE -----!")
        raise SystemExit
    hashing = PasswordCoding(database)

    while True:
        print("\n" + "*" * 35)
        print(" " * 12, "BANKNEXUS ATM")
        print("*" * 35)
        print("1. Create Account")
        print("2. Customer Operations")
        print("3. Exit")
        print("-" * 35)

        choice = input("Select an option (1-3) => ").strip().upper()

        if choice in ('1', 'CREATE ACCOUNT','CA'):
            account = CreateAccount(database, hashing)
            if account.creating_status is not False:
                if database.inserting_customer_details(account):
                    print("*----- DATA STORED SUCCESSFULLY -----*")
                else:
                    print("!----- FAILED TO STORE DATA -----!")
            else:
                print('!----- ACCOUNT CREATION FAILS -----!')

        elif choice in ('2', 'CUSTOMER OPERATIONS', 'CO'):
            CustomerOperations(database, hashing)
        
        elif choice in ('3', 'EXIT'):
            print("&----- Thank you for using BankNexus Application -----&")
            break
        
        else:
            print("!----- INVALID CHOICE! Please enter 1, 2, or 3 -----!")
finally:
    database.close()
