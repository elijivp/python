

import sys
import random


f = open("pairs.txt", "w")

datas = [(x, random.uniform(0.5, 0.1)) for x in xrange(0, 1000)]
lines = map(lambda x: str(x[0]) + '  ' + str(x[1]) + '\n', datas)

f.writelines(lines)
f.close()


f = open("pairs.txt", "r")
readed = f.readlines()
f.close()

pairs = map(lambda x: (int(x.split(' ')[0].strip()), float(readed[0].split(None)[1].strip())), readed)
print pairs