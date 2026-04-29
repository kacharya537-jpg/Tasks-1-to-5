# Discount system
 
amount = int(input("Enter total amount: "))
 
discount = 0
 
if amount >= 1000 and amount <= 1999:
    discount = 10
elif amount >= 2000:
    discount = 20
 
final = amount - (amount * discount / 100)
 
print("Discount:", discount, "%")
print("Final amount:", final)