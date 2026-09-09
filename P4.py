Name=input('Enter your Name: ')
Acct=input('Enter your Account Number: ')
Pay=input('Enter your Payment Amount: ')

#Name
if len(Name)==0:
    print('Name: ',Name, 'Name cannot be blank')   
elif not Name.isalpha():
    print('Name: ',Name, 'Name must be alphabetic')
elif len(Name)<4:
    print('Name: ',Name, 'Name too short')
elif Name.isalpha():
    print('Name: ',Name,'VALID')    
  
    
    
#Account Number
if len(Acct)==0:
    print('Account Number: ',Acct, 'Account number cannot be blank')
elif not Acct.isnumeric():    
    print('Account Number: ',Acct, 'Account number must be numeric')
elif len(Acct)!=9:
    print('Account Number: ',Acct, 'Account number must be 9 digits')

elif Acct.isnumeric():
    print('Account Number: ',Acct, 'VALID')
    
    
#Payment Amount
if len(Pay)==0:
    print('Payment: ',Pay, 'Payment cannot be blank')
elif Pay.isspace():
    print('Payment: ',Pay, 'Payment cannot be blank')
elif Pay.isalpha():
    print('Payment: ',Pay, 'Payment cannot letters')
else:
    Payamt = float(Pay)
    if Payamt ==0:
        print('Payment: ',Payamt, 'Payment cannot be zero')
    elif Payamt < 0:
        print('Payment: ',Payamt, 'Payment cannot be negative')
    else:
        print('Payment: ',Payamt, 'VALID')
       