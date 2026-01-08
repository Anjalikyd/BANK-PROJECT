class Bank:
    # Class variables
    bname = 'Datta-Mandir Co-operative Bank'
    ifsc = 'DMC00007689'
    branch = 'DC'

    def __init__(self, cname, cphno, acc_no, balance):
        self.cname = cname
        self.cphno = cphno
        self.c_acc_no = acc_no
        self.c_balance = balance

    # Class method
    @classmethod
    def display_bank_details(cls):
        print(cls.bname, cls.ifsc, cls.branch)

    # Instance method
    def display_customer(self):
        print(self.cname, self.cphno, self.c_acc_no, self.c_balance)

    @classmethod
    def modify_branch(cls, new_branch):
        cls.branch = new_branch

    def modify_phone(self, new_phone):
        self.cphno = new_phone

    def deposit(self, amount):
        self.c_balance += amount
        print(f"₹{amount} deposited successfully")

    def withdraw(self, amount):
        if amount <= self.c_balance:
            self.c_balance -= amount
            print(f"₹{amount} withdrawn successfully")
        else:
            print("Insufficient Balance")

    def check_balance(self):
        print("Current Balance:", self.c_balance)
        
cust1 = Bank('Anjali', 7499695694, 12345678909876, 1000)
cust2 = Bank('Dolly', 9172424841, 12345678905432, 25000)
cust3 = Bank('AKY', 9423350151, 12345678901234, 30000)

# Before transactions
cust1.check_balance()
cust2.check_balance()
cust3.check_balance()
print()

cust1.display_customer()
cust2.display_customer()
cust3.display_customer()
print()

# Deposits
cust1.deposit(700000)
cust2.deposit(18000)
cust3.deposit(50000)
print()

# Withdrawals
cust1.withdraw(500000)
cust2.withdraw(50000)   # Insufficient balance
cust3.withdraw(27000)
print()

cust1.display_customer()
cust2.display_customer()
cust3.display_customer()

