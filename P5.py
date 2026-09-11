print("Program Start")
print('Table codes: A = Add, S = Subtract, M = Multiple, D = Divide')
code = input('Enter Table code: ')
number = float(input('Enter a number: '))
if code== 'A': 
    for z in range(1,11):
       zfloat = float(z)
       result = number + zfloat
       print(result,'=',number,'+',z)
    print('--Done--')

elif code== 'S':
    for z in range(1,11):
        zfloat = float(z)
        result = number - zfloat
        print(result,'=',number,'-',z)
    print('--Done--')

elif code== 'M':
    for z in range(1,11):
        zfloat = float(z)
        result = number * zfloat
        print(result,'=',number,'*',z)
    print('--Done--')
elif code== 'D':
    for z in range(1,11):
        zfloat = float(z)
        result = number / zfloat
        print(result,'=',number,'/',z)
    print('--Done--')
     
else:
    print('Incorrect Table Code Provided')
    