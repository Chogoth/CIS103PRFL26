def main(): 
    rainfall=[]
    months=[]
    
    rcdcnt=0
    filenamein='c:/temp/p12d.txt'
    infile=open(filenamein,'r')
    line=infile.readline()
    
    
    while(line != ''):
        
            
            v1=line.split(':') 
            month=v1[0].strip()
            rain=v1[1].strip()

            rainvalue=float(rain)
            rainfall.append(rainvalue)
            months.append(month)
            rcdcnt=rcdcnt+1
                       
            line = infile.readline() 
   
    infile.close()      
    print(months)
    print("Data list:", rainfall)
    highest = max(rainfall)
    emnth=rainfall.index(highest)
    mth=months[emnth]
    print(mth)
    lowest = min(rainfall)
    total = sum(rainfall)
    average = total / len(rainfall)
    print('Highest:',highest, ' for month of ',mth)
    print('Lowest:',lowest)
    print('Total:', total)
    print('Average:', average)   

              
        
main()