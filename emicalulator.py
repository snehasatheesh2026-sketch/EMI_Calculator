user_name=input("Enter your name:")


while True:
    

    print("Select which loan you required:")

    loans=(["1.Bikeloan","2.Car loan","3.Home loan","4.Financial loan"])

    print(loans)

    user_loan=input("Enter the choice(1-4):")

    if user_loan not in ("1","2","3","4"):

        print("Invalid choice")

        again=input("Try again (yes/no):").lower()

        if again=="no":

            print("Goodbye")

            break
        else:

            continue
    
    if user_loan=="1":
        
        type="Bike loan"
        
        annual_intrest=8

        price=float(input("enter the price:"))

        if price<30000:
            
            print("Sorry we can't give you Bike loan  ")

            loan=input("Do you want another loan (yes/no):").lower()
            if loan=="yes":
                
                continue
            else:

                print("Thankyou")

                
                break
    
        granted_amount=price*(.8) #80% is covered by bank
 

    elif user_loan=="2":
        
        type="Car loan"
        
        annual_intrest=10

        price=float(input("enter the price:"))

        if price<50000:
            
            print("sorry we can't give this amount of money")

            loan=input("do you want another loan:(yes/no)").lower()

            if loan=="yes":
                
                continue
            else:

                print("thankyou")

                
                break    

        granted_amount=price*(.7) #70% is covered by bank

        
    elif user_loan=="3":
        
        type="Home loan"

        annual_intrest=2

        price=float(input("enter the price of your home:"))

        if price<500000:
            
            print("sorry we can't give this amount of money")
            
            loan=input("do you want another loan (yes/no):").lower()
 
            if loan=="yes":
                
                continue

            else:

                print("thankyou")

                
                break
    
    

        granted_amount=price*(.9) #90% is covered by bank
    

    elif user_loan=="4":
        
        type="Financial loan"

        annual_intrest=6

        price=float(input("enter the money needed:"))

        if price<10000:
            
            print("sorry we can't give this amount of money")

            loan=input("Do you want another loan (yes/no):").lower()

            if loan=="yes":
                
                continue

            else:

                print("Thankyou")

                
                break
    

        granted_amount=price*(.95) #95% is covered by bank

    while True:
        
        Principal=float(input(f"enter the amount for your {type}:"))

        if Principal>granted_amount:
            
            print(f"Sorry we can't sanctioned this amount of money. Your granted money is :{granted_amount} ")

        else:
            
            break
    

    loan_Tenure=int(input(f"Enter years for your {type}:"))

#we have to find monthly rate

    monthly_intrest=annual_intrest/(12*100)

    months=loan_Tenure*12

#EQUATION FOE EMI=PxRx(1+R)^N/(1+R)^N-1

    EMI=Principal*monthly_intrest*((1+monthly_intrest)**months)/((1+monthly_intrest)**(months)-1)

    total_payable_amount=EMI*months

    total_intrest=(total_payable_amount-Principal)

    print("        ✅LOAN APPROVED✅ ")

    print("="*40)

    print(f"APPLICANTS NAME:{user_name.upper()}")

    print(f"LOAN TYPE:{type}")

    print(f"ANNUAL INTREST:{annual_intrest}")

    print(f"PRINCIPAL AMOUNT:{Principal}")

    print(f"EMI IS EQUAL TO {EMI:,.2f}")

    print(f"TOTAL PAYABLE AMOUNT:{total_payable_amount:,.2f}")

    print(f"TOTAL INTREST AMOUNT:{total_intrest:,.2f}")

    print("  THANKYOU ")

    print("="*40)
    
    Again=input("Do you want another loan(yes/no):").lower()

    if Again=="yes":
        
        continue

    else:

        print("THANKYOU")
        
        break