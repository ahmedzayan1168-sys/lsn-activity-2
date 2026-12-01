units = int(input("enter the units consumed "))

# surcharge is the tax value

if units <= 50 :
    amount = units*2.6
    surcharge = 25

elif units <= 100 :
    amount = 130 + ((units - 50)*3.25)
    surcharge = 35

else :
    amount = 130 + 162.5 + 526 +((units - 200)*8.45)
    surcharge = 75

total = amount + surcharge
print(f"electricity bill = {total:.2f} ")