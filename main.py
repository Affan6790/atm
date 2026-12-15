print("==== ATM Cash Dispenser ====\n")
total_100= total_50= total_20= total_10= total_5= total_1= 0
customer_serverd=0
total_dispensed=0

serving=True
while serving:
    name=input("Enter Customer Name: ")
    amount=int(input(f"Hello {name}! Enter withdrawl amount: "))
    if amount<=0:
        print("Invalid Amount. Please enter a positive number.\n")
        continue

    print(f"\nDispensing {amount} units for {name}:")
    remaining = amount
    idx=1
    while idx <= 6:
        if idx ==1: value =100
        elif idx ==2: value =50
        elif idx ==3: value =20
        elif idx ==4: value =10
        else: value=1
        count= remaining //value
        if count > 0:
            print(f" {count} x {value}--unit note(s) = {count * value}")
            remainig-= count * value
            if value == 100: total_100 += count
            elif value == 50: total_50 += count
            elif value == 20: total_20 += count
            elif value == 10: total_10 += count
            elif value == 5: total_5 += count
            else:total_1+= count
        idx +=1