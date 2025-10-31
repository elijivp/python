#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import math

koef = 1000
firstlvl = 5000
rounds = 10
totallvl = 100

x = np.linspace(0.0, 1.0, 270)

sign = lambda c: 1 if c > 0 else -1 if c < 0 else 1
stepNeg = lambda c: 0 if c >= 0 else 1

# mathf = [  (1.2 / (1 + 4.5*c*x) - 0.2) for c in [ 0, 0.25, 0.5, 0.75, 1.0 ] ]
# mathf = [  -((1.2 / (1 + 4.5*c*x) - 0.2) - 1) for c in [ 0, 0.25, 0.5, 0.75, 1.0 ] ]
# mathf = [  (1.0 - x)*(1.2 / (1 + 4.5*c*x) - 0.2) for c in [ 0, 0.25, 0.5, 0.75, 1.0 ] ]
# mathf = [  (2.0 - x*2) - (1.0 - x)*(1.2 / (1 + 0.5*c*x) - 0.2) for c in [ 0, 0.25, 0.5, 0.75, 1.0 ] ]
# mathf = [  (1.0 - x)*-((1.2 / (1 + 4.5*c*x) - 0.2) - 1) for c in [ 0, 0.25, 0.5, 0.75, 1.0 ] ]

# mathf = [  (1.0 - x)*sign(c)*(1.2 / (1.2 + 4.5*abs(c)*x) - 0.2 - 1) for c in [ -1.0, -0.5, 0, 0.5, 1.0 ] ]

# mathf = [  (0 if c >= 0 else 1)*(2.0 - x*2) + (1 if c >= 0 else -1)*(1.0 - x)*(1.0 / (1 + 6.2*abs(c)*x)) for c in [ -1.0, -0.5, 0, 0.5, 1.0 ] ]
# mathf = [ 1.0 - (1.0 / (1.0 + 0.1*x)),
#           1.0 - (1.0 / (1.0 + 1.0*x)),
#           1.0 - (1.0 / (1.0 + 4.0*x)),
#           1.0 - (1.0 / (1.0 + 10.0*x)),
#           1.0 - (1.0 / (1.0 + 100.0*x)) ]
# mathf = [ (1.0 - x)*(1.0 - (1.0 / (1.0 + 0.1*x))),
#           (1.0 - x)*(1.0 - (1.0 / (1.0 + 1.0*x))),
#           (1.0 - x)*(1.0 - (1.0 / (1.0 + 4.0*x))),
#           (1.0 - x)*(1.0 - (1.0 / (1.0 + 10.0*x))),
#           (1.0 - x)*(1.0 - (1.0 / (1.0 + 100.0*x))) ]

# mathf = [ 0.1*x*x,
#           1.0*x*x,
#           4.0*x*x,
#           10.0*x*x,
#           100.0*x*x ]

coeffs = [0.1, 0.5, 0.8, 0.9, 0.99]



### parabol
# mathf = [ c*x*x for c in coeffs ]

### grumpy-smile
# mathf = [ 1.0 - (1.0 / (1.0 + (1.0/(1.0 - c)-1.0)*x)) for c in coeffs ]
# mathf = [ 1.0 / (1.0 + (1.0/c - 1.0)*x) for c in coeffs ]
# mathf = [ 1.0 - 1.0/(1.0 + c/(1.0 - c)*(1 - x)) for c in coeffs ]
# mathf = [ 1.0/(1.0 + (1.0 - c)/c*(1 - x)) for c in coeffs ]

### sub
# mathf = [ x / (1.0 + (1.0/c - 1.0)*abs(x)) for c in coeffs ]

### sigmoids
# mathf = [ 0.5 + 0.3*2*(x-c)*4 / (1.0 + 2*abs(x-c)*4) for c in coeffs ]
# mathf = [ c + 0.3*2*(x-0.5)*4 / (1.0 + 2*abs(x-0.5)*4) for c in coeffs ]

### full sigmoid
# mathf = [ 0.5 + 2*(x-0.5) / (1.0 + 2*abs(x-0.5)) for c in coeffs ]
### ceiled sigmoid
# mathf = [ c + 4*(1-c)*(x-0.5) / (1.0 + 2*abs(x-0.5)) for c in coeffs ]
### floored sigmoid
# mathf = [ c + (4*c)*(x-0.5) / (1.0 + 2*abs(x-0.5)) for c in coeffs ]


### reversed sigmoids
# mathf = [ 0.5 + 0.3*2*(c-x)*4 / (1.0 + 2*abs(c-x)*4) for c in coeffs ]
# mathf = [ c + 0.3*2*(0.5-x)*4 / (1.0 + 2*abs(0.5-x)*4) for c in coeffs ]

### full sigmoid
# mathf = [ 0.5 + 2*(0.5-x) / (1.0 + 2*abs(0.5-x)) for c in coeffs ]
### ceiled sigmoid
# mathf = [ c + 4*(1-c)*(0.5-x) / (1.0 + 2*abs(0.5-x)) for c in coeffs ]
### floored sigmoid
# mathf = [ c + (4*c)*(0.5-x) / (1.0 + 2*abs(0.5-x)) for c in coeffs ]


