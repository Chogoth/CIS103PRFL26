from tkinter import *

def main():
# Angry Face
    mainwin = Tk()
    wcan = Canvas(mainwin,bg='white',width=600,height=800)
    wcan.pack()
    
    wcan.create_oval(100,50,500,450,outline='black',width=10 ) 
    wcan.create_oval(200,150,275,225,fill='purple') 
    wcan.create_oval(325,150,400,225,fill='green') 
    wcan.create_line(235,260,365,260,width=30,fill='black')
    wcan.create_rectangle(237.5,187.5,237.5,187.5,width=15,fill='black')
    wcan.create_rectangle(362.5,187.5,362.5,187.5,width=15,fill='black')
    points=[237,441,362,441,300,500]
    wcan.create_polygon(points,outline='black',width=10)
    wcan.create_arc(375,375,225,325,outline='black',width=10,start=0,extent=180)
    wcan.create_line(200,125,280,150,width=10,fill='black')
    wcan.create_line(325,150,400,125,width=10,fill='black')

    mainwin.mainloop()
main()
