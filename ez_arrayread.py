import array as arr

f = open("nenorm.dat")

dimms = (1, 1, 9, 384, 3)
total = reduce(lambda x,y: x*y, dimms)

means = []
while True:
    try:
        data = arr.array('f')
        data.read(f, total) #readfrom(f, total)
        means.append(reduce(lambda x,y: x+y/2, data))
        # print means[-1]
    except EOFError:
        break

print total, 'floats; ', len(means), 'records.'
print means
f.close()