# coeffs = [ 0.6, 0.7, 0.75, 0.95 ]
# mathf = [ c + 0.6*2*(x-0.2)*8 / (1.0 + 2*abs(x-0.2)*8) for c in coeffs ]      # PATHS
#
# coeffs = [ 1.35 ]
# mathf = [ c + 0.65*2*(x-0.2)*8 / (1.0 + 2*abs(x-0.2)*8) for c in coeffs ]     # SKODIFF
# mathf = [ 1.0 - (1.0 / (1.0 + (1.0/(1.0 - c)-1.0)*x)) for c in coeffs ]

### stepper
# mathf = [ 0.5 + 0.5*200*(x-0.5) / (1.0 + 200*abs(x-0.5)) for c in coeffs ]
# coeffs = [ 0.2 ]
# mathf = [ 0.5 + 0.5*100*(c-x) / (1.0 + 100*abs(c-x)) for c in coeffs ]

### curver full
# coeffs = [ -1, -0.5, 0.0, 0.5, 1 ]
# mathf = [ x + (x-1)*x*c for c in coeffs ]

### curver
# coeffs = [ 0, 0.25, 0.5, 0.75, 1 ]
# mathf = [ x + (x-1)*x*(1-2*x)*(c*2-1)*4 for c in coeffs ] # dafuq?
# mathf = [ x + (x-1)*x*(c*2-1) for c in coeffs ]
# mathf = [ x + (x-1)*x*(2-x)*(c*2-1) for c in coeffs ]

### interpolator
# mathf = [ x - (c*2)*(x-1)*x*(1-2*x) for c in coeffs ]

### hill
# coeffs = [ 0, 0.25, 0.5, 0.75, 1 ]
# mathf = [ (5*c)*(1 - 1/(1+x-x*x)) for c in coeffs ]
# mathf = [ 1.0 - (5*c)*(1 - 1/(1+x-x*x)) for c in coeffs ]

### bell
# coeffs = [ 0, 0.4, 0.65, 0.9, 0.99 ]
# mathf = [   -((c*x-0.75) + (0.25-c*x)) / (1.0 + 2*c*abs(x-0.5)) for c in coeffs ]
# mathf = [ (1.0/(1.0 + c/(1.0-c)*(x-0.5)*(x-0.5)))**4 for c in coeffs ]

### halfbell
# coeffs = [ 0.01, 0.03, 0.15, 0.27, 0.65 ]
# mathf = [ (1.0/(1.0 + (1-c)/c*(1-x)*(1-x)))**2 for c in coeffs ]
# mathf = [ (1.0/(1.0 + (1-c)/c*(1-x)*(1-x)))**4 for c in coeffs ]

# mathf = [ (1.0/(1.0 + (1-math.sqrt(c))/math.sqrt(c)*(1-x)*(1-x)))**2 for c in coeffs ]

mathf = [ (c*(1.0+12.0*x))/(1.0 + np.abs(c)*(1.0 + 12.0*x)) * 1.5 + 0.5 for c in coeffs ]

def funcprinter(funcset, coeffs=[]):
  COLS = 90
  ROWS = 16+1
  fcount = len(funcset)
  matrix = [ [ [0 for c in range(COLS)] for r in range(ROWS) ] for f in range(fcount) ]
  for fidx in range(fcount):
    for i in range(len(funcset[fidx])):
      c = int(i/float(len(funcset[fidx]))*(COLS))
      if c >= COLS:
        continue
      r = int(round(funcset[fidx][i] * (ROWS-1)))
      if r < 0 or r >= ROWS:
        continue
      matrix[fidx][r][c] += 1

  SYMBOL = [ '*', 'o', '+', 'w', 'x' ]

  ss = []
  # if coeffs is not []:
  #   sC = '///' + ' '*8
  #   for c in range(fcount):
  #     sC += SYMBOL[c] + ' '
  #     sC += ("=%0.2f" % coeffs[c])
  #     sC += '    '
  #   ss.append(sC)

  cc = [ '' ] * ROWS
  if coeffs is not []:
    for c in range(fcount):
      cc[int(ROWS/4 + c*2)] = '      ' + SYMBOL[c] + ' ' + ("=%0.2f" % coeffs[c])

  s0 = ' '*2 + '0 ' + 'T' + 'T'*(COLS) + ' 1'
  ss.append(s0)
  # GRIDROWS = [ int(0.25*ROWS), int(0.5*ROWS), int(0.75*ROWS) ]
  GRIDROWS = []
  used = [ False ]*fcount
  for r in range(ROWS):
    # sp = ' '
    sR = ' '*2 + (' ' if r<ROWS-1 else '1') + ' ' + '|'
    fout = -1
    for c in range(COLS):
      sp = '-' if c % 2 == 0 and r in GRIDROWS else ' '
      f = -1
      for fidx in range(fcount):
        if matrix[fidx][r][c] > 0:
          f = fidx
      sR += sp if f == -1 else SYMBOL[f]
      if c == COLS-1 and fout == -1:
        fout = f

    # if coeffs is not [] and fout != -1:
    #   if not used[fout]:
    #     lv = funcset[fout][len(funcset[fidx]) - 1]
    #     sR += '  '
    #     sR += ("%0.2f" % lv)
    #     used[fout] = True
    sR += cc[r]
    ss.append(sR)

  result = "///" + "\n///".join(ss[::-1])
  return result

print(funcprinter(mathf, coeffs))

color = [ 'r.', 'g.', 'b.', 'y.', 'k.' ]
for i in range(len(mathf)):
  plt.plot(x, mathf[i] , color[i])
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x)$')
plt.grid(1)
plt.ylim([0, 1.2])
plt.show()


