import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pyecharts.charts import Sankey
from pyecharts import options as opts

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
import warnings
warnings.filterwarnings('ignore')

source=pd.read_csv(r'')
source.head()

any(source.duplicated(subset=['Customer']))

source.apply(lambda x: sum(x.isnull())/len(x), axis=0)

#下四分位数
Q1=source.Income.quantile(q=0.25)
#上四分位数
Q3=source.Income.quantile(q=0.75)
#分位差
IQR=Q3-Q1

print('是否超过上限判断:',any(source.Income>Q3+1.5*IQR))
print('是否超过下限判断:',any(source.Income<Q1-1.5*IQR))

