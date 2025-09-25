correct_pin="123"
balance=10000
attempts=0
max_attempts=5
trans=[]
while True:
    enter_pin=input("ENTER PIN :")
    if enter_pin==correct_pin:
        print("login successfull")
        break
    else:
        attempts=1+attempts
        print(("invalid_pin attempts left :",max_attempts-attempts))
        if attempts==max_attempts:
            print("CARD BLOCKED")
            exit()
while True:
    print("MENU")
    print("press 1 for check balance")
    print("press 2 for deposit")
    print("press 3 for withdraw")
    print("press 4 for ministatement")
    print("print 5 for transactions")

    choice=int(input("CHOICE :"))
    if choice==1:
        print("Balance is :",balance)
    elif choice==2:
        deposit=int(input("ENTER AMOUNT : "))
        if deposit >0:
            balance=balance+deposit
            trans.append(f"deposit amount is :{deposit}")
            if len(trans)>5:
                trans.pop(0)
            print("DEPOSIT SUCCESS, BALANCE IS : " ,balance)
        else:
            print("enter valid amount")
    elif choice==3:
        withdraw=int(input("ENTER THE AMOUNT :"))
        if 0<withdraw<=balance:
            balance=balance-withdraw
            trans.append(f"withdraw amount is :{withdraw}")
            if len (trans)>5:
                trans.pop(0)
            print("withdraw sucess ,balance is :",balance)
        else:
            print("invalid amount or insufficent balance")
            
    elif choice==4:
        print("your mini statements are :")
        if len(trans)==0:
            print("NO TRANSACTIONS")
        else:
            for i in trans:
                print(f"{i}")
    elif choice==5:
        print("Thank You visit again")
        break
    else:
        print("invalid choice")

