from Tkinter import *
import random

a = 8

class Application(Frame):
    
    def say_hi(self):
        print "hi there, everyone!"

    def createWidgets(self):
        self.canva = Canvas(self, width=800, height=800)
        self.canva.pack(fill=BOTH, side=LEFT)
        
        for i in xrange(0, 100):
            for j in xrange(0, 100):
                self.rects[i][j] = self.canva.create_rectangle(j*a, i*a, j*a + a, i*a+a, outline="#fff", fill="black")

        self.cmdframe = Frame(self)
        self.cmdframe.pack(fill=NONE, side=RIGHT, expand=FALSE)
        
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
        
        self.test = Button(self.cmdframe, width=30, height=1)
        self.test.config(text="TEST", command = self.test_gen)
        self.test.pack(fill=X)
                
        self.QUIT = Button(self.cmdframe, width=30, height=1)
        self.QUIT.config(text="QUIT", fg="red", command = self.quit)
        self.QUIT.pack(fill=X)
        
    def regen_rand(self):
        for i in xrange(0, 100):
            for j in xrange(0, 100):        
                self.data[i][j] = int(random.uniform(0,4))
        self.draw()
        
    def regen_evr1(self):
        for i in xrange(0, 100):
            for j in xrange(0, 100):
                self.data[i][j] = ((i*2)%4 + j%4)%4
        self.draw()
        
    def regen_sync(self):
        for i in xrange(0, 100):
            for j in xrange(0, 100):
                self.data[i][j] = ((i*2)%4 + j%2)%4
        self.draw()     
        
    def moveoddhorz(self):
        for i in xrange(0, 100, 2):
            tmp = self.data[i][0]
            for j in xrange(0, 99):
                self.data[i][j] = self.data[i][j+1]
            self.data[i][99] = tmp
        self.draw()     
        
    def moveoddvert(self):
        for i in xrange(0, 100, 2):
            tmp = self.data[0][i]
            for j in xrange(0, 99):
                self.data[j][i] = self.data[j+1][i]
            self.data[99][i] = tmp
        self.draw()         
        
    def draw(self):
        colors = ["red", "green", "blue", "yellow", "black"]
        for i in xrange(0, 100):
            for j in xrange(0, 100):
                #if i == 0 or i == 99 or j == 0 or j == 99:
                #    self.rects[i][j] = 4
                self.canva.create_rectangle(j*a, i*a, j*a + a, i*a+a, outline="#fff", fill=colors[self.data[i][j]])
    
    def test_gen(self):
        for i in xrange(0, 99):
            for j in xrange(0, 99):
                if self.data[i][j] == self.data[i][j+1] or self.data[i][j] == self.data[i+1][j] or self.data[i][j] == self.data[i+1][j+1] or \
                    self.data[i][j+1] == self.data[i+1][j]  or self.data[i][j+1] == self.data[i+1][j+1]  or self.data[i+1][j] == self.data[i+1][j+1]:
                    self.canva.create_rectangle(j*a, i*a, j*a + a, i*a+a, outline="#fff", fill="black")
                    self.canva.create_rectangle(j*a, (i+1)*a, j*a + a, (i+1)*a+a, outline="#fff", fill="black")
                    self.canva.create_rectangle((j+1)*a, i*a, (j+1)*a + a, i*a+a, outline="#fff", fill="black")
                    self.canva.create_rectangle((j+1)*a, (i+1)*a, (j+1)*a + a, (i+1)*a+a, outline="#fff", fill="black")
    
    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.data = [[0 for j in xrange(0,100)] for i in xrange(0,100)]
        self.rects = [[0 for j in xrange(0,100)] for i in xrange(0,100)]
        self.pack()
        self.createWidgets()
        self.regen_rand()
        #self.draw()

random.seed()
root = Tk()
app = Application(master=root)
root.geometry("1000x810+0+0")
app.mainloop()
root.destroy()