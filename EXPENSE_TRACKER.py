#EXPENSE  TRACKER USING PYTHON MADE BY ASHUTOSH KASHYAP
print("----------------------------------------------------------------------------------------")
print("\n")
print("\n")
print("🎯EXPENSE TRACKER IS RUNNING\n")
WALLET=0.0
SP=[]
ITEM=[]
#CATEGORY=["FOOD","CLOTHES","TRAVEL","GROCERRIES","ENTERTAINMENT"]
def EXPENSE_TRACKER():
    global WALLET
    print("ENTER 1 : ADD  AMOUNT IN WALLET\n")
    print("ENTER 2 : ADD SPENDINGS\n")
    print("ENTER 3 : RECORDS \n")
    print("ENTER 4 : EXIT THE PROGRAM 😒 \n ")
    op=int(input("ENTER YOUR DESIRED OPERATION : "))
    #adding amount in waller / no currency written only int
    if op==1: 
      ADD_INCOME=float(input("ENTER YOUR AMOUNT TO ADD IN WALLET🤑🤑 : "))
      WALLET=ADD_INCOME+WALLET
      print(f"YOUR WALLET BALENCE IS {WALLET} : ")
      print("\n")
      print("REOPENING THE MAIN MENU \n")
      EXPENSE_TRACKER()
    #adding spending and item_spend in empty list for record  
    elif op==2:
      SPENDING=float(input("TOTAL SPENDING ON THE ITEM (AMOUNT) : "))
      ITEM_SPEND=input("ENTER NAME OF ITEM : ")
      if WALLET-SPENDING>=0:
         SP.append(SPENDING)
         ITEM.append(ITEM_SPEND)
         WALLET=WALLET-SPENDING
         print(f"REMAINING WALLET BALANCE {WALLET}.")
      else:
         print("INSUFFICIENT BALANCE IN YOUR WALLET")
      print("\n")
      print("REOPENING THE MAIN MENU \n")
      EXPENSE_TRACKER()
    #to check record in the list
    elif op==3:
       print(f"your spending with each item : ")
       print(SP)
       print(ITEM)
       l=0
       x=0
       for i in SP:
          x=x+i
       l=len(SP)
       avg=x/l
       print(f"AVERAGE SPENDING AMOUNT : {avg}")   
       print(f"REMAINING WALLET BALANCE : {WALLET}")
       print("\n")
       print("REOPENING THE MAIN MENU \n")
       EXPENSE_TRACKER()
    #to close the tracker
    elif op==4:
       tracker=input("ENTER Y : CONTINUE USING THE TRAKCER , ENTER N TO EXIT (warning : your data will be erased) : ")
       if tracker=="Y" or tracker=="y" :
          print("\n")
          print("REOPENING THE MAIN MENU \n")
          EXPENSE_TRACKER()
       elif tracker=="N" or tracker=="n" :
          print ("\n🎯EXPENSE TRACKER IS CLOSING\n")
          print ("EXPENSE TRACKER IS CLOSED🔒")
          return 0
       else:
          print ("none of the above options are pressed")
          print("\n")
          print("REOPENING THE MAIN MENU \n")
          EXPENSE_TRACKER()
    #if user do not type the desired option
    else:
       print("none of the above options are pressed ")
       print("\n")
       print("REOPENING THE MAIN MENU \n")
       EXPENSE_TRACKER()

EXPENSE_TRACKER()   
