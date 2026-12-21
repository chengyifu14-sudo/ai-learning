# 第一次调用大模型 API（DeepSeek）
# 结构：读 Key → 造客户端 → 发消息 → 取回答
#   load_dotenv()：读取 .env
#   os.getenv("名字")：取出 Key，名字要和 .env 里一致
#   OpenAI(api_key=..., base_url=...)：用 OpenAI 的方式，打给 DeepSeek
#   messages：列表里放字典，role 有 system / user / assistant
#   response.choices[0].message.content：一层层取出回答
#
# 我犯过的错：
#   1. .env 写了 Key 但没保存（文件是空的）→ Missing credentials
#   2. deepseek_chat → 应该是 deepseek-chat（短横线）
#   3. message → messages，choice → choices（都有 s）
import os 
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key=os.getenv("DEEPSEEK_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://api.deepseek.com")
response=client.chat.completions.create(model="deepseek-chat",messages=[{"role":"user","content":"如何判断反常积分一致收敛"}])
print(response.choices[0].message.content)