from Tkinter import *
import random

a = 8

class Application(Frame):
    
    def say_hi(self):
        print "hi there, everyone!"

    def createWidgets(self):
        self.canva = Canvas(self, width=400, height=400)
        self.canva.pack(fill=BOTH, side=LEFT)
        
        self.cmdframe = Frame(self)
        self.cmdframe.pack(fill=NONE, side=RIGHT, expand=FALSE)
        """
        self.regen = Button(self.cmdframe, width=30, height=1)
        self.regen.config(text="REGEN", command = self.regen_rand)
        self.regen.pack(fill=X)
        
        self.regevr1 = Button(self.cmdframe, width=30, height=1)
        self.regevr1.config(text="REGEVR1", command = self.regen_evr1)
        self.regevr1.pack(fill=X)
        
        self.regsync = Button(self.cmdframe, width=30, height=1)
        self.regsync.config(text="REGSYNC", command = self.regen_sync)
        self.regsync.pack(fill=X)        
        
        self.movoddhorz = Button(self.cmdframe, width=30, height=1)
        self.movoddhorz.config(text="MOVE ODD HORZ", command = self.moveoddhorz)
        self.movoddhorz.pack(fill=X)
        
        self.movoddvert = Button(self.cmdframe, width=30, height=1)
        self.movoddvert.config(text="MOVE ODD VERT", command = self.moveoddvert)
        self.movoddvert.pack(fill=X)        
        """
        self.field = Entry(self.cmdframe, font='Arial 14', width=30)
        #self.field.config(text="6")
        self.field.pack(fill=X)        
                
        self.test = Button(self.cmdframe, width=30, height=1)
        self.test.config(text="APPLY", command = self.gen)
        self.test.pack(fill=X)
                
        self.QUIT = Button(self.cmdframe, width=30, height=1)
        self.QUIT.config(text="QUIT", fg="red", command = self.quit)
        self.QUIT.pack(fill=X)
        
    def gen(self):
        if self.field.get() == "":
            print "Error! empty field"
            exit(0)
        else:
            sqrs = int(self.field.get())
        
            self.draw()
        
    def draw(self):
        self.canva.create_rectangle(0,0, 400, 400, outline="#fff", fill="white")
        
        colors = ["red", "green", "blue", "yellow", "black", "gray", "brown"]
        for i in xrange(0, 1):
            for j in xrange(0, 40):
                col_r = int(random.random() * 256)
                col_g = int(random.random() * 256)
                col_b = int(random.random() * 256)                
                rgb = "#%02x%02x%02x" % (col_r, col_g, col_b)
                self.canva.create_rectangle(j*a, i*a, j*a + a, i*a+a, outline="#fff", fill=rgb)
    
    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.pack()
        self.createWidgets()

random.seed()
root = Tk()
app = Application(master=root)
root.geometry("600x410+0+0")
app.mainloop()
root.destroy()