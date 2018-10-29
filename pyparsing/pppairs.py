
import pyparsing as pp

f = open("pairs.txt", "r")
lines = f.readlines()
f.close()

print lines[0]

#rule = pp.Word + pp.White + pp.Word

idx = pp.Word( pp.nums ).setParseAction(lambda t:int(t[0]))
num = pp.Word( pp.nums + '.' ).setParseAction(lambda t:float(t[0]))

#rule = pp.OneOrMore(idx + num)
rule = pp.OneOrMore(pp.Group(idx + num))
ptstring = rule.parseFile("pairs.txt")
print ptstring