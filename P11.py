from datetime import date 
from datetime import time 
from datetime import datetime

def programstart(): 
    dt=datetime.today()
    dts=str(dt) + '\n'
    print('Program started: ',dts)

def openfiles():
    filenamein='c:/temp/points.txt'
    infile=open(filenamein,'r')
    filenameout1='c:/temp/grades.txt'
    outfile1=open(filenameout1,'w')
    filenameout2='c:/temp/error.txt'
    outfile2=open(filenameout2,'w') 
    return(infile,outfile1,outfile2)
  
    
def main(): 
    (infile,outfile1,outfile2)=openfiles()
    rcdcnt=0
    errorcnt=0
    gradecnt=0
    acnt = bcnt = ccnt = dcnt = fcnt = 0
    line=infile.readline()

    while(line != ''):
        rcdcnt=rcdcnt + 1
        
        freshline=line.strip()
        if not freshline:
            line=infile.readline()
            continue
        (a,b,c)=freshline.split(',')
        ids=a.strip()
        names=b.strip()
        points=c.strip()
        if not points.isdigit() :
            outfile2.write(ids + ',' + names + ',' + points + 'Points must be numeric \n')
            errorcnt = errorcnt + 1
        else:    
            ptgrade=float(points)
            if ptgrade <0:
             
                outfile2.write(ids + ',' + names + ',' + points + 'Points can not be negative \n')
                errorcnt = errorcnt + 1
            elif ptgrade >1000:
                
                outfile2.write(ids + ',' + names + ',' + points + 'Points can not be greater than 1000 \n')
                errorcnt = errorcnt + 1
            else:
                
                if 900<= ptgrade <= 1000:
                    grade='A'
                    acnt=acnt + 1
                elif 800<= ptgrade <= 899:
                    grade='B'
                    bcnt=bcnt+1
                elif 700<= ptgrade <= 799:
                   grade='C'
                   ccnt=ccnt+1
                elif 600<= ptgrade <= 699:
                    grade='D'
                    dcnt=dcnt+1
                else:
                    grade='F'
                    fcnt=fcnt+1
                outfile1.write(ids + ',' + names + ',' + points + ',' + grade + '\n')
                gradecnt=gradecnt+1
        line=infile.readline()
    print('\n')
    print('Number of records read: ', rcdcnt)
    print("Number of A's: ", acnt)
    print("Number of B's: ", bcnt)
    print("Number of C's: ", ccnt)
    print("Number of D's: ", dcnt)
    print("Number of F's: ", fcnt)
    print('Number of graded records: ', gradecnt)
    print('Number of error records: ', errorcnt)

    
    infile.close()
    outfile1.close()
    outfile2.close()      
    
    
    
    




def programend():
    dt=datetime.today()
    dts=str(dt) + '\n'
    print('Program ended: ',dts)   

programstart()
main()
programend()


