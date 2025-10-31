import numpy as np
import math as mh
import matplotlib.pyplot as plt
import wave

nchannels = 1
sampwidth = 2
framerate = 48000
nframes = 48000*5
comptype = 'NONE'
compname = 'NONE'

frametime = float(nframes) / framerate





mainrate = np.array([440.0])

def harmonix(freq, harmcount=2, datatype=np.float32):
    result = np.arange(0, harmcount, dtype=datatype)
    for i in xrange(0, harmcount):
        result[i] = freq*(i+1)
    return result

def ampl_div(start, harmcount=2, divider=2.0, datatype=np.float32):
    result = np.arange(0, harmcount, dtype=datatype)
    multipl = 1.0
    for i in xrange(0, harmcount):
        result[i] = start*multipl
        multipl /= divider
    return result    



def wavwrite(wavname="music.wav", freqamp={}):
    wav = wave.open(wavname, mode = "w")
    wav.setparams((nchannels, sampwidth, framerate, nframes, comptype, compname))
    arr = np.arange(0,stop=nframes, dtype=np.int16)
    
    print 'Frametime = ' + str(frametime)
     
    for i in xrange(0, nframes):
        arr[i] = 0
        #arr[i] = (1.0*32767.0)*np.sin(2.0*np.pi*i*(440.0*frametime)/nframes)
        for j in freqamp.keys():
            arr[i] += (freqamp[j]*32767.0)*np.sin(2.0*np.pi*i*(j*frametime)/nframes)
        
    wav.writeframes(arr.tostring())
    wav.close()



def smooth(x):
    return x-1, x, x+1

a = np.arange(220, 2200, 220)


a = map(smooth, a)


def disp_delta(freq, (amp, phase)):
    #print 'Delta : ' + str(freq) + ' , amp = ' + str(amp)
    return [(freq, amp, phase)]
    
def disp_width(freq, (amp, width, phase)):
    a = []
    for i in xrange(-width, width):
        a.append((freq - i, amp, phase))
    return a

def disp_anti2(freq, (amp, width, phase)):
    a = []
    for i in xrange(freq-width, freq+width+1):
        offs = -0.001*((i - freq)**2) + amp
        if offs < 0: offs = 0
        a.append((i, offs, phase+np.pi*(i-freq)/(width*2)))
    return a

#a = np.append(a, [440])
#print a
#wavwrite("music.wav", {440.0:1.0})

#farr = [(disp_delta, 400, (0.5,0)), (disp_width, 400, (0.5, 3, 0)) ]
#farr = [(disp_delta, 400, (0.1, np.pi/2))]

#farr = [(disp_delta, 400*i, (0.1*(-i*0.2/10 + 1), i*np.pi/3)) for i in xrange(1,10)]
farr = [(disp_anti2, 400*i, (0.05*(-i*0.2/16 + 1), 6, i*np.pi/2)) for i in xrange(1,14)]


#freqs = [base*400 for base in xrange(1,15)]
#print freqs
#amps = [0.2 for i in xrange(len(freqs))]

#farr = [(disp_anti2, base*400, (0.05, 5, 0)) for base in xrange(1,6)]
#print farr
#exit()
#print farr[0][0](farr[0][1], farr[0][2])



arr = np.arange(0,stop=nframes, dtype=np.int16)
for i in xrange(0, nframes):
    arr[i] = 0
print "Cleared"

for alg in farr:
    pair_fa = alg[0](alg[1], alg[2])
    
    for p in pair_fa:
        #arr[p[0]] += 32767*p[1]
    
        amp = p[1]*32767.0
        w = 2.0*np.pi*(p[0]*frametime)/nframes
        phase = p[2]
        for i in xrange(0, nframes):
            arr[i] += amp*np.sin(w*i + phase)
        
        
print "Ready! points: " + str(nframes)

x = xrange(0, nframes)
y = arr

plt.plot(x, y, 'r.')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.show()
print "Finished!"


#exit()
wav = wave.open("music.wav", mode = "w")
wav.setparams((nchannels, sampwidth, framerate, nframes, comptype, compname))
wav.writeframes(arr.tostring())
wav.close()