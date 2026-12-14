#customer
from atm_operations import ATMoperations
from transactions import TransactionOperations
from bank_statement import BankStatement
class CustomerOperations:
    def __init__(self,database,hashing):
        self.database=database
        self.hashing=hashing
        self._account_id=input("Enter your Account ID : ")
        if not self.record_from_db():
            return
        self.status=self.__checking_status()
        if not self.status:
            return
        self._atmOperations=ATMoperations(self._account_id,self.database,self.hashing)
        self._transfer=TransactionOperations(self._account_id,self.database,self.hashing)
        self._statement=BankStatement(self._account_id,self.database)
        self.Atm_operations()
        
        
    def record_from_db(self):
        self._data=self.database.fetch_single_record('accounts','account_id',self._account_id)
        if self._data is False:
            input('=> press ENTER  to continue ... ')
            return False
        return True   

    def __checking_status(self):
        if self._data is None:
            print("!----- ACCOUNT NOT FOUND -----!")
            input('press ENTER  to continue ... ')
            return False
        if self._data["account_status"] in ("FROZEN", "CLOSED"):
            print(f"!----- WE'RE SORRY, YOUR ACCOUNT IS {self._data['account_status']} -----!")
            input('=> press ENTER to continue ... ')
            return False
        return True


    def Atm_operations(self):
        while True:
            print("\n  +" + "-" * 35 + "+")
            print("  |" + " " * 10 + "ATM OPERATIONS" + " " * 11 + "|")
            print("  +" + "-" * 35 + "+")

            print("  |                                   |")
            print("  |  1.  Deposit                      |")
            print("  |  2.  Withdraw                     |")
            print("  |  3.  Check Balance                |")
            print("  |  4.  Change PIN                   |")
            print("  |  5.  Transfer                     |")
            print("  |  6.  Bank Statement               |")
            print("  |  7.  Exit                         |")
            print("  |                                   |")

            print("  +" + "-" * 35 + "+")

            choice = input("\n  Select an operation => ").strip().upper()

            if choice in ('7', 'EXIT'):
                print("\n  &----- Thank you for using BankNexus ATM -----&")
                break

            if choice not in ('1', 'DEPOSIT', '2', 'WITHDRAW',
                            '3', 'CHECK BALANCE', '4', 'CHANGE PIN',
                            'D', 'W', 'CB', 'CP','5','TRANSFER','TRANS','6','BANK STATEMENT','BS','STATEMENT'):
                print("\n  !- INVALID CHOICE! -!")
                continue

            if choice in ('1', 'DEPOSIT', 'D'):
                self._atmOperations.deposit()
                return

            elif choice in ('2', 'WITHDRAW', 'W'):
                self._atmOperations.withdraw()
                return

            elif choice in ('3', 'CHECK BALANCE', 'CB'):
                self._atmOperations.check_balance()
                return

            elif choice in ('4', 'CHANGE PIN', 'CP'):
                self.hashing.changing_pin(self._data['account_id'])
                return

            elif choice in ('5', 'TRANSFER', 'TRANS'):
                self._transfer.transfer()
                return

            elif choice in ('6', 'BANK STATEMENT', 'BS','STATEMENT'):
                if self.hashing.checking_pin(self._account_id):
                    self._statement.print_statement()
                return

        