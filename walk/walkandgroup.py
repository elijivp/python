# -*- coding: utf-8 -*-
import os
import sys
import pyparsing as pp

#print sys.path
#sys.exit(0)

PREFIX = "D:/GPDD/Cover/НАБОР 1".decode("utf-8")
MASK = ".mp3"
dthree = os.walk(unicode(PREFIX))

OUTFILE = sys.path[0] + "/nabor1.txt"
OUTFILELIST = sys.path[0] + "/list.txt"


test_bands = ['Band 1    - s1.txt', 'Band2    \t-    ss asd.txt', 'Band1 - s2.txt', 'Band3 - sss.txt' ]

def parseListOfStrings(ffs, delim='-', resultdelim='\n\t'):
  # ppBand = pp.Word(pp.alphanums).setParseAction(lambda t:str(t[0]))
  ppBand = pp.CharsNotIn(delim).setParseAction(lambda t: str(t[0]).rstrip())
  ppTitle = pp.Combine(pp.Word(pp.alphanums + pp.alphas8bit + "'") + pp.restOfLine).setParseAction(lambda t: str(t[0]))
  ppDelim = pp.Word(delim)
  ppRule = pp.OneOrMore(ppBand + pp.Suppress(ppDelim) + ppTitle)

  resultDict = {}
  iter = 0
  maxlen = 0
  for f in ffs:
#    print f
    ruleAsList = ppRule.parseString(f)
    band, title = ruleAsList[0], ruleAsList[1]
    if resultDict.has_key(band) is False:
      resultDict[band] = (iter, [title])
      iter += 1
      if len(band) > maxlen:
        maxlen = len(band)
    else:
      resultDict[band][1].append(title)

  maxlen += 6

  resultUnsorted = []
  addictUnsorted = []
  for k in resultDict.keys():
    ctr, titleslist = resultDict[k]
    # ss = k + ':'
    # fp = maxlen - len(ss.decode("utf-8"))
    # for t in titleslist:
    #   ss += ' '*fp + t + '\n'
    #   fp = maxlen
    # resultUnsorted.append((ctr, ss[:-1]))

    ss = k + ':' + resultdelim.join(titleslist)
    sa = (str(k) + ' ').join(titleslist)
    print '>>>'
    print ss
    print sa
    print '<<<'
    resultUnsorted.append((ctr, ss))
    addictUnsorted.append((ctr, sa))

  resultUnsorted.sort(key=lambda x: x[0])
  addictUnsorted.sort(key=lambda x: x[0])
  return ([a[1] for a in resultUnsorted], [a[1] for a in addictUnsorted])

#miumiu = parseListOfStrings(test_bands)
#print test_bands
#print miumiu
#sys.exit(0)

ffs = []
for (path, dirs, files) in dthree:
  # print(path, dirs, files)
  for f in files:
    originname, ext = os.path.splitext(f)
    if MASK is not None:
      if ext not in MASK:
        continue

#    print originname, originname.encode("utf-8")
#    sys.exit(0)
    ffs.append(originname.encode("utf-8"))
    # print originname, "...", ext

grouped, listed = parseListOfStrings(ffs, '-')
#print ffs
#print miumiu

with open(OUTFILE, "w") as o:
  o.writelines('\n'.join(grouped))

with open(OUTFILELIST, "w") as o:
  o.writelines('\n'.join(listed))

print 'Finished!'