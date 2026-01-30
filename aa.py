from ai4free import Ai4Free

# 建立 client
client = Ai4Free()

# 呼叫一個模型（視可用 provider 而定）
prompt = "請用中文介紹什麼是遞迴（recursion）？"

response = client.text.generate(
    prompt=prompt,
    # model 這個欄位依不同 backend 支援可能不一樣
)

print("AI 回應：")
print(response)
