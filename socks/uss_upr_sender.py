# -*- coding: utf-8 -*-
"""
Created on Wed Sep 18 17:41:14 2013

@author: Elijah
"""

# Echo server program
import socket
import struct
import time
import sys

HOST = '127.0.0.1'
# HOST = '192.168.56.151'
PORT = 58000

timegg = lambda: struct.pack('<d', time.time())
timestart = struct.pack('<d', time.time())
# print ('timegg size: %d' % struct.calcsize('<QQ'))
# print ('timegg value: %d %d' % (tt01, tt02))
# sys.exit(0)

def packcmd(code, data):
  size = 4*3 + len(data)
  return struct.pack('<III', size, 0, code) + data

def packcmd_withfailure(code, data):
  size = 4*3 + len(data)
  return struct.pack('<III', size+8, 0, code) + data

# strdata = \
# """I shot the sheriff, but I did not shoot the deputy
# I shot the sheriff, but I did not shoot the deputy
# All around in my home town
# They're trying to track me down
# They say they want to bring me in guilty
# For the killing of a deputy
# For the life of a deputy, but I say
# I shot the sheriff, but I swear it was in self-defense
# I shot the sheriff, and they say it is a capital offense
# Sheriff John Brown always hated me
# For what I don't know
# Every time that I plant a seed
# He said, "Kill it before it grows"
# He said, "Kill it before it grows", I say
# I shot the sheriff, but I swear it was in self-defense
# I shot the sheriff, but I swear it was in self-defense
# Freedom came my way one day
# And I started out of town
# All of a sudden I see sheriff John Brown
# Aiming to shoot me down
# So I shot, I shot him down, I say
# I shot the sheriff, but I did not shoot the deputy
# I shot the sheriff, but I did not shoot the deputy
# Reflexes got the better of me
# And what is to be must be
# Every day the bucket goes to the well
# But one day the bottom will drop out
# Yes, one day the bottom will drop out, but I say
# I shot the sheriff, but I did not shoot the deputy, oh no
# I shot the sheriff, but I did not shoot the deputy, oh no?
# """

strdata = \
"""I shot the sheriff, but I did not shoot the deputy I shot the sheriff, but I did not shoot the deputy All around in my home town They're trying to track me down They say they want to bring me in guilty For the killing of a deputy For the life of a deputy, but I say I shot the sheriff, but I swear it was in self-defense I shot the sheriff, and they say it is a capital offense Sheriff John Brown always hated me For what I don't know Every time that I plant a seed He said, "Kill it before it grows" He said, "Kill it before it grows", I say I shot the sheriff, but I swear it was in self-defense I shot the sheriff, but I swear it was in self-defense Freedom came my way one day And I started out of town
All of a sudden I see sheriff John Brown Aiming to shoot me down So I shot, I shot him down, I say I shot the sheriff, but I did not shoot the deputy I shot the sheriff, but I did not shoot the deputy Reflexes got the better of me And what is to be must be Every day the bucket goes to the well But one day the bottom will drop out Yes, one day the bottom will drop out, but I say  shot the sheriff, but I did not shoot the deputy, oh no I shot the sheriff, but I did not shoot the deputy, oh no
"""

# strdata = \
# """[I shot the sheriff, but I did not shoot the deputy, oh no
# I shot the sheriff, but I did not shoot the deputy, oh no]"""

lendata = len(strdata)

def tgen_more(N):
  num = 0
  print ('max tgen_more len = ', lendata)
  while True:
    if num + N <= lendata:
      yield strdata[num:num + N]
    elif num < lendata:
      yield strdata[num:]
    else:
      yield ''
    num += N

def tgen_tail(N):
  if lendata > N:
    return strdata[lendata - N : lendata]
  return strdata

oldmlen = -1
os_flag = 0

