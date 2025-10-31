# -*- coding: utf-8 -*-
import os, sys
import pyparsing as pp
import itertools

accs = list("ABCDEFGH")
accs.extend([a + '#' for a in accs] + [a + 'b' for a in accs])
accs.extend([a + 'm' for a in accs])
accs.extend([a + '7' for a in accs] + [a + '5' for a in accs])

markers = ["V", "C"]

# ppBand = pp.Word(pp.alphanums).setParseAction(lambda t:str(t[0]))
titleDelim = "-"
ppBand = pp.CharsNotIn(titleDelim).setParseAction(lambda t: str(t[0]).rstrip())
ppTitle = pp.Combine(pp.Word(pp.alphas8bit) + pp.restOfLine).setParseAction(lambda t: str(t[0]))
ppDelim = pp.Word(titleDelim)
ppTitleRule = ppBand + pp.Suppress(ppDelim) + ppTitle
def parseTitle(ffs):
  try:
    ruleAsList = ppTitleRule.parseString(ffs)
    author, title = ruleAsList[0], ruleAsList[1]
    # return str(band), str(title)
    return author, title
  except:
    return None

ppAccs = pp.Or(accs)
ppLineAcc = pp.OneOrMore(ppAccs + pp.Suppress(pp.White() | pp.lineEnd)) #.setParseAction(lambda s, l, t: [s, l, t])
def parseAccs(ffs):
  ruleAsList = list(ppLineAcc.parseString(ffs))
  return ruleAsList

# print parseAccs("A B A B ")
# print parseAccs("")
# sys.exit(0)

def parseMarking(ffs):
  markV = ["Header", "Заголовок"]
  markC = ["Body", "Тело"]
  ppMarking = pp.Or( markV + markC )
  # ppMarkingRule = pp.Combine(ppMarking + pp.restOfLine).setParseAction(lambda t: str(t[0]))
  ppMarkingRule = ppMarking.setParseAction(lambda t: str(t[0]))
  ppMarkingResult = ppMarkingRule.parseString(ffs)[0]
  print ppMarkingResult
  if str(ppMarkingResult) in markV:
    return "V"
  if str(ppMarkingResult) in markC:
    return "C"
  return "?"

ppWhites = pp.White().setParseAction(lambda t: len(t[0]))
def parseOffset(ffs):
  result = 0
  try:
    result = ppWhites.parseString(l)[0]
  except:
    pass
  return result

#print parseMarking("Header:")
#sys.exit(0)


PARSEFILE = "/home/elijah/Projects/Python/other/input.txt"
BANLINES = ["ТЕКСТ", "SOME"]

# example = "Тзис ис майн - текст\n" \
#           "A B C D\n" \
#           "хеллоу уорлд\n" \
#           "Body\n" \
#           "B C D A\n" \
#           "уорлд хеллоу\n"

# example = "Тзис ис майн - текст\n" \
#           "  SOME SHIT  \n" \
#           "A B C D\n" \
#           "хеллоу1 уорлд\n" \
#           "хеллоу2 уорлд\n" \
#           "\n" \
#           "  уорлд1 хеллоу\n" \
#           "  уорлд2 хеллоу\n" \
#           "хеллоу3 уорлд\n" \
#           "хеллоу4 уорлд\n"

# example = "Тзис ис майн - текст\n" \
#           "  SOME SHIT  \n" \
#           "A B C D\n" \
#           "хеллоу1 уорлд\n" \
#           "хеллоу2 уорлд\n" \
#           "\n" \
#           "уорлд1 хеллоу\n" \
#           "уорлд2 хеллоу\n" \
#           "\n" \
#           "хеллоу3 уорлд\n" \
#           "хеллоу4 уорлд\n"

example = "Тзис ис майн - текст\n" \
          "  SOME SHIT  \n" \
          "A B C D\n" \
          "Header:\n" \
          "хеллоу1 уорлд\n" \
          "хеллоу2 уорлд\n" \
          "\n" \
          "Body:\n" \
          "уорлд1 хеллоу\n" \
          "уорлд2 хеллоу\n" \
          "\n" \
          "хеллоу3 уорлд\n" \
          "хеллоу4 уорлд\n"



