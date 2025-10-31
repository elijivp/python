# -*- coding: utf-8 -*-

import pyparsing as pp

def parseTitle(ffs, titleDelim="-"):
  ppBand = pp.CharsNotIn(titleDelim).setParseAction(lambda t: str(t[0]).rstrip())
  ppTitle = pp.Combine(pp.Word(pp.alphas8bit) + pp.restOfLine).setParseAction(lambda t: str(t[0]))
  ppDelim = pp.Word(titleDelim)
  ppTitleRule = ppBand + pp.Suppress(ppDelim) + ppTitle
  try:
    ruleAsList = ppTitleRule.parseString(ffs)
    author, title = ruleAsList[0], ruleAsList[1]
    # return str(band), str(title)
    return author, title
  except:
    return None

def banLines(ll, BANLINES):
  ppBan = pp.Or(BANLINES)
  result = []
  for l in ll:
    try:
      ppBan.parseString(l.upper())
      print "Banned: ", l
    except:
      result.append(l)
  return result

def parseAccs(ffs, accs):
  ppAccs = pp.Or(accs)
  ppLineAcc = pp.OneOrMore(ppAccs + pp.Suppress(pp.White() | pp.lineEnd)) #.setParseAction(lambda s, l, t: [s, l, t])
  ruleAsList = list(ppLineAcc.parseString(ffs))
  return ruleAsList

def parseMarking(ffs, markV, markC):
  ppMarking = pp.Or( markV + markC )
  # ppMarkingRule = pp.Combine(ppMarking + pp.restOfLine).setParseAction(lambda t: str(t[0]))
  ppMarkingRule = ppMarking.setParseAction(lambda t: str(t[0]))
  ppMarkingResult = ppMarkingRule.parseString(ffs)[0]
  if str(ppMarkingResult) in markV:
    return markV
  if str(ppMarkingResult) in markC:
    return markC
  raise "Unknown Marking"

ppWhites = pp.White().setParseAction(lambda t: len(t[0]))
def parseOffset(ffs):
  result = 0
  try:
    result = ppWhites.parseString(ffs)[0]
  except:
    pass
  return result