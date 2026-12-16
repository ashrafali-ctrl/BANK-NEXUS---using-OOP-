from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError
import getpass

password_hasher = PasswordHasher()
class PasswordCoding:
    def __init__(self, database):
        self._database = database

    def __hashing_pin(self,pin): #receives pin and generates a salted argon2 hash
            return password_hasher.hash(pin) #returns coded pin
            
            

    def verify_pin(self,pin,stored_hash):
        try:
            return password_hasher.verify(stored_hash, pin)
        except InvalidHashError:
            print("!----- STORED PIN HASH IS INVALID; PLEASE CONTACT THE BANK -----!")
            return None
        except VerificationError:
            return False
        

    def __db_pin(self,account_id):
        self._data=self._database.fetch_single_record('accounts','account_id',account_id)
        if self._data is False:
            print("!----- UNABLE TO LOAD ACCOUNT PIN -----!")
            return None
        if self._data is None:
            print("!----- DATA NOT FOUND -----! ")
            input('=> Press ENTER to continue ...')
            return self._data
        self._pin=self._data['pin_hash']
        return self._pin

    
    def hash_pin(self,pin):
        self._coded_pin = self.__hashing_pin(pin)
        return self._coded_pin

    
    def creating_pin(self,creating_account):
        print("+" + "-" * 41 + "+")
        print("|" + " " * 12 + "PIN CREATION" + " " * 17 + "|")
        print("+" + "-" * 41 + "+")

        while True:
            pin = getpass.getpass("|  Create Your PIN    : ")
            pin = pin.strip()

            if pin.isdigit() and len(pin) == 4:
                d_pin = getpass.getpass("|  Confirm Your PIN   : ")

                if pin == d_pin.strip():
                    creating_account.details_into_file(pin)
                    self._coded_pin = self.hash_pin(pin)
                    print("+" + "-" * 41 + "+")
                    return self._coded_pin
                else:
                    print("|       ---! PIN MIS-MATCHED !---       |")
            else:
                print("| ! PIN MUST CONTAIN EXACTLY 4 DIGITS.  !|")

    def checking_pin(self, account_id):
        self._stored_hash = self.__db_pin(account_id)

        if self._stored_hash is None:
            return False

        title = "PIN VERIFICATION"
        print("\n  +" + "-" * 43 + "+")
        print(f"  | {title:^{41}} |")
        print("  +" + "-" * 43 + "+")

        attempts = 3

        while attempts > 0:
            pin = getpass.getpass("  |  Enter Your 4-Digit PIN : ")
            pin = pin.strip()

            if pin.isdigit() and len(pin) == 4:
                verification = self.verify_pin(pin, self._stored_hash)

                if verification is None:
                    return False

                if not verification:
                    attempts -= 1
                    print("\n  |        !----- INCORRECT PIN -----!        |")
                    print(f"  | Remaining attempts: {attempts:<22}|")

                else:
                    print("\n  +" + "-" * 43 + "+")
                    print("  |" + " " * 11 + "PIN VERIFIED SUCCESSFULLY" + " " * 7 + "|")
                    print("  +" + "-" * 43 + "+")
                    input('press ENTER to contione .. ')
                    return True

            else:
                attempts -= 1
                print("\n  |        !----- INCORRECT PIN -----!        |")
                print(f"  | Remaining attempts: {attempts:<22}|")

        print("\n  +" + "-" * 43 + "+")
        print("  |" + " " * 5 + "MAXIMUM ATTEMPTS REACHED" + " " * 14 + "|")
        print("  |" + " " * 5 + "PLEASE TRY AGAIN LATER" + " " * 16 + "|")
        print("  +" + "-" * 43 + "+")

        input('=>  press ENTER to continue ...')
        return False

    def __recreating_pin(self,account_id):
        self._stored_hash=self.__db_pin(account_id)
        if self._stored_hash is None:
            return False

        attempts=3

        while attempts > 0:
            pin=getpass.getpass('=> Enter Your 4-Digit PIN : ')
            pin=pin.strip()

            if pin.isdigit() and len(pin) == 4:
                verification=self.verify_pin(pin,self._stored_hash)

                if verification is None:
                    return None

                if verification:
                    while True:
                        new_pin = getpass.getpass('=> Create your new 4-digit PIN : ').strip()
                        if not new_pin.isdigit() or len(new_pin) != 4:
                            print('!----- PIN MUST CONTAIN EXACTLY 4 DIGITS -----!')
                            continue

                        confirmation = getpass.getpass('=> Confirm your new PIN : ').strip()
                        if new_pin != confirmation:
                            print('!----- PIN MIS-MATCHED; PLEASE TRY AGAIN -----!')
                            continue

                        self._coded_pin = self.hash_pin(new_pin)
                        break

                    if self._database.updating_record('accounts','pin_hash',self._coded_pin,'account_id',account_id):
                        print('&----- PIN CHANGED SUCCESSFULLY -----&')
                        return
                    else:
                        print('!----- FAILED TO CHANGE PIN -----!')
                        input('press ENTER  to continue ... ')
                        return

                else:
                    attempts -= 1
                    print("!----- INCORRECT PIN -----!")
                    print(f"Remaining attempts: {attempts}")
            else:
                attempts -= 1
                print('!--- INVALID PIN ---!')
                print(f"Remaining attempts: {attempts}")
        print("--- YOU HAVE REACHED MAXIMUM ATTEMPTS, SO TRY AGAIN LATER ---")
        return None
    def changing_pin(self,account_id):
        self.__recreating_pin(account_id)

