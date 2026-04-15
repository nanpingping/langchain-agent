from openai import OpenAI

# 1. 获取client对象
client = OpenAI(
    base_url="http://localhost:11434/v1",
)

# 2. 调用模型
messages =[{"role": "system", "content": "你是一个Python编程专家"},
           {"role": "assistant", "content": "好的，我是Python编程专家，你要问什么？"},
           {"role": "user", "content": "使用python代码输出1-10的数字"}]
response = client.chat.completions.create(
    model="qwen:7b",
    messages= messages
)

# 3. 处理结果
print(response.choices[0].message.content)