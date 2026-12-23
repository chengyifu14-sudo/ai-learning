import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client=OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"),base_url="https://api.deepseek.com")
question = """模型假设：
1. 假设未来 5 年城市人口不变。
2. 假设用电量只和温度有关。
模型结果：
用灰色预测模型 GM(1,1) 得到 2027 年用电量为 520 亿千瓦时，
误差为 2.1%，精度很高。
结论：
2027 年用电量预计为 502 亿千瓦时，误差约 3%，说明模型非常准确。"""
system_prompt= """你是数学建模比赛的资深评委，评审过上百篇论文。

你的任务是：检查用户发来的论文段落，找出其中的问题。

请重点检查这 3 个方面：
1. 数字是否前后一致（同一个量在不同地方的数值是否相同）
2. 模型假设是否符合现实（有没有过于理想化、忽略重要因素）
3. 结论有没有夸大（证据是否足以支撑结论）

每个问题按这个格式列出：
- 位置：问题出现在哪一部分
- 问题：具体是什么问题
- 修改建议：应该怎么改

最后给出总评分（1～10 分），并用一句话说明理由。

要求：
- 不超过 400 字
- 不要重写全文
- 只指出确实存在的问题，不要编造"""""
response=client.chat.completions.create(model="deepseek-chat",messages=[
                                         {"role":"system","content":system_prompt},{"role":"user","content":question}])
print(response.choices[0].message.content)