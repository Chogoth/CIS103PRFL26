A=float(input('Enter Amount of Pounds: '))
price_per_pound = 0.99
gross_sales = A * price_per_pound
#10% Discount
if ((A>=10) and (A<100)):
    discount_percent = 0.10
#20% Discount    
elif ((A>=100) and (A<1000)):
    discount_percent = 0.20
#30% Discount
elif ((A>=1000) and (A<10000)):
    discount_percent = 0.30
#40% Discount
elif A >= 10000:
    discount_percent = 0.40
#No Discount
else:
    discount_percent = 0.0
    
#Definitions for Calculations
discount_amount = gross_sales * discount_percent
final_amount = gross_sales - discount_amount

#Print Info
print('Number of Pounds:',A)
print('Gross sales:',gross_sales)
print('Discount:',discount_amount)
print('Final Amount:',final_amount)
