from sklearn.neural_network import MLPRegressor
from sklearn.datasets import make_moons
import matplotlib.pyplot as plt
import numpy as np


srcXT, srcYT = make_moons(n_samples=100, noise=0.25, random_state=3)
# xt = [a[0] for a in srcXT]
# yt = [a[1] for a in srcXT]
xt = np.linspace(-2.0, 2.0, 100)
yt = np.sin(xt*10)/(xt*10) #*np.sin(xt*20)
xt = np.array(sorted(xt)).reshape(-1,1)

x = np.array(np.linspace(-1.0, 2.0, 60)).reshape(-1,1)
algclrs = [ ('lbfgs', 'r'),
            ('adam', 'yx'),
            # ('sgd', 'bx'),
          ]
activations = [ "relu", "tanh", "logistic" ]
rc = 1
for rnd in xrange(1,3):
    for ac in xrange(0, len(activations)):
        plt.subplot(2, len(activations), rc)
        rc += 1
        plt.plot(xt, yt, 'black')
        for algo in algclrs:
            mlp = MLPRegressor(hidden_layer_sizes=(60,60,60,60,20), activation=activations[ac], solver=algo[0], alpha=0.00001, batch_size='auto',
                               learning_rate="adaptive",
                               # learning_rate="constant", learning_rate_init=0.001,
                               # learning_rate="invscaling", learning_rate_init=0.001, power_t=0.5,
                               max_iter=rnd*5000, shuffle=False,
                               random_state=rnd*10, tol=1e-7, verbose=False, warm_start=False, momentum=0.9,
                               nesterovs_momentum=True, early_stopping=False, validation_fraction=0.1, beta_1=0.9, beta_2=0.999,
                               epsilon=1e-8, n_iter_no_change=10).fit(xt, yt)
            y = mlp.predict(x)
            plt.plot(x, y, algo[1])

plt.show()
