import numpy as np
import wave

nchannels = 1
sampwidth = 2
framerate = 48000
nframes = 48000*5
comptype = 'NONE'
compname = 'NONE'

ampcoeff = 0.5
frametime = float(nframes) / framerate


mainrate = np.array([440.0])
maincycles = mainrate*frametime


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



wav = wave.open("music.wav", mode = "w")
wav.setparams((nchannels, sampwidth, framerate, nframes, comptype, compname))

arr = np.arange(0,stop=nframes, dtype=np.int16)

print 'Frametime = ' + str(frametime)


harmcount = 4
frequencies = harmonix(440, harmcount)
amplitudes = ampl_div(1, harmcount, 16)

print 'Freqs = ' 
print frequencies 
print '; Amps = ' 
print amplitudes

for i in xrange(0, nframes):
    arr[i] = 0
    #arr[i] = (1.0*32767.0)*np.sin(2.0*np.pi*i*(440.0*frametime)/nframes)
    for j in xrange(0, harmcount):
        arr[i] += (amplitudes[j]*32767.0)*np.sin(2.0*np.pi*i*(frequencies[j]*frametime)/nframes)
    
wav.writeframes(arr.tostring())
wav.close()

print "Finished!"

