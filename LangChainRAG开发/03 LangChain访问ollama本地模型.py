# langchain_ollama
from langchain_ollama import OllamaLLM

OllamaLLM = OllamaLLM(model="qwen:7b")

res = OllamaLLM.invoke(input="你是谁能做什么？")

print(res)