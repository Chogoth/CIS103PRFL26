cpm=4.33
start_program = 'y'
while start_program =="y" or start_program =="Y":
    mins= input('Enter running minutes: ')
    if len(mins)==0 or mins.isspace():
        print('Minutes cannot be blank')

    else:
        fmins= float(mins) 
        
        if (fmins<5):
            print('Minutes must be greater than 5')
        else: 
            totmins= 5.0
            while (totmins <= fmins):
                totcal = cpm * totmins
                print('minutes: ',totmins, 'calories: ',totcal)
                totmins=totmins + 5  
    start_program=input('Again Y/N: ')
print("Done")