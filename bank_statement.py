from datetime import datetime
class BankStatement:
    def __init__(self,account_id,database):
        self.account_id=account_id
        self.database=database

    def print_statement(self):
        self.accounts=self.database.fetch_single_record('accounts','account_id',self.account_id)
        if not self.accounts:
            print("!----- ACCOUNT DATA IS UNAVAILABLE; CANNOT PRINT STATEMENT -----!")
            return False

        self.customers=self.database.fetch_single_record('customers','customer_id',self.accounts['customer_id'])
        if not self.customers:
            print("!----- CUSTOMER DATA IS UNAVAILABLE; CANNOT PRINT STATEMENT -----!")
            return False

        self.transactions=self.database.bank_statement(self.account_id)
        self.__bank_statement_printing(self.transactions)
        return True
    
    

    def __bank_statement_printing(self, transactions):

        print("\n" + "=" * 85)
        print(" " * 32 + "BANKNEXUS")
        print(" " * 27 + "ACCOUNT STATEMENT")
        print("=" * 85)

        print(f"Account ID     : {self.accounts['account_id']}")
        print(f"Account Holder : {self.customers['customer_name']}")
        print(f"Account Type   : {self.accounts['account_type']}")

        print("=" * 85)

        print(
            f"| {'TXN ID':<10} "
            f"| {'DATE & TIME':<20} "
            f"| {'TYPE':<12} "
            f"| {'DEBIT/CREDIT':<14} "
            f"| {'AMOUNT':>10} |"
        )

        print("-" * 85)

        if transactions is False:
            print("DATABASE ERROR: Unable to fetch transactions.")

        elif transactions is None:
            print("NO TRANSACTIONS FOUND")

        else:

            for transaction in transactions:

                transaction_id = transaction['transaction_id']
                transaction_date = transaction['transaction_date']
                transaction_type = transaction['transaction_type']
                amount = transaction['amount']

                if isinstance(transaction_date, datetime):
                    transaction_date = transaction_date.strftime(
                        "%d-%m-%Y %I:%M %p"
                    )

                if transaction_type == "DEPOSIT":
                    direction = "CREDIT"

                elif transaction_type == "WITHDRAWAL":
                    direction = "DEBIT"

                elif transaction_type == "TRANSFER":

                    if transaction['from_account_id'] == self.accounts['account_id']:
                        direction = "DEBIT"
                    else:
                        direction = "CREDIT"

                else:
                    direction = "N/A"

                print(
                    f"| {str(transaction_id):<10} "
                    f"| {str(transaction_date):<20} "
                    f"| {transaction_type:<12} "
                    f"| {direction:<14} "
                    f"| {str(amount):>10} |"
                )

        print("=" * 85)
        print(" " * 34 + "END OF STATEMENT")
        print("=" * 85)

        input('=> press ENTER to continue ...')