# print accs
# sys.exit(0)

ll = example.split("\n")

title = parseTitle(ll[0])
if title is not None:
  print "Header: ", title[0], title[1]
  ll = ll[1:]
else:
  print "Header: <<None>>"


# ban lines
ppBan = pp.Or( BANLINES )
ll_spec = []
for l in ll:
  # ppMarkingRule = pp.Combine(ppMarking + pp.restOfLine).setParseAction(lambda t: str(t[0]))
  try:
    ppBan.parseString(l.upper())
    print "Banned: ", l
  except:
    ll_spec.append(l)
ll = ll_spec

# ppRule = pp.OneOrMore(ppBand + pp.Suppress(ppDelim) + ppTitle)

# example.decode("ascii").encode("utf-8")

def markMov(n, startn=0):
  return markers[(n-startn)%len(markers)]

class Line:
  def __init__(self, linenum, marker, crnl, text):
    self.delimMarker = marker
    self.newlineMarker = crnl
    self.text = text
    self.linenum = linenum
    self.offset = 0
    self.offsetMarker = 0
    # self.finalMarker = None

  def __repr__(self):
    return str(self.delimMarker) + ":  " + self.text

def printLines(llist, verblvl=0):
  def subprint(l, suffix=""):
    # if l.finalMarker is not None:
    #   print str(l.finalMarker) + "\t(" + str(suffix) + ")" + "\t" + l.text + "\t\t->" + str(l.linenum)
    # else:
    print str(suffix) + ":" + "\t" + l.text + "\t\t->" + str(l.linenum)
  if verblvl == 0:
    for l in llist:
      subprint(l)
  elif verblvl == 1:
    for l in llist:
      subprint(l, str(l.delimMarker) + str(l.offsetMarker) + str(l.newlineMarker))
  elif verblvl == 2:
    for l in llist:
      subprint(l, str(l.delimMarker) + str(l.offsetMarker) + " [\\t=" + str(l.offset) + "]  [\\n=" + str(l.newlineMarker) + "]")

llAcc = []
llLyr = []
ctrSummary = 0
marker = "V"
# markers = { "V":0, "C":0 }
crnl = 0
crnl_control = (False, False)
csqTAB = []
for l in ll:
  ctrSummary += 1
  try:        # acc string
    result = parseAccs(l)
    llAcc.append((ctrSummary, result))
    crnl_control = (True, False)
    continue
  except:
    pass

  try:        # marking string
    marker = parseMarking(l)
    crnl += 1
    crnl_control = (False, True)
    continue
  except:
    pass

  # other string
  # 1. empty line check

  if len(l.lstrip()) == 0 and crnl_control[0] == False:
    if crnl_control[1] == False:
      crnl += 1
      crnl_control == (False, True)
    continue
  crnl_control = (False, False)

  # 2. tab check

  line = Line(ctrSummary, marker, crnl, l)  #markers[marker],

  # print l
  line.offset = parseOffset(l)
  line.text = line.text[line.offset:]
  try:
    line.offsetMarker = csqTAB.index(line.offset)
  except:
    csqTAB.append(line.offset)
    line.offsetMarker = len(csqTAB)-1

  # print line
  llLyr.append(line)


def llSplitBy(llList, keyfunc):
  starter = None
  cl = []
  for l in llList:
    currer = keyfunc(l)
    if starter is None or starter != currer:
      cl.append((currer, [l]))
      starter = currer
    else:
      cl[-1][1].append(l)
  return cl

def makeSplit(llList, sublist):
  pass

gbDelim = llSplitBy(llLyr, lambda x: x.delimMarker)
gbOffset = llSplitBy(llLyr, lambda x: x.offsetMarker)
gbNewline = llSplitBy(llLyr, lambda x: x.newlineMarker)

gbMain = None

countDM, countOM, countLM = len(gbDelim), len(gbOffset), len(gbNewline)
print "Counts:  delimMarker = ", countDM, "; offsetMarker = ", countOM, "; newlineMarker = ", countLM

if countDM == 1 and countOM == 1 and countLM == 1:
  gbMain = gbDelim
