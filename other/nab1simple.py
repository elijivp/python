# -*- coding: utf-8 -*-
import os, sys
import itertools
import nab1parsers as n1p

accs = list("ABCDEFGH")
accs.extend([a + '#' for a in accs] + [a + 'b' for a in accs])
accs.extend([a + 'm' for a in accs])
accs.extend([a + '7' for a in accs] + [a + '5' for a in accs])



PARSEFILE = 4
with open(sys.path[0] + "/list.txt", "r"), as f:
  PARSEFILE = f.readlines()[PARSEFILE]


markers = ["V", "C"]
MV = 0
MC = 1
mnext = lambda x: MC if x == MV else MV if x == MC else -1
markersNamed = ["Vers", "Chor"]
markV = ["Body", "Заголовок"]
markC = ["Chr", "Тело"]
BANLINES = ["ТЕКСТ", "SOME"]
# PARSEFILE = "/home/elijah/Projects/Python/other/nab1example.txt"


class Line:
  def __init__(self, linenum, marker, crnl, text):
    self.midDelim = marker
    self.midNewline = crnl
    self.midOffset = 0

    self.text = text
    self.linenum = linenum
    self.offset = 0

  def setAcc(self, accline, accoffs):
    self.accline = accline
    self.accoffs = accoffs

  def __repr__(self):
    return self.text + "\t\t->" + str(self.linenum)

  @staticmethod
  def out(lines_list, verblvl=0):
    verbfunc = [lambda l: "", lambda l:markers[l.midDelim] + str(l.midOffset) + str(l.midNewline),
                lambda l: markers[l.midDelim] + str(l.midOffset) + " [\\t=" + str(l.offset) + "]  [\\n=" + str(l.midNewline) + "]"]
    for l in lines_list:
      vf = verbfunc[verblvl](l)
      print (str(vf) + ":\t" if len(vf) else "") +  l.text + "\t\t->" + str(l.linenum)


class GroupLines:
  class Group:
    def __init__(self, marker):
      self.marker = marker
      self.lls = []
      self.acs = []
      self.scs = []

  def __init__(self, lls):
    self.lgrps = []
    marker = None
    for l in lls:
      if marker != l.midDelim:
        marker = l.midDelim
        self.lgrps.append(GroupLines.Group(marker))
      self.lgrps[-1].lls.append(l)

    for lgrp in self.lgrps:
      for l in lgrp.lls:
        lgrp.acs.extend(l.accline)

      if len(lgrp.acs) > 1:
        for mlen in xrange(6, 2, -1):
          found = True
          group = itertools.cycle(lgrp.acs[:mlen])
          for g in lgrp.acs[mlen:]:
            if g != next(group):
              found = False
              break
          if found:
            lgrp.scs = lgrp.acs[:mlen]
            break

  @staticmethod
  def out(grouplines_list):
    for lgrp in grouplines_list.lgrps:
      print markersNamed[lgrp.marker] + ":"
      print "\taccline: " + str(lgrp.acs)
      print "\tshortline: " + str(lgrp.scs)
      for l in lgrp.lls:
        print "\t" + str(l)

  def concatText(self, offset=2, newl=0, named=False):
    result = []
    for lgrp in self.lgrps:
      if result is not [] and newl != 0:
        result.extend(["" for n in xrange(newl)])
      if named:
        result.append(markersNamed[lgrp.marker])
      base = " " if lgrp.marker == MC else ""
      for l in lgrp.lls:
        result.append(base*offset + l.text)
    return result

  def concatAccs(self, named=True):
    result = []
    for lgrp in self.lgrps:
      cs = lgrp.scs if lgrp.scs != [] else lgrp.acs
      if cs:
        base = markersNamed[lgrp.marker] if named else ""
        result.append(base + ": " + " ".join(cs))
    return result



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

# example = "Тзис ис майн - текст\n" \
#           "  SOME SHIT  \n" \
#           "A B C D\n" \
#           "хеллоу1 уорлд\n" \
#           "A B C D\n" \
#           "хеллоу2 уорлд\n" \
#           "\n" \
#           "Chr:\n" \
#           "C D\n" \
#           "уорлд1 хеллоу\n" \
#           "уорлд2 хеллоу\n" \
#           "\n" \
#           "хеллоу3 уорлд\n" \
#           "хеллоу4 уорлд\n"
# "Chr:\n" \


