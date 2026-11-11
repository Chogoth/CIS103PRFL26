from tkinter import *
from tkinter import messagebox
def maketextbox(winmain):
   
    txtboxlbl=Label(winmain,font=("Arial Bold",15),bg="spring green", text="Kelvin")
    txtboxlbl.place(x=25,y=100)
    txtbox=Entry(winmain,width=10,bg="coral1",fg='black',font=("Arial Bold",15))
    txtbox.place(x=150,y=100)
   
#celcius    
    txtboxlbl2=Label(winmain,font=("Arial Bold",15),bg="spring green", text="Celcius")
    txtboxlbl2.place(x=25,y=150)  
    txtbox2=Entry(winmain,font=("Arial Bold",15),width=10,bg='coral1',fg="black")
    txtbox2.place(x=150,y=150)
   
#fahrenheit    
    txtboxlbl3=Label(winmain,font=("Arial Bold",15),bg="spring green", text="Fahrenheit")
    txtboxlbl3.place(x=25,y=200)  
    txtbox3=Entry(winmain,font=("Arial Bold",15),width=10,bg='coral1',fg="black")
    txtbox3.place(x=150,y=200)
   
    return (txtbox,txtbox2,txtbox3)
   
def clearit(txtbox,txtbox2,txtbox3):
    txtbox.delete(0,"end")
    txtbox2.delete(0,"end")
    txtbox3.delete(0,"end")
    
def confirm_quit(winmain):
    ans=messagebox.askokcancel("Quit?","Are you sure you want to Quit?")
    if ans:
        winmain.destroy()   
   
def calc(txtbox,txtbox2,txtbox3):
    txtbox2.delete(0, "end")
    txtbox3.delete(0, "end")
    try:
       
        kelvin = float(txtbox.get())
        celcius= kelvin - 273.15
        fahrenheit= ((9/5)*(kelvin-273)+32)

        txtbox2.insert(0, celcius)
        txtbox3.insert(0, fahrenheit)

    except ValueError:
        messagebox.showerror("Error","Please enter a valid number")        

def main():
    winmain = Tk()
    winmain.geometry('400x500')
    winmain.title("Temperature Conversion ")
    winmain.configure(bg='black')
    lbl=Label(winmain, text="Temperature Conversion",bg="spring green", fg="black", font=("Arial Bold",15))
    lbl.place(x=100, y=50)

    
    txtbox,txtbox2,txtbox3 = maketextbox(winmain)
   
    btn2=Button(winmain,bg='DarkOrchid2',fg="white",height=1,width=5,font=("Arial Bold",15),text="Clear",command=lambda:clearit(txtbox,txtbox2,txtbox3))
    btn2.place(x=162.5,y=450)
   
    cmd=Button(winmain,bg='DeepSkyBlue2',fg="white",height=1,width=5,font=("Arial Bold",15),text="Calc",command=lambda:calc(txtbox,txtbox2,txtbox3))
    cmd.place(x=75,y=450)
    
    quitbtn=Button(winmain,bg="firebrick3",height=1,width=5,font=("Arial Bold",15),text="Quit",command=lambda:confirm_quit(winmain))
    quitbtn.place(x=250,y=450)


    
    winmain.mainloop()

main()
