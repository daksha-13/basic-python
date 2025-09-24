import numpy as np
import pandas as pd
from statistics import mode
data={"value":[1,7,9,3,6,4,5,4,2]}
df=pd.dataframe(data)
varience_value=np.var(df["value"])
print('Varience':,varience_value)
standard_deviation_value=np.std(df["value"])
print('Standard_deviation':=std_value)
