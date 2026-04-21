# langchain_community
from langchain_community.llms import Tongyi

# 调用通义千问
llm = Tongyi(model_name="qwen-turbo")
result = llm.invoke("简单的介绍一下通义千问大模型")

print(result)