def hect(): 
    try:
        A=float(input('Enter number of Acres: '))
        H= A * 0.4047 
        print(A,'converts to',H,'hectares')
    except:
        print('Input error - Acres')
 
def liter():
    try: 
        Q=float(input('Enter number of Quarts: ')) 
        L= Q * 0.946353 
        print(Q,'converts to',L,'liters')
    except:
        print('Input error - Quarts')
    
        
def kelvin(): 
    try: 
        F=float(input('Enter number of Fahrenheit: ')) 
        K = ((F-32)*(5/9)) + 273.15 
        print(F,'converts to',K,'kelvin')
    except:
        print('Input error - Fahrenheit')
    
     
def main():
    ans='y'
    while(ans=='Y' or ans=='y'):
        print('Conversion Program')
        hect()
        liter()
        kelvin()
        ans=input('Again Y/N: ')
    print('=======','\n'*1,'--done')
main()
        
