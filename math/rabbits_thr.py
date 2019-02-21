from time import *
import threading

pairctr = 0
finish = False

def rabbitsex(cv, id):
  global finish
  age = 0
  while finish == False:
    cv.acquire()
    cv.wait()
    if age >= 1 and not finish:
      print 'pair', id, ' fucked!'
      global pairctr
      rabbitchilds = threading.Thread(target=rabbitsex, args=(cv,pairctr))
      pairctr += 1
      rabbitchilds.start()
    cv.release()
    age += 1


ev = threading.Condition()
#rabbits.append(ev)
rabbitpair = threading.Thread(target=rabbitsex, args=(ev, pairctr))
pairctr += 1
rabbitpair.start()

for i in xrange(0, 13):
  sleep(1)
  print "go fuck!!"
  ev.acquire()
  ev.notify_all()
  ev.release()

sleep(1)
ev.acquire()
finish = True
ev.notify_all()
ev.release()

print "rabbit business: ", pairctr, "pairs; ", pairctr*2, "rabbits"

# def rabbitsex(event):
#   global rabbits
#   print 'waiting...'
#   event.wait()
#   print 'sex'
#   event.clear()
#
#
# ev = threading.Event()
# rabbits.append(ev)
# rabbitpair = threading.Thread(target=rabbitsex, args=(ev,))
# rabbitpair.start()
#
# sleep(3)
#
# print 'setting'
# ev.set()
# print 'setted'







