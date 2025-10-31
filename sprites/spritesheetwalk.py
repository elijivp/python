import os
from spritesheetgen import spritesheetgen, binshow

fnamepref = r"/home/elijah/projects/grant/bin/uss/ims_sprites/cl100/cl*.png"

pps = fnamepref.split("*")
assert (len(pps) == 2)
PREFIX = os.path.split(fnamepref)[0]
ffs = []
for (path, dirs, files) in os.walk(PREFIX):
  # print(path, dirs, files)
  for f in files:
    originname, ext = os.path.splitext(f)
    fchck = path + "/" + f
    # print (fchck, pps[0])
    if fchck.startswith(pps[0]) and pps[1] == ext:
      if fchck.count('set') > 0:
        continue
      ffs.append(fchck)

for f in ffs:
  print (ffs)
  spritesheetgen(stepdegrees=3, columns=10, rotateable=True, filename_in=f)