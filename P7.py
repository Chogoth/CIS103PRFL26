def distance():
    Miles=input('Enter miles: ')
    M=float(Miles)
    Kilo=M*1.609344
    print('Miles: ',M,'Kilometers: ',Kilo)
    print('-------------')

def temp():
    Fahr=input('Enter Fahrenheit: ')
    F=float(Fahr)
    Celsius=(F-32)*5/9
    print('Fahrenheit: ',F, 'Celsius',Celsius)
    print('-------------')

def weight():
    Pounds=input('Enter Pounds: ')
    lbs=float(Pounds)
    kg=lbs*0.45359237
    print('Pounds: ',lbs, 'Kilograms: ',kg)
    print('-------------')

print('Conversion Program')
distance()
temp()
weight()
print('DONE')