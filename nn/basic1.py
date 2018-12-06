import pandas as pd
from IPython.display import display
data = { 'Name': ["John", "AnnA", "Peter", "Linda"],
       'Location' : ["Moskow", "Saratov", "Mytyshy", "Omsk"],
       'Age': [24, 25, 26, 13]
       }

data_pandas = pd.DataFrame(data)
display(data_pandas)


from sklearn.datasets import load_iris

IDS = load_iris()
display(IDS)