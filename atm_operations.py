from datetime import datetime
#ATM OPERATIONS
class ATMoperations:
    def __init__(self,account_id,database,hashing):
        self._database=database
        self._account_id=account_id
        self.hashing=hashing
        self._ready = self._load_account_data()
    
    def _load_account_data(self):
         self._account_data=self._database.fetch_single_record(
             'accounts','account_id',self._account_id)
         if not self._account_data:
              input('press ENTER to continue ... ')
              return False
         if self._account_data is None:
              print('!----- SORRY, FAILED TO FIND ACCOUNT DATA -----!')
              return False
         self._amount=self._account_data['balance']
         return True

    def deposit(self):
         if not self._ready:
              print("!----- ACCOUNT DATA IS UNAVAILABLE -----!")
              return
         self.__deposit_amount()

    def withdraw(self):
         if not self._ready:
              print("!----- ACCOUNT DATA IS UNAVAILABLE -----!")
              return
         self.__withdraw_amount()
    
    def __deposit_amount(self):
        title = "DEPOSIT SECTION"
        print("\n  +" + "-" * (len(title) + 20) + "+")
        print(f"  | {title} |")
        print("  +" + "-" * (len(title) + 20) + "+")

        if self.hashing.checking_pin(self._account_id):
            while True:
                    amount = input("Enter amount to deposit => ")
                    

                    if amount.isdigit():
                            amount = int(amount)

                            if amount >= 1:
                                self._amount = self._amount + amount
                                if self._persist_balance():
                                    rows = [
                                        ("Amount Deposited", f"{amount}/-"),
                                        ("Available Balance", f"{self._amount}/-"),
                                    ]
                                    label_width = max(len(label) for label, value in rows)
                                    value_width = max(len(value) for label, value in rows)
                                    border = "+" + "-" * (label_width + 2) + "+" + "-" * (value_width + 2) + "+"

                                    print(f"\n  {border}")
                                    print(f"  | {'DEPOSIT SUMMARY':^{label_width + value_width + 3}} |")
                                    print(f"  {border}")
                                    for label, value in rows:
                                        print(f"  | {label:<{label_width}} | {value:<{value_width}} |")
                                    print(f"  {border}")
                                    self.transaction_status=self._database.update_transactions(None,self._account_id,"DEPOSIT",amount,self.updated_at)
                                    if self.transaction_status:
                                            print('----- TRANSACTION RECORDED SUCCESSFULLY -----')
                                    if not self.transaction_status:
                                            print('WARNING : !--- FAILED TO RECORD TRANSACTION ---!')
                                            return
                                    input('PRESS ENTER TO CONTINUE => ')
                                    break
                                else:
                                     message = "SORRY, DEPOSIT FAILED"
                                     print("\n  +" + "-" * (len(message) + 2) + "+")
                                     print(f"  | {message} |")
                                     print("  +" + "-" * (len(message) + 2) + "+")
                                     self._amount = self._amount - amount
                                     return
                            else:
                                message = "Amount must be greater than zero"
                                print("\n  +" + "-" * (len(message) + 2) + "+")
                                print(f"  | {message} |")
                                print("  +" + "-" * (len(message) + 2) + "+")
                    else:
                            message = "Invalid amount"
                            print("\n  +" + "-" * (len(message) + 2) + "+")
                            print(f"  | {message} |")
                            print("  +" + "-" * (len(message) + 2) + "+")
        else:
             return
        
    
    def __withdraw_amount(self):
        title = "WITHDRAW SECTION"
        print("\n  +" + "-" * (len(title) + 2) + "+")
        print(f"  | {title} |")
        print("  +" + "-" * (len(title) + 2) + "+")

        if self.hashing.checking_pin(self._account_id):
            while True:
                amount = input("Enter amount to withdraw => ")
                
                if amount.isdigit():
                        amount = int(amount)

                        if amount >= 1:
                            if amount <= self._amount:
                                self._amount = self._amount - amount
                                if self._persist_balance():
                                    rows = [
                                        ("Amount Withdrawn", f"{amount}/-"),
                                        ("Available Balance", f"{self._amount}/-"),
                                    ]
                                    label_width = max(len(label) for label, value in rows)
                                    value_width = max(len(value) for label, value in rows)
                                    border = "+" + "-" * (label_width + 2) + "+" + "-" * (value_width + 2) + "+"

                                    print(f"\n  {border}")
                                    print(f"  | {'WITHDRAWAL SUMMARY':^{label_width + value_width + 3}} |")
                                    print(f"  {border}")
                                    for label, value in rows:
                                        print(f"  | {label:<{label_width}} | {value:<{value_width}} |")
                                    print(f"  {border}")
                                    self.transaction_status=self._database.update_transactions(self._account_id,None,"WITHDRAWAL",amount,self.updated_at)
                                    if self.transaction_status:
                                        print('----- TRANSACTION RECORDED SUCCESSFULLY -----')
                                    if not self.transaction_status:
                                        print('WARNING : !--- FAILED TO RECORD TRANSACTION ---!')
                                        return
                                    input('PRESS ENTER TO CONTINUE => ')
                                    break
                                else:
                                     message = "SORRY, WITHDRAWAL FAILED"
                                     print("\n  +" + "-" * (len(message) + 2) + "+")
                                     print(f"  | {message} |")
                                     print("  +" + "-" * (len(message) + 2) + "+")
                                     self._amount = self._amount + amount
                                     return
                            else:
                                message = "Insufficient balance"
                                print("\n  +" + "-" * (len(message) + 2) + "+")
                                print(f"  | {message} |")
                                print("  +" + "-" * (len(message) + 2) + "+")
                                break
                        else:
                            message = "Amount must be greater than zero"
                            print("\n  +" + "-" * (len(message) + 2) + "+")
                            print(f"  | {message} |")
                            print("  +" + "-" * (len(message) + 2) + "+")
                else:
                        message = "Invalid amount"
                        print("\n  +" + "-" * (len(message) + 2) + "+")
                        print(f"  | {message} |")
                        print("  +" + "-" * (len(message) + 2) + "+")
        else:
             return

    def check_balance(self):
        if not self._ready:
            print("!----- ACCOUNT DATA IS UNAVAILABLE -----!")
            return

        if self.hashing.checking_pin(self._account_id):
            if not self._load_account_data():
                 print("!----- UNABLE TO REFRESH ACCOUNT BALANCE -----!")
                 return
            

            rows = [
                ("Customer ID", str(self._account_data['customer_id'])),
                ("Account Number", str(self._account_data['account_id'])),
                ("Available Balance", f"{self._account_data['balance']}/-"),
            ]
            label_width = max(len(label) for label, value in rows)
            value_width = max(len(value) for label, value in rows)
            border = "+" + "-" * (label_width + 2) + "+" + "-" * (value_width + 2) + "+"

            print(f"\n  {border}")
            print(f"  | {'ACCOUNT INFORMATION':^{label_width + value_width + 3}} |")
            print(f"  {border}")
            for label, value in rows:
                print(f"  | {label:<{label_width}} | {value:<{value_width}} |")
            print(f"  {border}")
            input("\nPress Enter to return back ...")
        else:
             return

    def _persist_balance(self):
         if self._account_data["account_status"] in ("FROZEN", "CLOSED"):
            print(f"!----- WE'RE SORRY, YOUR ACCOUNT IS {self._account_data['account_status']} -----!")
            input('=> press ENTER to continue ... ')
            return False
         self.check_status=self._database.updating_record(
             'accounts','balance',self._amount,'account_id',self._account_data['account_id'])
         self.updated_at=datetime.now()
         return self.check_status
