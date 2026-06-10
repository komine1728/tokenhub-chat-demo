"""
TokenHub API 调用示例
支持流式输出、多轮对话、多模型切换

使用方法：
    pip install openai
    python tokenhub_examples.py
"""

from openai import OpenAI

# ===== 配置 =====
API_BASE = "https://www.loyap-innovation.com/v1"
API_KEY = "你的TokenHubKey"  # ← 替换成你的 Key

client = OpenAI(base_url=API_BASE, api_key=API_KEY)


def example_basic():
    """基础对话"""
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": "用Python写一个冒泡排序"}]
    )
    print("=== 基础对话 ===")
    print(response.choices[0].message.content)
    print()


def example_stream():
    """流式输出（打字机效果）"""
    print("=== 流式输出 ===")
    stream = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": "讲一个程序员笑话"}],
        stream=True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="")
    print("\n")


def example_multi_turn():
    """多轮对话"""
    print("=== 多轮对话 ===")
    messages = [
        {"role": "system", "content": "你是一个Python导师"},
        {"role": "user", "content": "什么是装饰器？"},
    ]
    
    # 第一轮
    resp = client.chat.completions.create(model="deepseek-chat", messages=messages)
    assistant_reply = resp.choices[0].message.content
    print(f"Q: {messages[-1]['content']}")
    print(f"A: {assistant_reply[:100]}...\n")
    
    # 继续对话
    messages.append({"role": "assistant", "content": assistant_reply})
    messages.append({"role": "user", "content": "给一个实际例子"})
    
    resp = client.chat.completions.create(model="deepseek-chat", messages=messages)
    print(f"Q: {messages[-1]['content']}")
    print(f"A: {resp.choices[0].message.content[:100]}...\n")


def example_switch_model():
    """切换不同模型"""
    models = [
        ("deepseek-chat", "DeepSeek V3"),
        ("qwen-plus", "通义千问 Plus"),
        ("glm-4-flash", "智谱 GLM-4 Flash"),
    ]
    
    print("=== 模型切换对比 ===")
    question = "用一句话解释量子计算"
    
    for model_id, model_name in models:
        try:
            resp = client.chat.completions.create(
                model=model_id,
                messages=[{"role": "user", "content": question}],
                max_tokens=100
            )
            print(f"[{model_name}] {resp.choices[0].message.content}")
            print()
        except Exception as e:
            print(f"[{model_name}] 错误: {e}")


if __name__ == "__main__":
    print(f"TokenHub API Demo (base_url={API_BASE})")
    print("=" * 40)
    example_basic()
    example_stream()
    example_multi_turn()
    example_switch_model()
