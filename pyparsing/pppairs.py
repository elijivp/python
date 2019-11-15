
import pyparsing as pp

f = open("pairs.txt", "r")
lines = f.readlines()
f.close()

# example:
# 0  0.188402679892
# 1  0.420414561223
# 2  0.220168335908
# 3  0.258940284441

print lines[0]

#rule = pp.Word + pp.White + pp.Word

idx = pp.Word( pp.nums ).setParseAction(lambda t:int(t[0]))
num = pp.Word( pp.nums + '.' ).setParseAction(lambda t:float(t[0]))


rule = pp.OneOrMore(pp.Group(idx + num))
ptstring = rule.parseFile("pairs.txt")
print ptstring