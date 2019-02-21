step = 0

def mysqrt(V, lo, hi):
  v2 = int((lo + hi + 1)/2)
  if V == v2**2 or lo == hi:
    return v2

  global step
  print step, " step, v = ", v2, "; lohi: ", lo, hi
  if (step > 20):
    return 0
  step += 1

  return mysqrt(V, lo, v2-1) if V < v2**2 else mysqrt(V, v2, hi)

def msqrt(V):
  return mysqrt(V, 1, V-1)

ms = msqrt(333)
print ms, ms**2