elif countDM >= countOM and countLM == 1 or countDM >= countLM and countOM == 1:
  v1len = next((len(gg[1]) for gg in gbDelim if gg[0] == "V"), None)
  clen = next((len(gg[1]) for gg in gbDelim if gg[0] == "C"), None)
  if clen is not None:
    gbMain = gbDelim
  elif v1len is None:
    pass hy9ss
elif countDM == 1 and countOM > countLM:
  gbMain = [(markers[m], l) for m, l in gbOffset]
elif countDM == 1 and countOM == 1 and countLM > 1:
  gbMain = [(markMov(m), l) for m, l in gbNewline]
elif countDM < countLM and countOM <= countLM:
  d, l = 0, 0
  v1len = next((len(gg[1]) for gg in gbDelim if gg[0] == "V"), None)
  clen = next((len(gg[1]) for gg in gbDelim if gg[0] == "C"), None)
  if v1len is None and clen is not None:

    
  print v1len, clen
  sys.exit(0)
  innerSplitting = len(gbDelim[0][1]) > len(gbNewline[0][1])
  if innerSplitting:
    clen = 0
    for dd in gbDelim:
      if dd[0] == marker[1]:
        clen = len(dd[1])
        break
    if clen:
      pass


  gbMain = []
  # while i<countDM:
  #   if gbDelim[i][1] == gbNewline[i][1]:
  #     print "equal pair", i
  #   else:
  #     print "pair diff", i
  #   gbMain.append(gbDelim[i])
  #   i+=1
  while l<countLM:
    if gbDelim[d][1] == gbNewline[l][1]:
      gbMain.append(gbDelim[d])
      print "equal pair", d, l
      d += 1
    else:
      for dl, ll in gbDelim[d][1], gbNewline[l][1]:
        print dl, ll
      gbMain.append((gbDelim[d][0], gbNewline[l][1]))
      print "pair diff", d, l
    l += 1
elif countDM < countOM and countLM < countOM:
  print "not yet"
  sys.exit(111)
else:
  print "failure"
  sys.exit(111)

for m, l in gbMain:
  print m, ":"
  printLines(l, 2)









sys.exit(0)

countDM = len(set([x.delimMarker for x in llLyr]))
countOM = len(set([x.offsetMarker for x in llLyr]))
countLM = len(set([x.newlineMarker for x in llLyr]))

print "Counts:  delimMarker = ", countDM, "; offsetMarker = ", countOM, "; newlineMarker = ", countLM

llGroup = []
llDictTemp = {}

if countDM == 1:
  if countOM == 1:
    if countLM == 1:  
      llGroup.append(("V", []))
      for l in llLyr:
        llGroup[0][1].append(l)
    else:
      pass
      # starter = None
      # for l in llLyr:
      #   if starter is None or starter != l.newlineMarker:
      #     starter = l.newlineMarker
      #     llGroup.append((markMov(starter), [l]))
      #     continue
      #   llGroup[-1][1].append(l)
  else:
    if countOM != countLM:
      print "Warning! count \\t != count \\n"
    for l in llLyr:
      starter = None
      if starter is None or starter != l.offsetMarker:
        starter = l.offsetMarker
        llGroup.append((markers[l.offsetMarker], [l]))
        continue
      llGroup[-1][1].append(l)
else:
  # countDM here > 1
  if countDM > 1 and countDM > countOM and countDM > countLM:
    for l in llLyr:
      if llGroup == [] or l.delimMarker != llGroup[-1][0]:
        llGroup.append((l.delimMarker, [l]))
        continue
      llGroup[-1][1].append(l)
  else:
    sys.exit(228)

print "llgroup________________________"
for s, l in llGroup:
  print s
  printLines(l, 0)
print "llgroup________________________"


# elif countDM > 1 and countOM == 1:
#   if countOM > countDM:
#     # prevs =
#     changed = None
#     m, p = "", 0
#     for l in llLyr:
#       if m == "":
#         m = l.delimMarker
#         llGroup.append()
#         changed = (l.delimMarker, l.newlineMarker)
#         m, p = l.delimMarker, l.newlineMarker
#         continue
#       if changed[0]changed l.delimMarker
#   for l in llLyr:
#     x.finalMarker = x.delimMarker
# # elif countDM > 1 and countOM > 1:
# #   if countDM == countOM:
# #     pass
# #   else:
# #     pass
# elif countDM > countOM:
#   pass
# else:
#   l.crnl
#   pass


