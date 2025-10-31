import os
import itertools

PREFIX = "/home/elijah/projects/owner/bsdraw/palettes/advanced"
MASK = None

OUTFILE = "/home/elijah/Projects/Python/ez_walkdir.txt"
PATH_EXT = (True, True, True)

ffs = []
for (path, dirs, files) in os.walk(PREFIX):
  # print(path, dirs, files)
  for f in files:
    originname, ext = os.path.splitext(f)
    if MASK is not None:
      if ext not in MASK:
        continue
    result = "".join(itertools.compress([path + "/", originname, ext], PATH_EXT))
    ffs.append(result)
    # print originname, "...", ext

print (ffs)

# with open(OUTFILE, "w+") as o:
#   o.write("\n".join(ffs))
