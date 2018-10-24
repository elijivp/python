import fileinput
import os

PATH = '/home/elijah/Projects/oldgraphs3_todel/igraph3_dostrprint'
CPPFILES = []

def visit(arg, dirname, names):
    for n in names:
        ext = os.path.splitext(n)
        # print ext
        if ext[1] in ['.cpp']:
            fullpath = dirname + '/' + n
            global CPPFILES
            CPPFILES.append(fullpath)
            # print fullpath

os.path.walk(PATH, visit, None)

print len(CPPFILES), 'files found!'


for filename in CPPFILES:
    lines = []
    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    linectr = 0
    goodline = 0
    for sline in lines:
        sline = sline.lstrip()
        if sline.startswith("#include"):
            goodline = linectr
        elif sline.startswith("#"):
            pass
        elif len(sline) > 0:
            if sline[0].isalnum():
                goodline = linectr
                break
        linectr += 1

    print filename, goodline

    lines.insert(goodline, '#include "shminclude.h"\n')

    f = open(filename, "w")
    f.writelines(lines)
    f.close()



print 'Finished'