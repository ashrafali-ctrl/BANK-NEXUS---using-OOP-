#DATA BASE OPERATIONS
import os
import pg8000.dbapi
from dotenv import load_dotenv


class DatabaseOperations:
    def __init__(self):
        load_dotenv()
        self.__connection = None
        self.__cursor = None
    
    def __connect_database(self):

        try:
            self.__connection = pg8000.dbapi.connect(
                host=os.getenv("DB_HOST"),
                database=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                port=os.getenv("DB_PORT")
            )
            self.__cursor = self.__connection.cursor()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database connection failed, due to {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False
    def check_connection(self):
        return self.__connect_database()

    def __connection_check(self):
        if self.__connection is None or self.__cursor is None:
            print("Database connection is not available.")
            return False
        return True

    def column_for_singlerecord(self,record):
         self.__for_singlerecord(record)

    def __for_singlerecord(self):
        data = self.__cursor.fetchone()

        if data is None:
            return None

        columns = [column[0] for column in self.__cursor.description]

        return dict(zip(columns, data))

    def fetch_single_record(self, table, column, value):
        if not self.__connection_check():
            return False
        data = None
        try:
            self.__cursor.execute(f"""
                    SELECT * from {table}
                    WHERE {column} = %s;""", (value,))
            data = self.__for_singlerecord()
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False
        else:
            return data

    def inserting_customer_details(self,account):
        if not self.__connection_check():
            return False

        try:
            self.__cursor.execute("""
                    INSERT INTO customers (
                    customer_id, 
                    customer_name,
                    father_name,
                    date_of_birth,
                    phone_number,
                    address,
                    created_at)
                    values (%s,%s,%s,%s,%s,%s,%s);
                    """, (account.customer_id, account.cname, account.fname, account.date_of_birth,
                        account.phone_number, account.address, account.created_at))

            self.__cursor.execute("""
                    INSERT INTO accounts (
                                account_id,
                                customer_id,
                                account_type,
                                pin_hash,
                                balance,
                                account_status)
                                values (%s,%s,%s,%s,%s,%s);
                                """, (account.account_id, account.customer_id, account.account_type,
                                    account._coded_pin, account.amount, account.account_status))
            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False

    def bank_statement(self,account_id):
        return self.__fetching_statements(account_id)

    def __fetching_statements(self,account_id):
        if not self.__connection_check():
            return False

        data = None
        try:
                    self.__cursor.execute(f"""
                           SELECT *
                            FROM transactions
                            WHERE from_account_id = %s
                                OR to_account_id = %s
                            ORDER BY transaction_date DESC;""", (account_id,account_id))
                    data = self.__cursor.fetchall()
                    columns = [column[0] for column in self.__cursor.description]
                    data = [dict(zip(columns, record)) for record in data]
        except pg8000.dbapi.Error as error:
                    print(f"Database operations failed, due to {error}")
                    return False
        except Exception as error:
                    print(f"UNEXPECTED ERROR : {error}")
                    return False
        else:
                    return data
    
    def transferring_amount(self, from_account_id, to_account_id, amount):
        """Update sender and recipient balances atomically."""
        if not self.__connection_check():
            return False

        try:
            self.__cursor.execute("""
                    UPDATE accounts
                    SET balance = balance - %s
                    WHERE account_id = %s;
                    """, (amount, from_account_id))
            if self.__cursor.rowcount != 1:
                self.__connection.rollback()
                return False

            self.__cursor.execute("""
                    UPDATE accounts
                    SET balance = balance + %s
                    WHERE account_id = %s;
                    """, (amount, to_account_id))
            if self.__cursor.rowcount != 1:
                self.__connection.rollback()
                return False

            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
    
    def updating_record(self, table, set_column, set_value, where_column, where_value):
        if not self.__connection_check():
            return False

        try:
            self.__cursor.execute(f"""
                    UPDATE {table}
                    SET {set_column} = %s
                    WHERE {where_column} = %s;""", (set_value, where_value))
            if self.__cursor.rowcount == 0:
                self.__connection.rollback()
                print("No records were affected by the update.")
                return False
            self.__connection.commit()
            print("!----- Record updated successfully -----!")
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False

    def update_transactions(self,from_account_id,to_account_id,transaction_type,amount,transaction_date):
            return self.__load_transactions(from_account_id,to_account_id,transaction_type,amount,transaction_date)
    
    def __load_transactions(self,from_account_id,to_account_id,transaction_type,amount,transaction_date):
        if not self.__connection_check():
                return False
        try:
            self.__cursor.execute(f"""
                        INSERT INTO transactions (
                        from_account_id,
                        to_account_id,
                        transaction_type,
                        amount,
                        transaction_date)
                        VALUES (%s, %s, %s, %s, %s);""",(from_account_id,to_account_id,transaction_type,amount,transaction_date))
            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
                return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
                return False    
    
    def close(self):
        cursor = self.__cursor
        connection = self.__connection
        self.__cursor = None
        self.__connection = None

        try:
            if cursor is not None:
                cursor.close()
        finally:
            if connection is not None:
                connection.close()
