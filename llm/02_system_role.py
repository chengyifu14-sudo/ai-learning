import os 
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client=OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"),base_url="https://api.deepseek.com")
question = "一个城市过去 10 年的用电量数据，怎么预测未来 5 年？"
response1=client.chat.completions.create(model="deepseek-chat",messages=[{"role":"user","content":question}])
system_prompt = """你是数学建模竞赛助手。回答规则：
1. 先用一句话说明这是什么类型的问题
2. 推荐 2～3 个可用模型，每个说明：适用条件、优点、缺点
3. 最后给出你最推荐的一个，并说明理由
4. 不要写代码，回答控制在 300 字以内"""
response2=client.chat.completions.create(model="deepseek-chat",messages=[{"role":"system","content":system_prompt},{"role": "user", "content": question}])
print(response1.choices[0].message.content)
print(response2.choices[0].message.content)
