import os
import pyparsing as pp
import itertools

PREFIX = "/home/elijah/Projects/bsdraw/palettes/advanced"
MASK = None
dthree = os.walk(PREFIX)
OUTFILE = "/home/elijah/Projects/Python/ez_walkdir.txt"

test_bands = ['Band 1    - s1.txt', 'Band2    \t-    ss asd.txt', 'Band1 - s2.txt', 'Band3 - sss.txt' ]

def parseListOfStrings(ffs, delim='-', resultdelim='  '):
  # ppBand = pp.Word(pp.alphanums).setParseAction(lambda t:str(t[0]))
  ppBand = pp.CharsNotIn(delim).setParseAction(lambda t: str(t[0]).rstrip())
  ppTitle = pp.Combine(pp.Word(pp.alphanums) + pp.restOfLine).setParseAction(lambda t: str(t[0]))
  ppDelim = pp.Word(delim)
  ppRule = pp.OneOrMore(ppBand + pp.Suppress(ppDelim) + ppTitle)

  resultDict = {}
  iter = 0
  for f in ffs:
    ruleAsList = ppRule.parseString(f)
    band, title = ruleAsList[0], ruleAsList[1]
    if resultDict.has_key(band) is False:
      resultDict[band] = (iter, [title])
      iter += 1
    else:
      resultDict[band][1].append(title)

  resultUnsorted = []
  for k in resultDict.keys():
    ctr, titleslist = resultDict[k]
    resultUnsorted.append((ctr, k + ':   ' + resultdelim.join(titleslist)))
  resultUnsorted.sort(key=lambda x: x[0])
  resultSorted = [a[1] for a in resultUnsorted]
  return resultSorted


# miumiu = parseListOfStrings(test_bands)
# print test_bands
# print miumiu


ffs = []
for (path, dirs, files) in dthree:
  # print(path, dirs, files)
  for f in files:
    originname, ext = os.path.splitext(f)
    if MASK is not None:
      if ext not in MASK:
        continue

    ffs.append(originname)
    # print originname, "...", ext

miumiu = parseListOfStrings(ffs, '_')
print ffs
print miumiu

with open(OUTFILE, "w+") as o:
  o.writelines('\n'.join(miumiu))