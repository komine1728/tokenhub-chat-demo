# TokenHub Chat Demo 🤖

一个开箱即用的 AI 聊天网页，支持 **DeepSeek、通义千问、智谱 GLM、豆包、文心一言** 等国产大模型。

**一行代码切换模型，无需翻墙，无需自己搭建中转站。**

## 🌐 官网
👉 [https://www.loyap-innovation.com](https://www.loyap-innovation.com)

## ✨ 功能
- 🎨 简洁美观的聊天界面（仿 ChatGPT）
- 🔄 支持多模型切换：DeepSeek、通义千问、智谱 GLM
- 📝 Markdown 渲染回复
- 💬 流式输出（打字机效果）
- 🌐 纯前端，可部署到 GitHub Pages / Vercel / 任意静态托管

## 🚀 快速开始

### 1. 获取 API Key
👉 **[注册 TokenHub](https://www.loyap-innovation.com)** ← 免费注册，获取你的 API Key

¥9.9 起，国产大模型一站式接入。

### 2. 配置
打开 `index.html`，找到这一行填上你的 Key：
```js
const API_KEY = '你的TokenHub API Key';
```

### 3. 打开页面
直接在浏览器打开 `index.html`，或者托管到任意静态服务。

## 💻 代码接入示例

### Python
```python
from openai import OpenAI
client = OpenAI(
    base_url="https://www.loyap-innovation.com/v1",
    api_key="你的TokenHubKey"
)
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "你好！"}]
)
print(response.choices[0].message.content)
```

### Node.js
```javascript
import OpenAI from 'openai';
const client = new OpenAI({
    baseURL: 'https://www.loyap-innovation.com/v1',
    apiKey: '你的TokenHubKey'
});
const response = await client.chat.completions.create({
    model: 'deepseek-chat',
    messages: [{ role: 'user', content: '你好！' }]
});
console.log(response.choices[0].message.content);
```

### cURL
```bash
curl https://www.loyap-innovation.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer 你的TokenHubKey" \
  -d '{"model":"deepseek-chat","messages":[{"role":"user","content":"你好"}]}'
```

## 💰 套餐价格
| 套餐 | 价格 | 配额 | 适用 |
|------|------|------|------|
| 月卡 | ¥9.9 | 990,000 | 轻度体验 |
| 季卡 | ¥29 | 2,900,000 | 日常开发 |
| 年卡 | ¥99 | 9,900,000 | 性价比最高 |
| 永久 | ¥499 | 49,900,000 | 重度用户 |

## 🧩 支持模型（部分）
- DeepSeek V3 / R1 — 性价比之王，¥1/百万tokens
- 豆包 Pro 1.5 / Seed 2.0 — 256K上下文
- 通义千问 Turbo / Plus / Max
- 文心 ERNIE 4.0 / 4.5 — 200K上下文
- 智谱 GLM-4 / GLM-4-Plus
- 讯飞星火 / 腾讯混元 / 阶跃星辰
- GPT-4o / GPT-4o-mini — 免翻墙
- Claude 3.7 Sonnet / Gemini 2.5 Pro — 免翻墙
- 以及 200+ 模型

## 🔧 技术细节
| 项目 | 说明 |
|------|------|
| API 地址 | `https://www.loyap-innovation.com/v1/` |
| 接口格式 | OpenAI 兼容，SDK 通用 |
| 上游通道 | 16家厂商直连 |
| 鉴权方式 | Bearer Token |
| 流式响应 | SSE (Server-Sent Events) |

## 📦 部署建议
| 平台 | 步骤 |
|------|------|
| **GitHub Pages** | 上传到仓库 → Settings → Pages → 选择 main 分支 |
| **Vercel** | 直接拖拽文件夹到 vercel.com |
| **本地** | 浏览器直接打开 index.html |

## 📄 License
MIT

---

> 💡 **不想自己配 Key？** [www.loyap-innovation.com](https://www.loyap-innovation.com) 注册即用，¥9.9 起，微信/PayPal支付。
