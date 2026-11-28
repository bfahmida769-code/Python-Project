import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.DataFrame(
    {
        'Name':['Fahmida','Rahim','Karim','Mim'],
        'Marks':[85,90,70,95]
    }
)
print("Average with numpy: ",np.mean(df['Marks']))

plt.bar(df['Name'],df['Marks'])
plt.title("Marks Chart")
plt.savefig("chart.png")
