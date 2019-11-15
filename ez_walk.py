import os
import shutil

PREFIX = "/home/elijah/Projects/bsdraw/palettes/advanced"
MASK = None
dthree = os.walk(PREFIX)
OUTFILE = "/home/elijah/Projects/Python/ez_walkdir.txt"


ffs = []
for (path, dirs, files) in dthree:
  # print(path, dirs, files)
  for f in files:
    originname, ext = os.path.splitext(f)
    if MASK is not None:
      if ext not in MASK:
        continue
    ffs.append(originname + "\n")
    # print originname, "...", ext

# print ffs

with open(OUTFILE, "w+") as o:
  o.writelines(ffs)
