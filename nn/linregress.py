from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

SAMPLES = 260

Y = np.random.gamma(1, size=SAMPLES)
Y = np.array([Y[i]+i*0.01 for i in xrange(0, len(Y))])
X = np.arange(0, SAMPLES)

lr = LinearRegression().fit(X.reshape(-1,1), Y.reshape(-1,1))
# print lr.coef_, lr.intercept_
print 'oshibka kvadratichnaya:', lr.score(X.reshape(-1,1), Y.reshape(-1,1))
Yl = [lr.coef_[0][0]*x + lr.intercept_[0] for x in X]

# print len(X), Yl
plt.plot(X, Y, "ro")
plt.plot(X, Yl, "b")
plt.show()
