# -*- coding: utf-8 -*-
"""
Created on Mon Sep 23 17:10:48 2013

@author: Elijah
"""
import Tkinter as tk
import ttk
import struct

class Field(tk.Frame):
    def init(self):
        pass
        
    def __init__(self, name, master=None):
        tk.Frame.__init__(self, master)
        self.colMain = '#000000'
        self.colDef = '#444444'
        
        self.canvas = [ tk.Canvas(self, width=4, height=2), tk.Canvas(self, width=4, height=2)]
        self.canvas[0].pack(fill=tk.Y, side=tk.LEFT)
        self.canvas[1].pack(fill=tk.Y, side=tk.LEFT)
        self.rects = [ self.canvas[0].create_rectangle(0, 0, 10, 20, outline="#fff"), #, fill="black")
                        self.canvas[1].create_rectangle(0, 0, 10, 20, outline="#fff")#, fill="black")
                        ]

        self.init()
        
        d = tk.Label(self, text=name)
        d.config(width=12, fg=self.colMain)
        d.pack(side=tk.LEFT)
        self.did = [d]
        d = tk.Label(self, text="0")
        d.config(width=4, fg=self.colMain)
        d.pack(side=tk.LEFT)
        self.did.append(d)
        #d.config(fg=self.colMain)
        self.config(bd=2, bg=self.colMain, relief=tk.GROOVE)

    def abil(self, cp):
        return 0
    
    def update(self, cp):
        self.did[1].config(text=int(cp))
        ab = self.abil(cp)
        if ab > 1:
            self.canvas[1].itemconfig(self.rects[1], fill="black")
        if ab > 0:
            self.canvas[0].itemconfig(self.rects[0], fill="black")
        
        
class FieldTank(Field):
    def init(self):
        self.colMain = '#600000'
        
    def abil(self, cp):
        return 2 if cp >= 55 else 1 if cp >= 7 else 0
        
class FieldBers(Field):
    def init(self):
        self.colMain = '#FF0000'
        
    def abil(self, cp):
        return 2 if cp >= 50 else 1 if cp >= 12 else 0

class FieldPal(Field):
    def init(self):
        self.colMain = '#00EE22'
        
    def abil(self, cp):
        return 2 if cp >= 60 else 1 if cp >= 25 else 0

class FieldInk(Field):
    def init(self):
        self.colMain = '#007700'
        
    def abil(self, cp):
        return 2 if cp >= 60 else 1 if cp >= 15 else 0

class FieldKan(Field):
    def init(self):
        self.colMain = '#AAAA00'
        
    def abil(self, cp):
        return 2 if cp >= 60 else 1 if cp >= 15 else 0
        
class FieldSap(Field):
    def init(self):
        self.colMain = '#885500'
        
    def abil(self, cp):
        return 2 if cp >= 60 else 1 if cp >= 15 else 0

        
class Application(tk.Frame):
    
    def say_hi(self):
        print "hi there, everyone!"

#    def createWidgets(self):
        #self.canva = Canvas(self, width=800, height=800)
        #self.canva.pack(fill=BOTH, side=LEFT)
        
        #for i in xrange(0, 100):
        #    for j in xrange(0, 100):
        #        self.rects[i][j] = self.canva.create_rectangle(j*a, i*a, j*a + a, i*a+a, outline="#fff", fill="black")

#        self.cmdframe = Frame(self)
#        self.cmdframe.pack(fill=NONE, side=RIGHT, expand=FALSE)
#        
#        self.regen = Button(self.cmdframe, width=30, height=1)
#        self.regen.config(text="REGEN", command = self.regen_rand)
#        self.regen.pack(fill=X)
#        
#        self.regevr1 = Button(self.cmdframe, width=30, height=1)
#        self.regevr1.config(text="REGEVR1", command = self.regen_evr1)
#        self.regevr1.pack(fill=X)
#        
#        self.regsync = Button(self.cmdframe, width=30, height=1)
#        self.regsync.config(text="REGSYNC", command = self.regen_sync)
#        self.regsync.pack(fill=X)        
#        
#        self.movoddhorz = Button(self.cmdframe, width=30, height=1)
#        self.movoddhorz.config(text="MOVE ODD HORZ", command = self.moveoddhorz)
#        self.movoddhorz.pack(fill=X)
#        
#        self.movoddvert = Button(self.cmdframe, width=30, height=1)
#        self.movoddvert.config(text="MOVE ODD VERT", command = self.moveoddvert)
#        self.movoddvert.pack(fill=X)        
#        
#        self.test = Button(self.cmdframe, width=30, height=1)
#        self.test.config(text="TEST", command = self.test_gen)
#        self.test.pack(fill=X)
                
#        self.QUIT = Button(self.cmdframe, width=30, height=1)
#        self.QUIT.config(text="QUIT", fg="red", command = self.quit)
#        self.QUIT.pack(fill=X)

    
    def __init__(self, master=None):
        tk.Frame.__init__(self, master)
        
#        self.tmp = Label(self, text="Hello world!")
#        self.tmp.pack()
        self.fld = FieldKan("Ivanov", self)
        self.fld.pack(fill=tk.X, pady=1, ipadx=0)
        self.fld2 = FieldSap("Petropetrov", self)
        self.fld2.pack(fill=tk.X, pady=1)
        
        self.pack()
        
        #up = struct.pack('<4c', '\x01', '\x01', '\x00', '\x00')
        up = struct.pack('<I', 22)
        self.fld.update(22)
        self.fld2.update(15)
        
#        self.fld = Field(self)
 #       self.fld.pack(fill=X)
#        self.data = [[0 for j in xrange(0,100)] for i in xrange(0,100)]
#        self.rects = [[0 for j in xrange(0,100)] for i in xrange(0,100)]
#        self.pack()
#        self.createWidgets()
#        self.regen_rand()
        #self.draw()
    def createClass(self, num):
#        if num == 0:    return FieldKan
        pass

#random.seed()
root = tk.Tk()
##root.overrideredirect(1)
root.wm_attributes('-alpha', 0.9)
app = Application(master=root)
root.geometry("200x810+600+0")
app.mainloop()
root.destroy()