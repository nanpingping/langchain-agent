from openai import OpenAI

# 1. 获取client对象
client = OpenAI(
    base_url="http://localhost:11434/v1",
)


# 2. 调用模型
messages =[{"role": "system", "content": "你是一个AI智能管家"},
           {"role": "user", "content": "小明有两条宠物狗"},
           {"role": "assistant", "content": "好的"},
           {"role": "user", "content": "小明有两只宠物猫"},
           {"role": "assistant", "content": "好的"},
           {"role": "user", "content": "总共有多少宠物？"}]
response = client.chat.completions.create(
    model="qwen:7b",
    messages= messages,
    stream=True  #开启流式输出
)

# 3. 处理结果
# print(response.choices[0].message.content)
for chunk in response:
    print(chunk.choices[0].delta.content,
        end="",    #每段直接用空格分隔
        flush=True  #立刻刷新缓冲区
    )