# property tax program calculator 2
def getinput(msg):
    xin = float(input(msg))
    return xin

def main(a):
    print('\n'*a)
    AssessmentLevel = .10
    HomeOwnerEx = 500.43
    SeniorCEX = 357.45
    PropertyValue = getinput('Enter value of property: ' )
    LocalTaxRate = getinput('Enter local tax rate: ')
    StateEqualizer = getinput('Enter state equalizer rate: ')
    print('\n'*a)
    AssessedValue= PropertyValue * AssessmentLevel
    EqualizeValue = AssessedValue * StateEqualizer
    PropertyTaxBefore = EqualizeValue * LocalTaxRate
    TotalPropertyTax = PropertyTaxBefore - HomeOwnerEx - SeniorCEX
    print('\n'*a)
    print(' Property tax due: ',TotalPropertyTax)
    print('\n'*a)
    return
main(1)
