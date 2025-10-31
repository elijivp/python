import array
import struct

# inname = "/home/elijah/2024-09-06_08-09-17.ssi"
# inname = "/home/elijah/24-09-24_11-54-24.ssi"
inname = "/home/elijah/24-09-24_11-54-24.ssirepacked"

# codes = [ 0x73736920, 0x6E617669, 0x64617461 ]
codes = [ 0x73736920, 0x6976616e, 0x64617461 ]

file = open(inname, "rb")

while True:
  try:
    code, = struct.unpack("<I", file.read(4))
    if code == codes[0]:
      print ("ssi")
      file.read(60)
    elif code == codes[1]:
      print("navi")
      file.read(8192)
    elif code == codes[2]:
      print("data")
      pref = file.read(40)
      cadrnum, depth1 = struct.unpack("<I32xf", pref)
      print(cadrnum, depth1)
      CHANS = 64
      SAMPLES = 1024
      data = file.read(CHANS*SAMPLES*4)
      postf = file.read(4)
      total = []
      offset = 0
      for i in range(CHANS):
        sdata = data[offset:offset + SAMPLES*4]
        samples = array.array('f')
        samples.frombytes(sdata)
        print(i, samples.tolist()[0:4])
        offset += SAMPLES*4
      #
      # readed = 4
      # while True:
      #   code2, = struct.unpack("<I", file.read(4))
      #   readed += 4
      #   if code2 in codes:
      #     file.seek(file.tell()-4)
      #     print("Readed: %d, got %x" % (readed, code2))
      #     break
    else:
      print("Wrong code!", hex(code))
      break
  except:
    print("Excepted")
    break

print("FINISHED")
