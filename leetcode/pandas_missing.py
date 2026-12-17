#import pandas as pd
#import numpy as np
#df=pd.DataFrame({"name":  ["小明", "小红", "小刚", "小美"],
#    "age":   [20, np.nan, 22, np.nan],
 #   "score": [85, 90, np.nan, 70]})
#print(df)
#print(df.isnull().sum())
#df2=df.dropna()
#print(df2)
#df["age"]=df["age"].fillna(df["age"].mean())
#print(df)


# Pandas 缺失值处理
# 找：df.isnull().sum()   → 每列几个空
# 删：df.dropna()          → 删掉有空的行，不改原表
# 填：df[列].fillna(值)     → 常用平均值 df[列].mean()
# 注意：dropna/fillna 都返回新表，要用 = 存起来
import numpy as np
import pandas as pd
df = pd.DataFrame({
    "product": ["苹果", "香蕉", "橙子", "葡萄", "西瓜"],
    "price":   [5, np.nan, 4, 12, np.nan],
    "sales":   [100, 80, np.nan, 60, 50]
})
print(df.isnull().sum())
print(df.dropna())
df["price"]=df["price"].fillna(df["price"].mean())
print(df)