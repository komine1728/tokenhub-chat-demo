# TokenHub Chat Demo 🤖

一个开箱即用的 AI 聊天网页，支持 DeepSeek、通义千问、智谱 GLM 等国产大模型。

**一行代码切换模型，无需自己搭建中转站。**

## ✨ 功能

- 🎨 简洁美观的聊天界面（仿 ChatGPT）
- 🔄 支持多模型切换：DeepSeek、通义千问、智谱 GLM
- 📝 Markdown 渲染回复
- 💬 流式输出（打字机效果）
- 🌐 纯前端，可部署到 GitHub Pages / Vercel / 任意静态托管

## 🚀 快速开始

### 1. 获取 API Key

👉 **[注册 TokenHub](https://loyap-innovation.com)** ← 获取你的 API Key

¥29 起，国产大模型一站式接入。

### 2. 配置

打开 `index.html`，找到这一行填上你的 Key：

```js
const API_KEY = '你的TokenHub API Key';
```

### 3. 打开页面

直接在浏览器打开 `index.html`，或者托管到任意静态服务。

## 🔧 技术细节

| 项目 | 说明 |
|------|------|
| API 地址 | `https://loyap-innovation.com/v1/` |
| 接口格式 | OpenAI 兼容，SDK 通用 |
| 上游通道 | DeepSeek + 阿里云DashScope(238模型) + 智谱GLM |
| 鉴权方式 | Bearer Token |
| 流式响应 | SSE (Server-Sent Events) |

## 🧩 支持的模型

在代码中找到 `models` 数组，可随时增删：

```js
const models = [
    'deepseek-chat',
    'qwen-turbo', 'qwen-plus', 'qwen-max',
    'glm-4-flash', 'glm-5'
];
```

想加其他模型？[在 TokenHub 查看完整列表](https://loyap-innovation.com)

## 📦 部署建议

| 平台 | 步骤 |
|------|------|
| **GitHub Pages** | 上传到仓库 → Settings → Pages → 选择 main 分支 |
| **Vercel** | 直接拖拽文件夹到 vercel.com |
| **本地** | 浏览器直接打开 index.html |

## 📄 License

MIT

---

> 💡 **不想自己搞 Key？** [loyap-innovation.com](https://loyap-innovation.com) 注册即用，国产大模型 ¥29 起。
