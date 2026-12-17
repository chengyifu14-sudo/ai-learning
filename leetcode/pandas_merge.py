# import pandas as pd

# # 表 1：股票基本信息
# info = pd.DataFrame({
#     "code":   ["A001", "A002", "A003"],
#     "name":   ["银行股", "科技股", "消费股"],
#     "sector": ["金融", "科技", "消费"]
# })

# # 表 2：今天的价格
# price = pd.DataFrame({
#     "code":  ["A001", "A002", "A004"],
#     "close": [10.5, 52.3, 8.8]
# })

# result = pd.merge(info, price, on="code")
# result2=pd.merge(info,price,on="code",how="left")
# result3=pd.merge(info,price,on="code",how="right")
# result4=pd.merge(info,price,on="code",how="outer")
# print(result)
# print(result2)
# print(result3)
# print(result4)
import pandas as pd
students = pd.DataFrame({
    "id":   [1, 2, 3, 4],
    "name": ["小明", "小红", "小刚", "小美"]
})
scores = pd.DataFrame({
    "id":    [1, 2, 4, 5],
    "score": [85, 90, 70, 60]
})
result=pd.merge(students,scores,on="id",how="left")
df=pd.DataFrame(result)
df["score"]=df["score"].fillna(0)
print (result)
print(df)