print "Result acc: ", llAcc
print "Result lyr: "
printLines(llLyr, 1)











# def parseListOfStrings(ffs, delim='-', resultdelim='  '):
  # ppBand = pp.Word(pp.alphanums).setParseAction(lambda t:str(t[0]))
  # ppBand = pp.CharsNotIn(delim).setParseAction(lambda t: str(t[0]).rstrip())
  # ppTitle = pp.Combine(pp.Word(pp.alphanums) + pp.restOfLine).setParseAction(lambda t: str(t[0]))
  # ppDelim = pp.Word(delim)
  # ppRule = pp.OneOrMore(ppBand + pp.Suppress(ppDelim) + ppTitle)
  # resultDict = {}
  # iter = 0
  # for f in ffs:
  #   ruleAsList = ppRule.parseString(f)
  #   band, title = ruleAsList[0], ruleAsList[1]
  #   if resultDict.has_key(band) is False:
  #     resultDict[band] = (iter, [title])
  #     iter += 1
  #   else:
  #     resultDict[band][1].append(title)
  #
  # resultUnsorted = []
  # for k in resultDict.keys():
  #   ctr, titleslist = resultDict[k]
  #   resultUnsorted.append((ctr, k + ':   ' + resultdelim.join(titleslist)))
  # resultUnsorted.sort(key=lambda x: x[0])
  # resultSorted = [a[1] for a in resultUnsorted]
  # return resultSorted

# parseListOfStrings([])

#
# if countDM == 1 and countOM == 1:
#   if countLM == 1:
#     llGroup.append("V", [l])
#     for l in llLyr:
#       llGroup[0][1].append(l)
#   else:
#     # starter = None
#     for l in llLyr:
#       if starter is None or starter != l.newlineMarker:
#         starter = l.newlineMarker
#         llGroup.append(markMov(starter), [l])
#         continue
#       llGroup[-1][1].append(l)
# elif countDM == 1 and countOM > 1:
#   if countOM != countLM:
#     print "Warning! count \\t != count \\n"
#
#   for l in llLyr:
#     if starter is None or starter != l.newlineMarker:
#       starter = l.offsetMarker
#       llGroup.append(markers[l.offsetMarker], [l])
#       continue
#     llGroup[-1][1].append(l)
# elif countDM > 1 and countOM == 1:
#   if countLM <= 1:
#     pass
#   else:
#     for l in llLyr:
#       if llGroup == [] or l.delimMarker != llGroup[-1][0]:
#         llGroup.append(l.delimMarker, [l])
#         continue
#       llGroup[-1][1].append(l)
# elif countDM > countOM:
#   for l in llLyr:
#     if llGroup == [] or l.delimMarker != llGroup[-1][0]:
#       llGroup.append(l.delimMarker, [l])
#       continue
#     llGroup[-1][1].append(l)
# elif countDM < countOM:
#   if countLM > 1:
#     pass
#   else:
#     for l in llLyr:
#       if llGroup == [] or l.delimMarker != llGroup[-1][0]:
#         llGroup.append((l.delimMarker, None, l.newlineMarker, [l]))
#         continue
#       llGroup[-1][3].append(l)
#
#
# print "llgroup________________________"
# for s, l in llGroup:
#   print s
#   printLines(l, 1)
# print "llgroup________________________"
#
#
# # elif countDM > 1 and countOM == 1:
# #   if countOM > countDM:
# #     # prevs =
# #     changed = None
# #     m, p = "", 0
# #     for l in llLyr:
# #       if m == "":
# #         m = l.delimMarker
# #         llGroup.append()
# #         changed = (l.delimMarker, l.newlineMarker)
# #         m, p = l.delimMarker, l.newlineMarker
# #         continue
# #       if changed[0]changed l.delimMarker
# #   for l in llLyr:
# #     x.finalMarker = x.delimMarker
# # # elif countDM > 1 and countOM > 1:
# # #   if countDM == countOM:
# # #     pass
# # #   else:
# # #     pass
# # elif countDM > countOM:
# #   pass
# # else:
# #   l.crnl
# #   pass
