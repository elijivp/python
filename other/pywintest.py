# -*- coding: utf-8 -*-
"""
Created on Mon May 27 19:40:27 2013

@author: Elijah
"""

import win32api, win32con
import win32gui
from Tkinter import *

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,x,y,0,0)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,x,y,0,0)
    #win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,x,y,0,0)
    
#click(1650, 400)
#win32api.keybd_event(ord('x'), 0, win32con.KEYEVENTF_EXTENDEDKEY, 0)

def test():
    w=win32gui
    t = w.GetWindowText (w.GetForegroundWindow())
    print t
    
    processes = win32process.EnumProcesses()
    for pid in processes:
        #handle = win32api.OpenProcess(win32con.PROCESS_ALL_ACCESS, False, pid)
        handle = win32api.OpenProcess(win32con.PROCESS_VM_READ|win32con.PROCESS_QUERY_INFORMATION,False,pid)
        processactif = win32process.GetModuleFileNameEx(handle, 0)
        print processactif

def test2():
    name = win32gui.GetForegroundWindow()
    t,p = win32process.GetWindowThreadProcessId(name)
    handle = win32api.OpenProcess(win32con.PROCESS_VM_READ|win32con.PROCESS_QUERY_INFORMATION,False,p)
    whee = win32process.EnumProcessModules(handle)
    
    nama = win32process.GetModuleFileNameEx(handle, 0)
    
    print nama
    nama = win32process.GetModuleFileNameEx(handle, whee[1])
    print whee


#hwnd = win32gui.GetDesktopWindow()
#dc = win32gui.GetWindowDC(hwnd)

#rgb = win32gui.GetPixel(dc, 100, 100)
#print rgb


import random

a = 50
b = 20

class Application(Frame):

    def createWidgets(self):
        self.canva = Canvas(self, width=a, height=a)
        self.canva.pack(fill=BOTH, side=LEFT)
                
        self.img = PhotoImage(width=a, height=a)
        self.canva.create_image((b*2, b*2), image=self.img, state="normal")

        self.cmdframe = Frame(self)
        self.cmdframe.pack(fill=NONE, side=RIGHT, expand=FALSE)
         
        self.regen = Button(self.cmdframe, width=30, height=1)
        self.regen.config(text="GRAB", command = self.regen_rand)
        self.regen.pack(fill=X)
        
        self.cycle = Button(self.cmdframe, width=30, height=1)
        self.cycle.config(text="START", command = self.fullcycle)
        self.cycle.pack(fill=X)
        
        self.line = Label(self.cmdframe, width=30, height=1, text="i believe")
        #self.line.config(text="START")
        self.line.pack(fill=X)
        
    def regen_rand(self):
        hwnd = win32gui.GetDesktopWindow()
        dc = win32gui.GetWindowDC(hwnd)
        for i in xrange(0, b):
            for j in xrange(0, b):
                rgb = win32gui.GetPixel(dc, self.pictureX + i, self.pictureY + j)
                self.data[i][j] = rgb
        self.getAVG()
        self.draw()
        
    def fullcycle(self):
        hwnd = win32gui.GetDesktopWindow()
        dc = win32gui.GetWindowDC(hwnd)
                
        br = 5
        win = 0
        tgt = 3
        while br > 0:
            win32api.SetCursorPos((self.buttonX,self.buttonY))
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,self.buttonX,self.buttonY,0,0)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,self.buttonX,self.buttonY,0,0)            
            
            for i in xrange(0, b/2):
                for j in xrange(0, b/2):
                    rgb = win32gui.GetPixel(dc, self.pictureX + i, self.pictureY + j)
                    self.data[i][j] = rgb
            self.draw()
            
            avg = self.getAVG()
            print avg
            if (avg > 10000):
                win += 1
                print win
                if win >= tgt:
                    break
            else:
                win = 0
            br -= 1
            
        if win != tgt:
            self.line.config(text="lose")
        else:
            self.line.config(text="WIN")
        
    def getAVG(self):
        sum = 0
        for i in range(b):
            for j in range(b):
                sum += (((self.data[i][j])&0xFF) + ((self.data[i][j]>>8)&0xFF) + ((self.data[i][j]>>16)&0xFF))/3.0
        return sum
        
       
    def draw(self):
       for i in range(b):
            for j in range(b):
                x = self.data[i][j]
                s =  "#%02x%02x%02x" % ((x)&0xFF, (x>>8)&0xFF, (x>>16)&0xFF)
                self.img.put(s, (i,j))
                
    def OnMouseMove(self):
        (xm, ym) = win32api.GetCursorPos()
        str1 = "%d;%d" % (xm, ym)
        #print str1
        self.master.title(str1)
        self.after(1000, self.OnMouseMove)

    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.data = [[0 for j in xrange(0,b)] for i in xrange(0,b)]
        self.pack()
        
        self.pictureX = 1205
        self.pictureY = 511
        self.buttonX = 1257
        self.buttonY = 117
        self.createWidgets()
        self.draw()
        #self.OnMouseMove()

                     
random.seed()
root = Tk()
app = Application(master=root)
root.geometry("200x100+200+400")
app.mainloop()
root.destroy()
