def sum(n):

    if n==1:
        print(n,end='')
        return n
    else:
        print('',n, '+ ',end='')
        return n + sum(n-1)

def main():
    ans=0
    while(ans==0):
        numb=(input('enter a number-> ' ))
        
        if len(numb.strip())==0:
            print('Number cannot be blank') 
        else:
            try:
                intnumb=int(numb)
               
                if intnumb <0:
                    print('Number cannot be negative')
                elif intnumb==0:
                    print('Sum is:',intnumb)
                else:
                    a=sum(intnumb)
                    print('\n','Sum is: ',a)
                
            except ValueError:
                print('Enter a valid Integer')
           
        try:            
            ans=int(input('Enter: 0 - Continue, 1 - Stop: '))
            if ans==1:
                print('Program ended')
        except ValueError:
            print('Invalid entry, Ending program')
            ans=1
        
main()        