while True:
  try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    sock.bind((HOST, PORT))
  except BaseException as be:
    print('1. ' + str(be))
    time.sleep(0.1)
    continue

  print('Waiting for connection %s:%d' % (HOST, PORT))

  sock.listen(1)
  s, saddress = sock.accept()
  sock.close()
  print('_______________CONNECTED: ' + str(saddress))
  try:
    # s.send(DATA)
    while True:
      data = s.recv(8)
      packsize, pgasid = struct.unpack('<II', data)
      print('_____head received (need %d)' % packsize)
      readed = struct.calcsize('<II')
      passdata = b''
      while readed < packsize:
        datatmp = s.recv(packsize - readed)
        passdata += datatmp
        readed += len(datatmp)
      print('___doreaded %d' % len(passdata))
      code = 0
      if readed > 0:
        code, = struct.unpack('<i', passdata[:4])
      print('__code %d' % code)

      ret = None
      if code == 1:
        ret = packcmd(1, struct.pack('<I', 1,) + timegg() + struct.pack('<I', 12345) + timestart +
                         struct.pack('<32sHH', b'Some text', 0, 1) + timegg() + struct.pack('<128s', b'X'*127)
          )
      elif code == 2:
        rc, = struct.unpack('<I', passdata[4:8])
        keys, = struct.unpack('<32s', passdata[8:])
        keys = keys.split('\0')[0]
        if len(keys) == 0:  print ('No keys')
        else:               print ('KEYS = "' + keys + '"  type = ' + str(type(keys)) + '; len = ' + str(len(keys)))
        resultstate = [3, 1, 2, 3]
        ret = packcmd(code, timegg() + struct.pack('<I', resultstate[rc]) + timestart)
      elif code == 10: # ping
        rc, = struct.unpack('<I', passdata[4:8])
        ret = packcmd(code, timegg() + struct.pack('<I', rc))
      elif code == 101: #reboot
        ret = packcmd(code, timegg())
      elif code == 13:
        print('correction received!')
      elif code == 3:
        print('file2exec received!')
        ret = packcmd(code, timegg() + struct.pack('<I', 3))
      elif code == 4:
        print('file2compile received!')
        ret = packcmd(code, timegg() + struct.pack('<I', 3))
        # ret = packcmd(code, timegg())
        # ret = packcmd(333, timegg())
        # s.send(packcmd_withfailure(code, timegg()))
        # s.send(struct.pack('<I', 32))
        # s.close()
        # raise BaseException
      elif code == 6:
        print('file received!')
        ret = packcmd(code, timegg() + struct.pack('<I', 3))
      elif code == 8:
        print('overwrite!')
        ret = packcmd(code, timegg() + struct.pack('<I', 3))
      elif code == 12:
        clen, = struct.unpack('<I', passdata[4:8])
        print ('clen = %d, left' % clen, len(passdata[8:]))
        cdat, = struct.unpack('<' + str(clen) + 's', passdata[8:])
        print('toexec: %s' % cdat)
        ret = packcmd(code, timegg() + struct.pack('<I', 0))
      elif code == 11:  # logging
        mtype, mlen, atempo = struct.unpack('<III', passdata[4:16])
        if mlen != oldmlen:
          textogen = tgen_more(mlen)
          oldmlen = mlen
        print ('minicom sets: %d %d %d' % (mtype, mlen, atempo))
        if mtype < 2:
          if mtype == 0:
            data = next(textogen)
          else:
            data = tgen_tail(mlen)
          dlen = len(data)
          print ('to minicom: %d' % dlen)
          ret = packcmd(code, timegg() + struct.pack('<II', mtype, dlen) + struct.pack('<' + str(dlen) + 's', bytes(data.encode('utf-8'))))
        else:
          for i in range(10):
            data = next(textogen)
            dlen = len(data)
            print('async: %d' % dlen)
            s.send(packcmd(code, timegg() + struct.pack('<II', mtype, dlen) + struct.pack('<' + str(dlen) + 's',
                                                                                           bytes(data.encode('utf-8')))))
            time.sleep(0.001*atempo)

      elif code == 777: # OS image recv
        af, cs, bt = struct.unpack('<III', passdata[4:16])
        print('OS RESV: ArchFlags: %d, csum: %x, bdata: %d, factlen: %d' % (af, cs, bt, len(passdata[16:])))
        os_flag = 1
        ret = packcmd(code, timegg() + struct.pack('<I', 0))
      elif code == 778: # OS install
        reboot, = struct.unpack('<I', passdata[4:8])
        print('OS INSTALL: reboot: %d,  os_flag = %d' % (reboot, os_flag))
        ret = packcmd(code, timegg() + struct.pack('<I', 1 if os_flag == 0 else 0))

      if ret is not None:
        print ('sending ret: %d bytes' % (len(ret)))
        s.send(ret)

      if code == 101:
        time.sleep(0.2)
        raise BaseException


  except BaseException as be:
    print('2. ' + str(be))
  finally:
    oldmlen = -1
    s.close()
    print ('closed')

  # sock.close()

  time.sleep(1)
