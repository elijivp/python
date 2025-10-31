# -*- coding: utf-8 -*-
"""
Created on Mon Dec 24 12:17:03 2012

@author: Elijah
"""

from Tkinter import *
import random

rows = 30
cols = 10

class Application(Frame):
    def createWidgets(self):
        self.fieldframe = Frame(self)#, width=cols*20, height=rows*20)
        self.fieldframe.pack(fill=NONE, side=LEFT, expand=FALSE)
        
        self.fields = [[Entry(self.fieldframe, font='Arial 8', width=8) for j in xrange(0,cols)] for i in xrange(0,rows)]
        for i in xrange(0, rows):
            for j in xrange(0, cols):
                self.fields[i][j].grid(column=j, row=i)
        
        self.cmdframe = Frame(self)
        self.cmdframe.pack(fill=NONE, side=RIGHT, expand=FALSE)
        
        self.sortrows = Button(self.cmdframe, width=30, height=1)
        self.sortrows.config(text="Sort Rows", command = self.sortrows_)
        self.sortrows.pack(fill=X)
        
        self.sortcols = Button(self.cmdframe, width=30, height=1)
        self.sortcols.config(text="Sort Cols", command = self.sortcols_)
        self.sortcols.pack(fill=X)
        
        self.regen = Button(self.cmdframe, width=30, height=1)
        self.regen.config(text="regen", command = self.regen_)
        self.regen.pack(fill=X)        
                
        self.QUIT = Button(self.cmdframe, width=30, height=1)
        self.QUIT.config(text="QUIT", fg="red", command = self.quit)
        self.QUIT.pack(fill=X)
        
        
    def regen_(self):
        for i in xrange(0, rows):
            for j in xrange(0, cols):        
                self.data[i][j] = int(random.uniform(0,100))
        self.draw()
        
    def sortrows_(self):
        for i in xrange(0, rows):
            self.data[i].sort()
        self.draw()
        
    def sortcols_(self):
        #for i in xrange(0, cols):
        #   self.data[i][j] = ((i*2)%4 + j%2)%4
        term = [0 for i in xrange(0, rows)];
        for j in xrange(0, cols):
            for i in xrange(0, rows):
                term[i] = self.data[i][j]
            term.sort()
            for i in xrange(0, rows):
                self.data[i][j] = term[i]
        self.draw()

    def draw(self):
        for i in xrange(0, rows):
            for j in xrange(0, cols):        
                self.fields[i][j].delete(0,10)
                self.fields[i][j].insert(0, str(self.data[i][j]))   

    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.data = [[0 for j in xrange(0,cols)] for i in xrange(0,rows)]
        self.pack()
        self.createWidgets()
        self.regen_()
        #self.draw()

random.seed()
root = Tk()
app = Application(master=root)
root.geometry("1000x510+200+200")
app.mainloop()
root.destroy()