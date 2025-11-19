class Bank:
    Branch = 'Gudur'
    Ifcode = 'BANK008'
    def __init__(self,name,phn,balance,pin):
        self.name = name 
        self.phn = phn
        self.balance = int(balance)
        self.pin = int(pin)
    def details(self):
        print(f'Name:{self.name}')
        print(f'PHN:{self.phn}')
        print(f'BALANCE:{self.balance}')
        print(f'PIN:{self.pin}')
    @classmethod
    def update(cls):
        cls.Branch = 'Potupalem'
    def withdraw(self):
        amt = int(input('Enter Amount:'))
        if 100 <= amt <= 10000:
            self.balance -= amt
            print('debited Sucessfully')
            print('Available Balance:',self.balance )
        else:
            print('Enter Valid Amount')
    def deposit(self):
        cash = int(input('Enter Amount:'))
        if 100 <= cash <= 10000:
            self.balance += cash
            print('Credited Sucessfully')
            print('Available Balance',self.balance)
        else:
            print('Deposit more than 100')
    def checkbal(self):
        if self.password() == self.pin:
            print('Availablr Balnce:',self.balance)
        else:
            print('Invalid')
    @staticmethod
    def password():
        x = int(input('Enter pin'))
        return x
    def checkpin(self):
        if self.password() == self.pin:
            self.pin == int(input('Enter pin'))
obj = Bank('harsha','9553053893','50000','9966')
obj.checkpin()


