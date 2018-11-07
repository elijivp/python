# Huetto

import sys
import pyparsing as pp

fsets = open("formsettings.ini_old")
lines = fsets.readlines()
fsets.close()

print lines

bKeyNumeric = True

group = pp.Word(pp.alphanums+'_'+'!')
key = pp.Word(pp.printables, excludeChars='[]=')
if bKeyNumeric:
    key.setParseAction(lambda x: int(x[0]))
value = pp.Word(pp.printables, excludeChars='[]=')
setsgroup = pp.Suppress('[') +  group + pp.Suppress(']')
setskeyvalue = pp.Group(key + pp.Suppress('=') + value)

# print setskeyvalue.parseString('100=First!')
# sys.exit(0)

rule = pp.OneOrMore(setsgroup + pp.Group(pp.OneOrMore(setskeyvalue)))
rule_as_list = rule.parseFile("formsettings.ini_old")


# rule_as_dict = dict(rule_as_list)
# print dict([['a', [1,2]], ['b', [3, 4]]])
print rule_as_list
# print rule_as_dict