# Calculate profit and VAT for coffee shop sales
vatRate = 0.2
coffee = 2.95
cost = 1

qty = int(input("Enter the number of coffees purchased: "))
iced = input("Is the coffee iced (Y/N)?")

totalPrice = coffee * qty

if iced.upper() in ("N", "NO"):
  vat = round(totalPrice - totalPrice / (1 + vatRate), 2)
elif iced.upper() == "Y" or iced == "Yes":
  vat = 0
else:
  print ("Incorrect response.  VAT could not be calculated!")
  exit()

totalCost = cost * qty
profit = round(totalPrice - vat - cost, 2)

print("\nCost of coffee is made up of: ")
print(f"Cost £{totalCost}, profit £{profit}, VAT £{vat} = £{totalPrice:.2f}")





