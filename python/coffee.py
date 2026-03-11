# Calculate profit and VAT for coffee shop sales
vatRate = 0.2
coffee = 2.95
cost = 1

qty = input("Enter the number of coffees purchased> ")

totalPrice = coffee * int(qty)
vat = round(totalPrice - totalPrice/(1+vatRate),2)
profit = round(totalPrice - vat - cost,2)

print (f"\nCost of coffee is made up of: ")
print (f"Cost £{cost}, net profit £{profit}, VAT £{vat} = £{totalPrice}")

