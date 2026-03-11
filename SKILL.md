---
name: serper-skill
description: >-
  Google Search via Serper.dev API. Search web pages, news, images, videos, and places using Google's search results. 
  For factual information, research, and professional use only. Do NOT use for entertainment queries.
homepage: https://serper.dev
metadata:
  clawdbot:
    requires:
      env: ["SERPER_API_KEY"]
    primaryEnv: "SERPER_API_KEY"
    files: ["scripts/*"]
env:
  - SERPER_API_KEY
requirements:
  env_vars:
    - SERPER_API_KEY
credentials:
  primary: SERPER_API_KEY
  scope: read-only
  endpoint: https://google.serper.dev
auto_invoke: false
examples:
  - "搜索最新的人工智能研究论文"
  - "查找特斯拉2025年Q1财报数据"
  - "搜索北京周边适合徒步的地点"
  - "查找最近关于量子计算的新闻"
  - "搜索Python asyncio最佳实践"
---

# Serper 搜索技能

基于 Serper.dev API 的 Google 搜索技能，提供高质量的网页、新闻、图片、视频、地点搜索结果。

## 🎯 适用场景
✅ **推荐使用**：
- 专业信息查询和研究
- 事实性内容验证
- 最新新闻和行业动态获取
- 技术文档和教程搜索
- 地理位置和地点信息查询
- 学术论文和研究资料查找

❌ **禁止使用**：
- 娱乐八卦、明星绯闻查询
- 游戏、影视、小说等娱乐内容搜索
- 无意义的测试查询
- 违反法律法规的内容搜索

## 🔧 配置要求
需要设置环境变量：
- `SERPER_API_KEY` - 从 https://serper.dev 获取 API Key

## 📖 使用方法

### 基本搜索（网页）
```bash
python scripts/serper_search.py "搜索关键词"
```

### 指定搜索类型
```bash
# 新闻搜索
python scripts/serper_search.py "人工智能最新进展" --type news

# 图片搜索
python scripts/serper_search.py "北京故宫雪景" --type images

# 视频搜索
python scripts/serper_search.py "Python异步编程教程" --type videos

# 地点搜索
python scripts/serper_search.py "上海好吃的火锅店" --type places
```

### 高级参数
```bash
# 指定返回结果数量（最多100条）
python scripts/serper_search.py "量子计算最新突破" --num 20

# 指定地区和语言
python scripts/serper_search.py "北京天气" --gl cn --hl zh-CN

# 输出原始JSON
python scripts/serper_search.py "OpenClaw 教程" --json
```

## 📊 返回结果格式
默认返回格式化的易读结果：
```
🔍 搜索结果：Python异步编程最佳实践

1. **Async IO in Python: A Complete Walkthrough – Real Python**
🔗 https://realpython.com/async-io-python/
📝 This tutorial will give you a firm grasp of Python's approach to async IO, ...

2. **Asyncio Best Practices – FastAPI**
🔗 https://fastapi.tiangolo.com/async/
📝 Learn about async/await in Python, and how to use it with FastAPI, ...
```

## 🛡️ 安全说明
- 仅访问 https://google.serper.dev 官方 API 端点
- API Key 不会被记录或上传到第三方服务器
- 搜索请求内容严格遵守 Serper.dev 服务条款
- 不存储任何搜索记录和结果数据

## 🔄 错误处理
- 如果返回 `API key 无效`：检查 `SERPER_API_KEY` 环境变量是否正确
- 如果返回 `配额不足`：请前往 Serper.dev 控制台查看使用情况
- 如果返回 `请求失败`：检查网络连接是否正常
