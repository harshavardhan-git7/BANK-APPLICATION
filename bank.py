class Bank:
    Branch = 'Marathahalli'
    Ifcode = 'BANK0008'
    def __init__(self,name,phno,loc,balance,pin):
        self.name = name
        self.phno = phno
        self.loc = loc
        self.balance = int(balance)
        self.pin = int(pin)
    def details(self):
        print(f'NAME:{self.name}')
        print(f'PHNO:{self.phno}')
        print(f'LOC:{self.loc}')
        print(f'BALANCE:{self.balance}')
        print(f'PIN:{self.pin}')
    @classmethod
    def updatebranch(cls):
        cls.Branch = 'Multiplex'
    def withdraw(self):
        count = 3
        while count != 0:
            amt = int(input('Enter Amount'))
            if 100 <= amt <= 10000:
                if amt % 100 == 0:
                    self.balance -= amt
                    if amt < self.balance:
                        print('Debited Sucessfully')
                        print('Available Balance',self.balance)
                    else:
                        print("Enter Valid amount")
                else:
                    print('Amount should be Denominator')
            else:
                print('Insufficient Funds')
                count -= 1
        else:
            print('Try After 24 Hours')
            
    def deposit(self):
        cash = int(input('Enter Amount:'))
        if 100 <= cash <= 10000:
            if cash % 100 == 0:
                self.balance += cash
                print('Amount Credited')
                print('Available Balance',self.balance)
            else:
                print('Enter Valid Denomonator')
        else:
            print("please deposit valid Amount")
    def checkbalance(self):
        count = 3
        while count != 0:
            if self.password() == self.pin:
                print('Available balance',self.balance)
                break
            else:
                print('Try after 24 hours')
    @staticmethod
    def password():
        x = int(input('Enter 4-Digit pin'))
        return x
    def checkpin(self):
        if self.password() == self.pin:
            self.pin == int(input('Enter Pin'))
obj = Bank('harsha','955','Gudur','50000','9966')
obj.deposit()
        