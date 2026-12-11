from datetime import datetime
class TransactionOperations:
    """Handles secure, atomic transfers between BankNexus accounts."""

    def __init__(self, account_id, database, hashing):
        self._account_id = str(account_id).strip()
        self._database = database
        self.hashing = hashing
        self._sender_account_data = None
        self.transaction_type='TRANSFER'

    def transfer(self):
        self.__transfer_amount()

    def __transfer_amount(self):
        """Authenticate the sender and transfer funds to another account."""

        print("\n")
        print("+" + "-" * 50 +"+")
        print("|" + " " * 15 + " TRANSFER AMOUNT " + " " * 18 + "|")
        print("+" + "-" * 50 +"+")

        if not self._load_sender_account():
            return False

        if not self.hashing.checking_pin(self._account_id):
            return False

        print("+" + "-" * 50 +"+")
        print("|" + " " * 16 + "RECIPIENT DETAILS" + " " * 17 + "|")
        print("+" + "-" * 50 +"+")

        while True:
            self.receiver_id = input("\n  Enter Recipient Account ID : ").strip()

            if not self.receiver_id.isdigit() or len(self.receiver_id) != 10:
                print("\n --- [!] Invalid account ID. Enter a 10-digit ID ---")
                continue

            if self.receiver_id == self._account_id:
                print("\n --- [!] You cannot transfer to the same account ---")
                continue

            break

        if not self._load_receiver_account():
            return False

        print("+" + "-" * 50 +"+")
        print("|" + " " * 16 + "TRANSFER DETAILS" + " " * 19 + "|")
        print("+" + "-" * 50 +"+")

        while True:
            amount_text = input("\n  Enter Transfer Amount : ").strip()

            if not amount_text.isdigit():
                print("\n  --- [!] Invalid amount. Enter numbers only ---")
                continue

            amount = int(amount_text)

            if amount <= 0:
                print("\n  --- [!] Amount must be greater than zero ----")
                continue

            if amount > self._sender_account_data["balance"]:
                print("\n !--- [!] Insufficient balance ---!")
                input("\n  Press ENTER to continue...")
                return

            break
        self.updating_records(amount)

    def updating_records(self,amount):
        self.updating_status=self._database.transferring_amount(self._account_id,self.receiver_id,amount)
        self.updated_at= datetime.now()
        if not self.updating_status:
            print('! ----- PROBLEM WHILE TRAFERRING AMOUNT ----- !')
            print('! ----- NO RECORDS CHANGED ----- !')
            input('Press ENTER to continue...')
            return
        if self.updating_status:
            print("\n")
            print("+" + "-" * 50 + "+")
            print("|" + " " * 15 + "TRANSFER SUCCESSFUL" + " " * 16 + "|")
            print("+" + "-" * 50 + "+")

            print("|  STATUES : Transaction completed successfully.   |")
            print("|" + " " * 50 + "|")
            print(f"|  From Account : {self._account_id:<33}|")
            print(f"|  To Account   : {self.receiver_id:<33}|")
            print(f"|  Amount       : Rs. {amount:<29}|")

            print("+" + "-" * 50 + "+")
            self.transaction_status=self._database.update_transactions(self._account_id,self.receiver_id,self.transaction_type,amount,self.updated_at)
            if self.transaction_status:
                print('----- TRANSACTION RECORDED SUCCESSFULLY -----')
            if not self.transaction_status:
                print('WARNING : !--- FAILED TO RECORD TRANSACTION ---!')
                return
            input("\n  Press ENTER to continue...") 

    def _load_sender_account(self):
        """Validate sender account."""

        if not self._account_id.isdigit() or len(self._account_id) != 10:
            print("\n !--- [!] Invalid account ID ---!")
            input('press ENTER to continue ...')
            return False

        self._sender_account_data = self._database.fetch_single_record(
            "accounts", "account_id", self._account_id
        )

        if self._sender_account_data is False:
            input("\n  Press ENTER to continue...")
            return False

        if self._sender_account_data is None:
            print("\n !--- [!] Sender account not found ---!")
            input("\n  Press ENTER to continue...")
            return False

        if self._sender_account_data["account_status"] != "ACTIVE":
            status = self._sender_account_data["account_status"]
            print(f"\n  [!] Sender account is {status}.")
            input('press ENTER to continue ...')
            return False

        return True

    def _load_receiver_account(self):
        """Validate recipient account."""

        self.receiver_data = self._database.fetch_single_record(
            "accounts", "account_id", self.receiver_id
        )

        if self.receiver_data is False:
            input("\n  Press ENTER to continue...")
            return False

        if self.receiver_data is None:
            print("\n --- [!] Recipient account not found ---")
            input("\n  Press ENTER to continue...")
            return False

        if self.receiver_data["account_status"] != "ACTIVE":
            status = self.receiver_data["account_status"]
            print(f"\n --- [!] Recipient account is {status} ---")
            input("\n  Press ENTER to continue...")
            return False

        return True