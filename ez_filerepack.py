import array
import struct

CHANS = 64
SAMP0 = 10000
SAMP1 = 1024
SOF = 4

# inname = "/home/elijah/2024-09-06_08-09-17.ssi"
inname = "/home/elijah/24-09-24_11-54-24.ssi"

# codes = [ 0x73736920, 0x6E617669, 0x64617461 ]
codes = [ 0x73736920, 0x6976616e, 0x64617461 ]

fileIN = open(inname, "rb")

outname = inname + "repacked"
fileOUT = open(outname, "wb")
cadrnumOUT = 1
cf0 = [b'' for i in range(64)]
cf0size = 0

while True:
  packedheader = fileIN.read(4)
  code, = struct.unpack("<I", packedheader)
  if code == codes[0]:
    print ("ssi")
    tfr = fileIN.read(60)
    fileOUT.write(packedheader + tfr)
  elif code == codes[1]:
    print("navi")
    tfr = fileIN.read(8192)
    fileOUT.write(packedheader + tfr)
  elif code == codes[2]:
    print("data")
    pref = fileIN.read(40)
    cadrnum, depth1 = struct.unpack("<I32xf", pref)
    print(cadrnum, depth1)


    data = fileIN.read(CHANS*SAMP0*SOF)
    postf = fileIN.read(4)

    offset = 0
    # cf10000 = [[] for i in CHANS]
    for i in range(CHANS):
      cf0[i] = cf0[i] + data[i*SAMP0*SOF:(i+1)*SAMP0*SOF]
    cf0size += SAMP0

    while cf0size >= SAMP1:
      pref_repacked = struct.pack("<I32xf", cadrnumOUT, depth1)
      fileOUT.write(packedheader + pref_repacked)
      cadrnumOUT += 1

      for o in range(CHANS):
        cf1o = cf0[o][0:SAMP1*SOF]
        cf0[o] = cf0[o][SAMP1*SOF:]
        fileOUT.write(cf1o)

      fileOUT.write(postf)
      cf0size -= SAMP1
      print ("Formed cadrnum: %d, samples left: %d" % (cadrnumOUT, cf0size))

    # for i in range(CHANS):
    # sdata = data[offset:offset+FD*4]
    # samples = array.array('f')
    # samples.frombytes(sdata)
    # print(i, samples.tolist()[0:4])
    # offset += FD*4


  else:
    print("Wrong code!", hex(code))
    break
  # finally:
    # print(be)
    # break

fileIN.close()
fileOUT.close()

print("FINISHED")
