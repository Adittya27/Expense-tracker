class Bank:
    transactions = []
    print('''select the options from the belowAdd income details
1-Add expense details
2-View all transactions
3-Calculate total income
4-Calculate total expenses
5-Display remaining balance
6-Understand category-wise spending
''')
    mode=int(input("Enter the operation number"))

    if mode==1:
        pass
    elif mode==2:
        pass
    elif mode==3:
        pass
    elif mode==4:
        pass
    elif mode==5:
        pass
    elif mode==6:
        pass
    else:
        print("Entered Invalid Operation")


    def __init__(self,income_source,date,description,expense_category):
        self.income_source=income_source
    def add_income(self,category,amount,date,description):
        self.category=category
        self.amount=amount
        self.date=date
        self.description=description
        self.transactions[0]['type']+=self.income_source
        self.transactions[0]['category']+=self.category
        self.transactions[0]['amount']+=self.amount
        self.transactions[0]['date']+=self.date
        self.transactions[0]['description']+=self.description

    def add_expense(self,category,amount,date,description):
        self.category=category
        self.amount=amount
        self.date=date
        self.description=description
        self.transactions[1]['type']+=self.income_source
        self.transactions[1]['category']+=self.category
        self.transactions[1]['amount']+=self.amount
        self.transactions[1]['date']+=self.date
        self.transactions[1]['description']+=self.description
    def view_history(self):
        pass
    def total_income(self):
        pass
    def total_expense(self):
        pass
    def balance(self):
        pass
    def category_expense(self):
        pass
        
