class BankAccount:
  def __init__(self):
    self.account_number=0
    self.holder_name=''
    self.balance=0
    self.menu()

  def menu(self):
    user_input=input("""What to u want in your bank account:
    1.Deposit
    2.Withdraw
    3.Check Balance
    4.Bank Fees or GST""")


    if user_input=='Deposit':
      self.deposit()
    elif user_input=='Withdraw':
      self.withdraw()
    elif user_input=='Check Balance':
      self.check_balance()
    elif user_input=='Bank Fees' or user_input=='GST':
      self.bank_fee()
    else:
      exit()

  def deposit(self):
    account_num=int(input("Enter your account number"))
    self.account_number=account_num
    holder_name=input("Enter the account holder name")
    self.holder_name=holder_name
    curr_balance=int(input("Enter your current balance"))
    self.balance=curr_balance
    dep_amt=int(input("Enter amounnt of deposit"))
    self.balance=curr_balance+dep_amt
    print("Your amount is succeefully deposit ")
    print("Now Your current balance is:",self.balance)
    self.menu()


  def withdraw(self):
      account_num=int(input("Enter your account number"))
      self.account_number=account_num
      holder_name=input("Enter the account holder name")
      self.holder_name=holder_name
      curr_balance=int(input("Enter your current balance"))
      self.balance=curr_balance
      withdraw_amount=int(input("Enter your amount which you want to withdraw"))
      if self.balance>=withdraw_amount:
        print("Withdraw Successfully")
        self.balance=self.balance-withdraw_amount
        print("Your current balance  in your account is:",self.balance)
      else:
        print("You enter the greater amount ,the balance is less in your bank account")
      self.menu()
  

  def check_balance(self):
      account_num=int(input("Enter your account number"))
      holder_name=input("Enter the account holder name")
      if account_num==self.account_number and holder_name==self.holder_name:
        print("Your current balance  in your account is:",self.balance)
      else:
        print("You enter the wrong information")

    

  def bank_fee(self):
      account_num=int(input("Enter your account number"))
      holder_name=input("Enter the account holder name")
      if account_num==self.account_number and holder_name==self.holder_name:
        print("Your current balance  in your account is:",self.balance)
        print("bank fee or gst on your balanace is ",0.05*self.balance)
      else:
        print("You enter the wrong information")

      self.menu()

