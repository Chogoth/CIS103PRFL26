def main():
    dt01= {1:'I',
           2:'II',
           3:'III',
           4:'IV',
           5:'V',
           6:'VI',
           7:'VII',
           8:'VIII',
           9:'IX',
           10:'X',
           11:'XI',
           12:'XII',
           13:'XIII',
           14:'XIV',
           15:'XV',
           16:'XVI',
           17:'XVII',
           18:'XVIII',
           19:'XIX',
           20:'XX',
           21:'XXI',
           22:'XXII',
           23:'XXIII',
           24:'XXIV'}
    
    print(dt01)
    a=1
    while a>0:
        numb=input('Enter a number: ')
        if len(numb.strip())==0:
            print('Number cannot be blank') 
        else:
            try:
                intnumb=int(numb)
                if intnumb<=0: 
                    a=0
                elif intnumb in dt01:
                    print(dt01[intnumb])
                else:
                    ans=input('Would you like to add to dictionary? Y/N: ')
                    if ans.lower()=='y':
                        avalue=input(f'Enter Roman Numerals for {intnumb}:' )
                        if len(avalue.strip())==0:
                            print('Key cannot be blank')
                        elif avalue.isalpha():
                            dt01[intnumb]=avalue
                            print('Added',intnumb,':',avalue,'to the dictionary')
                        else:
                            print('Value must be alphabetical')     
            except ValueError:
                print('Enter a valid Integer')
    print(dt01)  
    ans2=input('Would you like to run program again? Y/N: ')
    if ans2.lower()!='y':
        a=0
        print('DONE')
    
    
    
    
    
    
    
    
main()