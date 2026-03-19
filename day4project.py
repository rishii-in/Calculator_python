print("------- Simple Calculator 🧮----------")

while True:
    print("")
    n1=float(input("Enter 1st num : "))
    n2=float(input("Enter 2nd num : "))
    print("")

    print("-------- choose operations ✔️  ---------")
    print("")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Floor Division (//)")
    print("7. Exponent (**)")
    print("")

    opt=int(input("Enter choice (1-7) : "))

    if opt==1:
        r=n1
        r+=n2
        print(f"Addition is {r}") 

    elif opt==2:
        r=n1
        r-=n2
        print(f"Subtraction is {r}") 

    elif opt==3:
        r=n1
        r*=n2
        print(f"Multiplication is {r}") 

    elif opt==4:
        if n2==0:
            print("n2 is zero so invalid to divide !!")
        else:
            r=n1
            r/=n2
            print(f"Division is {r}") 
        
    elif opt==5:
        r=n1
        r%=n2
        print(f"Modulus is {r}") 

    elif opt==6:
        r=n1
        r//=n2
        print(f"Floor Division is {r}") 
    
    elif opt==7:
        r=n1
        r**=n2
        print(f"Exponent is {r}") 
    
    else:
        print("⛔ Invalid choice !!")
    print("--------------------------------------")

    print("")
    again = input("Do u want to continue (yes/no) 😊 : ")
    if again.lower()!= 'yes':
        print("👋 Calculator closed")
        break