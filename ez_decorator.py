import time

def howlong(f):
    def tmp(*args, **kwargs):
        t = time.time()
        res = f(*args, **kwargs)
        print "time: %f" % (time.time()-t)
        return res

    return tmp

@howlong
def ololoer():
    a = [i for i in xrange(0,600)]


def sumrange(arg):
    return sum(xrange(arg))



#sumrange(10**2)
ololoer()
print 'Finished'