def process(input):
  # ---  parse title  ---
  ll = input.split("\n")
  title = n1p.parseTitle(ll[0], "-")
  if title is not None:
    print "Header: ", title[0], title[1]
    ll = ll[1:]
  else:
    print "Header: <<None>>"

  # ---  ban lines  ---
  ll = n1p.banLines(ll, BANLINES)


  llCurAcc = []
  llLyr = []
  ctrSummary = 0
  marker = MV
  crnl = 0
  crnl_control = (False, False)
  uconseqOM = []
  for l in ll:
    ctrSummary += 1
    try:  # acc string
      result = n1p.parseAccs(l, accs)
      llCurAcc.extend(result)
      crnl_control = (True, False)
      continue
    except:
      pass

    try:  # marking string
      marker = n1p.parseMarking(l, markV, markC)
      if marker == markV:
        marker = MV
      elif marker == markC:
        marker = MC
      # crnl += 1
      crnl_control = (False, True)
      continue
    except:
      pass

    if len(l.lstrip()) == 0 and crnl_control[0] == False:
      if crnl_control[1] == False:
        crnl += 1
        crnl_control == (False, True)
      continue
    crnl_control = (False, False)

    # 2. tab check
    line = Line(ctrSummary, marker, crnl, l)
    line.setAcc(llCurAcc, 0)
    llCurAcc = []

    line.offset = n1p.parseOffset(l)
    line.text = line.text[line.offset:]
    if line.offset not in uconseqOM:
      uconseqOM.append(line.offset)

    # print line
    llLyr.append(line)

  uconseqOM.sort()
  # prv, conseqLM = 0, 0
  for l in llLyr:
    l.midOffset = uconseqOM.index(l.offset)

  conseqDM = [x.midDelim for x in llLyr]
  setDM = set(conseqDM)
  # print "ConseqDM = ", conseqDM, "; setDM = ", setDM
  hasNoC = MC not in setDM
  hasNoV = MV not in setDM
  if hasNoC or hasNoV:
    marker = MV if hasNoV else MC
    if len(uconseqOM) == 1:
      mainnl = None
      lst = [MC, MV] if hasNoC else [MV, MC]
      gen = (lst[i % 2] for i in xrange(1000))
      marker = next(gen)
      for l in llLyr:
        if mainnl != l.midNewline:
          mainnl = l.midNewline
          marker = next(gen)
        l.midDelim = marker
    else:
      mainoffs = None
      for l in llLyr:
        if mainoffs == None:
          mainoffs = l.midOffset
        elif mainoffs != l.midOffset:
          l.midDelim = marker
  else:
    # На входе: намечено начало КК
    # Требуется: уточнить границы КК, найти все КК
    mkg = None
    curmarker, prevl = None, None
    onCollectFaze = True

    for l in llLyr:
      offs, newl = l.midOffset, l.midNewline
      if onCollectFaze:
        if curmarker is None:
          curmarker = l.midDelim
          mkg = (l.midOffset, l.midNewline)
        elif curmarker == l.midDelim:
          mkg = (None if mkg[0] != offs else mkg[0], None if mkg[1] != newl else newl - mkg[1])
        else:
          mkg = (None if mkg[0] == offs else mkg[0], None if mkg[1] == newl else newl - mkg[1])
          # print "onbreak: ", l, mkg
          if mkg[0] is None and mkg[1] is None:
            raise "mkg not found!"
          onCollectFaze = False
      else:
        if mkg[0] is not None:
          if offs == mkg[0]:
            l.midDelim = curmarker
        else:
          if newl - prevl[1] == mkg[1]:
            l.midDelim = mnext(prevl[0])
          else:
            l.midDelim = prevl[0]
      prevl = (l.midDelim, newl)
      # print "<<" if onCollectFaze else ">>", l, mkg

  print "Ungrouped:"
  Line.out(llLyr, 1)

  result = GroupLines(llLyr)

  return result


example = ""
with open(PARSEFILE, "r") as f:
  example = "".join(f.readlines())

llGrouped = process(example)
GroupLines.out(llGrouped)

print "_________________________________\n"*3
txt = llGrouped.concatText(3, 0, False)
for t in txt:
  print t

print "_________________________________\n"*2
acs = llGrouped.concatAccs(True)
for a in acs:
  print a

print "_________________________________\n"

print example