# -*- coding: utf-8 -*-
"""
Created on Fri Apr 27 12:03:19 2018

@author: elijah
"""

import os
import shutil

PREFIX = "/home/elijah/Projects/igraph2/palettes/sample"
REPLACESTART = { 'IDL_':'idl', 'IDL_CB':'idl', 'MATLAB':'mat', 'transform':'tfm', 'gnuplot':'gnu' }
rskeys = REPLACESTART.keys()
rskeys = list(rskeys)[::-1]

IGNCHARS = '+,-.' 

STDCOLORS = { 'Red':'Rd', 'Black':'Bk', 'Blue':'Bu', 'Green':'Gn', 'White':'Wh', 'Yellow':'Ye', 'Purple':'Pu', 'Orange':'Or', 'Brown':'Br', 'Grey':'Gy' }

RESULT = "/home/elijah/Projects/igraph2/palettes/advanced"

dthree = os.walk(PREFIX)

#TT = bytes([]).maketrans(b'-+', b'__')

for (path, dirs, files) in dthree:
  print(path)
  for f in files:
#   print(f)
    originname, ext = os.path.splitext(f)
    if ext != '.png':
      continue

    name = originname
    
    prefix = ''
    for key in rskeys:
      if name.startswith(key):
        prefix = REPLACESTART[key]
        name = name[len(key):]
        
#    name = name.translate(TT)
    
    name = "".join( c for c in name if c not in IGNCHARS )
    name = name.lstrip('_')
    
    clrs = []
    for key in STDCOLORS:
      idx = name.find(key)
      if idx != -1:
        clrs.append((idx, STDCOLORS[key]))
        remsize = len(key)
        if idx + remsize < len(name) and name[idx + remsize] == 's':
          remsize += 1
        name = name[:idx] + name[idx + remsize:]
    
    for key in list(STDCOLORS.values()):
      idx = name.find(key)
      if idx != -1:
        clrs.append((idx, key))
        name = name[:idx] + name[idx + len(key):]
        
    name = name.lstrip('_')
    
    clrs.sort()
    #print (clrs)
    
    name = name.lower()
    if clrs is not []:
      for cidx, cname in clrs:
        name += cname
    
    name = prefix + '_' + name + ext
    print("%s -> %s" % (path + '/' + f, name))
    shutil.copyfile(path + '/' + f, RESULT + '/' + name)