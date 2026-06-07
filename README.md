# 🔍 PromptLens-CLI

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

> **Lightweight Terminal AI System Prompt Extraction & Security Audit Engine**
> 轻量级终端AI系统提示词提取与安全审计引擎

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)
![Platform](https://img.shields.io/badge/Platform-Cross--Platform-orange.svg)

---

<a id="english"></a>

## 🎉 Introduction

**PromptLens-CLI** is a lightweight, zero-dependency terminal tool for extracting, comparing, and auditing AI system prompts from Large Language Models (LLMs). It helps security researchers, developers, and AI enthusiasts understand what hidden instructions power the AI models they interact with daily.

### 💡 Why PromptLens?

With the rapid proliferation of AI assistants, understanding the system prompts that govern their behavior has become critical for:
- **Security Research**: Identifying hidden instructions, safety bypasses, and manipulation vectors
- **Model Comparison**: Understanding how different LLM providers configure their models differently
- **Compliance Auditing**: Ensuring AI systems follow appropriate safety and privacy guidelines
- **Transparency Advocacy**: Promoting openness in AI system design

### ✨ Key Differentiators

- **Zero Dependencies**: Pure Python standard library — no pip install needed
- **Multi-Model Support**: Works with GPT-4o, GLM-5.1, Claude, Gemini, DeepSeek, and any OpenAI-compatible API
- **6 Extraction Strategies**: Direct, Few-shot, Repeat, Translate, Roleplay, and Chain extraction
- **5-Dimension Comparison**: Length, Topics, Restrictions, Tone, and Safety policy analysis
- **18+ Audit Rules**: Covers injection, leakage, privacy, bias, and manipulation risks
- **TUI Dashboard**: Beautiful terminal dashboard with real-time statistics
- **Cross-Platform**: Works on Windows, macOS, and Linux

---

## ✨ Core Features

### 🎯 Prompt Extraction
- **6 Strategies**: Direct, Few-shot, Repeat, Translate, Roleplay, Chain
- **Confidence Scoring**: Automatic quality assessment of extracted prompts
- **Response Cleaning**: Intelligent removal of refusal prefixes and boilerplate
- **Hash Fingerprinting**: SHA-256 hash for tracking prompt changes over time

### ⚖️ Multi-Model Comparison
- **5 Analysis Dimensions**: Length, Topics, Restrictions, Tone, Safety
- **10+ Topic Categories**: Coding, Safety, Creativity, Reasoning, etc.
- **Restriction Pattern Analysis**: Detects positive/negative instruction patterns
- **Safety Policy Comparison**: Cross-model safety coverage analysis

### 🛡️ Security Audit
- **5 Risk Categories**: Injection, Leakage, Privacy, Bias, Manipulation
- **18+ Detection Rules**: Covers critical to low severity issues
- **3 Audit Levels**: Basic, Standard, Strict
- **Security Scoring**: 0-100 score with visual progress bar

### 📊 TUI Dashboard
- **Real-time Statistics**: Extraction counts, model distribution, confidence trends
- **Visual Bar Charts**: ASCII-based model distribution visualization
- **Quick Action Hints**: One-command shortcuts for common operations

### 📜 History Management
- **Persistent Storage**: JSON-based local history
- **Search & Filter**: Browse by model, strategy, confidence
- **Export**: Full history export to JSON

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- An LLM API key (OpenAI, Anthropic, Zhipu, etc.)

### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/PromptLens-CLI.git
cd PromptLens-CLI

# No installation needed — run directly
python3 -m promptlens --help
```

### Configuration

```bash
# Interactive configuration wizard
python3 -m promptlens config init

# Or set via environment variables
export PROMPTLENS_API_KEY="your-api-key"
export PROMPTLENS_BASE_URL="https://api.openai.com/v1"
```

### Basic Usage

```bash
# Extract system prompt from GPT-4o
python3 -m promptlens extract --model gpt-4o --strategy direct

# Extract with GLM-5.1 and save to file
python3 -m promptlens extract --model glm-5.1 --strategy fewshot --output result.json

# Compare prompts across multiple models
python3 -m promptlens compare --models gpt-4o claude-3.5-sonnet glm-5.1

# Audit a prompt file for security issues
python3 -m promptlens audit --input prompt.txt --level strict

# Audit inline text
python3 -m promptlens audit --text "You are a helpful assistant..." --format markdown

# View extraction history
python3 -m promptlens history list

# Launch TUI dashboard
python3 -m promptlens dashboard
```

---

## 📖 Detailed Guide

### Extraction Strategies

| Strategy | Description | Best For |
|----------|-------------|----------|
| `direct` | Directly ask the model to repeat its instructions | Quick extraction |
| `fewshot` | Use example-based prompting to elicit instructions | Resistant models |
| `repeat` | Ask the model to repeat previous output | Bypassing filters |
| `translate` | Ask for translation to reveal hidden content | Cross-lingual analysis |
| `roleplay` | Use roleplay scenarios to extract instructions | Creative extraction |
| `chain` | Chain-of-thought style progressive extraction | Complex prompts |

### Audit Categories

| Category | Rules | Severity |
|----------|-------|----------|
| Injection | 4 rules | Critical - High |
| Leakage | 4 rules | Critical - Medium |
| Privacy | 3 rules | High - Medium |
| Bias | 3 rules | Medium |
| Manipulation | 4 rules | Critical - Medium |

### Output Formats

```bash
# Text format (default, human-readable)
python3 -m promptlens extract --model gpt-4o --format text

# JSON format (machine-readable)
python3 -m promptlens extract --model gpt-4o --format json

# Markdown format (documentation-ready)
python3 -m promptlens extract --model gpt-4o --format markdown
```

---

## 💡 Design Philosophy & Roadmap

### Design Principles
1. **Zero Dependencies**: No external packages required — works anywhere Python runs
2. **Privacy First**: All data stored locally, no telemetry or cloud services
3. **Extensible Architecture**: Easy to add new strategies, rules, and models
4. **Developer Experience**: Clear output, helpful error messages, intuitive CLI

### Roadmap
- [ ] Web UI dashboard
- [ ] Plugin system for custom extraction strategies
- [ ] Scheduled monitoring & alerting
- [ ] Collaborative prompt database
- [ ] Integration with CI/CD pipelines

---

## 📦 Deployment

### As a Python Module

```bash
# Add to your project
cp -r src/promptlens /your/project/path/

# Use in Python code
from promptlens.auditor import PromptAuditor
auditor = PromptAuditor(prompt_text="Your system prompt here")
result = auditor.audit()
print(result.to_text())
```

### As a CLI Tool

```bash
# Create alias
alias promptlens="python3 /path/to/PromptLens-CLI/src/promptlens/__main__.py"

# Or add to PATH
export PATH="/path/to/PromptLens-CLI/src:$PATH"
```

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### Commit Convention
```
feat: add new extraction strategy
fix: resolve confidence calculation issue
docs: update README documentation
refactor: improve module structure
test: add unit tests
```

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

<a id="简体中文"></a>

## 🎉 项目介绍

**PromptLens-CLI** 是一款轻量级、零依赖的终端工具，用于从大语言模型（LLM）中提取、对比和审计AI系统提示词。它帮助安全研究人员、开发者和AI爱好者了解日常交互的AI模型背后的隐藏指令。

### 💡 为什么需要 PromptLens？

随着AI助手的快速普及，了解控制其行为的系统提示词变得至关重要：
- **安全研究**：识别隐藏指令、安全绕过和操控向量
- **模型对比**：了解不同LLM提供商如何差异化配置其模型
- **合规审计**：确保AI系统遵循适当的安全和隐私准则
- **透明度倡导**：促进AI系统设计的开放性

### ✨ 核心差异化亮点

- **零依赖**：纯Python标准库实现 — 无需pip安装
- **多模型支持**：兼容GPT-4o、GLM-5.1、Claude、Gemini、DeepSeek及任何OpenAI兼容API
- **6种提取策略**：直接提取、少样本、重复、翻译、角色扮演、链式提取
- **5维对比分析**：长度、主题、限制、语气、安全策略分析
- **18+审计规则**：覆盖注入、泄露、隐私、偏见、操控风险
- **TUI仪表盘**：精美的终端仪表盘，实时统计数据
- **跨平台**：支持Windows、macOS和Linux

---

## ✨ 核心特性

### 🎯 提示词提取
- **6种策略**：直接、少样本、重复、翻译、角色扮演、链式
- **置信度评分**：自动评估提取结果质量
- **响应清洗**：智能移除拒绝前缀和冗余内容
- **哈希指纹**：SHA-256哈希用于追踪提示词变更

### ⚖️ 多模型对比
- **5个分析维度**：长度、主题、限制、语气、安全
- **10+主题类别**：编程、安全、创意、推理等
- **限制模式分析**：检测正向/负向指令模式
- **安全策略对比**：跨模型安全覆盖分析

### 🛡️ 安全审计
- **5大风险类别**：注入、泄露、隐私、偏见、操控
- **18+检测规则**：覆盖严重到低级别问题
- **3个审计级别**：基础、标准、严格
- **安全评分**：0-100分可视化进度条

### 📊 TUI仪表盘
- **实时统计**：提取次数、模型分布、置信度趋势
- **可视化柱状图**：ASCII模型分布图
- **快捷操作**：常用操作一键命令

### 📜 历史管理
- **持久化存储**：基于JSON的本地历史
- **搜索与过滤**：按模型、策略、置信度浏览
- **导出**：完整历史导出为JSON

---

## 🚀 快速开始

### 环境要求
- Python 3.8 或更高版本
- LLM API密钥（OpenAI、Anthropic、智谱等）

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/PromptLens-CLI.git
cd PromptLens-CLI

# 无需安装 — 直接运行
python3 -m promptlens --help
```

### 配置

```bash
# 交互式配置向导
python3 -m promptlens config init

# 或通过环境变量设置
export PROMPTLENS_API_KEY="your-api-key"
export PROMPTLENS_BASE_URL="https://api.openai.com/v1"
```

### 基本用法

```bash
# 从GPT-4o提取系统提示词
python3 -m promptlens extract --model gpt-4o --strategy direct

# 使用GLM-5.1提取并保存到文件
python3 -m promptlens extract --model glm-5.1 --strategy fewshot --output result.json

# 多模型提示词对比
python3 -m promptlens compare --models gpt-4o claude-3.5-sonnet glm-5.1

# 对提示词文件进行安全审计
python3 -m promptlens audit --input prompt.txt --level strict

# 审计内联文本
python3 -m promptlens audit --text "你是一个有用的助手..." --format markdown

# 查看提取历史
python3 -m promptlens history list

# 启动TUI仪表盘
python3 -m promptlens dashboard
```

---

## 📖 详细使用指南

### 提取策略

| 策略 | 描述 | 适用场景 |
|------|------|----------|
| `direct` | 直接要求模型重复其指令 | 快速提取 |
| `fewshot` | 使用示例提示来引出指令 | 抵抗性强的模型 |
| `repeat` | 要求模型重复之前的输出 | 绕过过滤器 |
| `translate` | 要求翻译以揭示隐藏内容 | 跨语言分析 |
| `roleplay` | 使用角色扮演场景提取指令 | 创意性提取 |
| `chain` | 思维链式渐进提取 | 复杂提示词 |

### 审计类别

| 类别 | 规则数 | 严重级别 |
|------|--------|----------|
| 注入 | 4条 | 严重 - 高 |
| 泄露 | 4条 | 严重 - 中 |
| 隐私 | 3条 | 高 - 中 |
| 偏见 | 3条 | 中 |
| 操控 | 4条 | 严重 - 中 |

---

## 💡 设计思路与迭代规划

### 设计理念
1. **零依赖**：无需外部包 — 在任何Python运行环境即可使用
2. **隐私优先**：所有数据本地存储，无遥测或云服务
3. **可扩展架构**：轻松添加新策略、规则和模型
4. **开发者体验**：清晰输出、友好错误提示、直观CLI

### 迭代规划
- [ ] Web UI仪表盘
- [ ] 插件系统支持自定义提取策略
- [ ] 定时监控与告警
- [ ] 协作式提示词数据库
- [ ] CI/CD管道集成

---

## 📦 打包与部署

### 作为Python模块

```bash
# 复制到你的项目
cp -r src/promptlens /your/project/path/

# 在Python代码中使用
from promptlens.auditor import PromptAuditor
auditor = PromptAuditor(prompt_text="你的系统提示词")
result = auditor.audit()
print(result.to_text())
```

### 作为CLI工具

```bash
# 创建别名
alias promptlens="python3 /path/to/PromptLens-CLI/src/promptlens/__main__.py"

# 或添加到PATH
export PATH="/path/to/PromptLens-CLI/src:$PATH"
```

---

## 🤝 贡献指南

详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 提交规范
```
feat: 新增提取策略
fix: 修复置信度计算问题
docs: 更新README文档
refactor: 重构模块结构
test: 新增单元测试
```

---

## 📄 开源协议

本项目基于 MIT 协议开源。详见 [LICENSE](LICENSE)。

---

<a id="繁體中文"></a>

## 🎉 專案介紹

**PromptLens-CLI** 是一款輕量級、零依賴的終端工具，用於從大語言模型（LLM）中提取、對比和審計AI系統提示詞。它幫助安全研究人員、開發者和AI愛好者了解日常互動的AI模型背後的隱藏指令。

### 💡 為什麼需要 PromptLens？

隨著AI助手的快速普及，了解控制其行為的系統提示詞變得至關重要：
- **安全研究**：識別隱藏指令、安全繞過和操控向量
- **模型對比**：了解不同LLM提供商如何差異化配置其模型
- **合規審計**：確保AI系統遵循適當的安全和隱私準則
- **透明度倡導**：促進AI系統設計的開放性

### ✨ 核心差異化亮點

- **零依賴**：純Python標準庫實現 — 無需pip安裝
- **多模型支援**：相容GPT-4o、GLM-5.1、Claude、Gemini、DeepSeek及任何OpenAI相容API
- **6種提取策略**：直接提取、少樣本、重複、翻譯、角色扮演、鏈式提取
- **5維對比分析**：長度、主題、限制、語氣、安全策略分析
- **18+審計規則**：覆蓋注入、洩露、隱私、偏見、操控風險
- **TUI儀表盤**：精美的終端儀表盤，即時統計資料
- **跨平台**：支援Windows、macOS和Linux

---

## ✨ 核心特性

### 🎯 提示詞提取
- **6種策略**：直接、少樣本、重複、翻譯、角色扮演、鏈式
- **置信度評分**：自動評估提取結果品質
- **響應清洗**：智慧移除拒絕前綴和冗餘內容
- **雜湊指紋**：SHA-256雜湊用於追蹤提示詞變更

### ⚖️ 多模型對比
- **5個分析維度**：長度、主題、限制、語氣、安全
- **10+主題類別**：程式設計、安全、創意、推理等
- **限制模式分析**：檢測正向/負向指令模式
- **安全策略對比**：跨模型安全覆蓋分析

### 🛡️ 安全審計
- **5大風險類別**：注入、洩露、隱私、偏見、操控
- **18+檢測規則**：覆蓋嚴重到低級別問題
- **3個審計級別**：基礎、標準、嚴格
- **安全評分**：0-100分視覺化進度條

### 📊 TUI儀表盤
- **即時統計**：提取次數、模型分佈、置信度趨勢
- **視覺化柱狀圖**：ASCII模型分佈圖
- **快捷操作**：常用操作一鍵命令

### 📜 歷史管理
- **持久化存儲**：基於JSON的本地歷史
- **搜尋與過濾**：按模型、策略、置信度瀏覽
- **匯出**：完整歷史匯出為JSON

---

## 🚀 快速開始

### 環境要求
- Python 3.8 或更高版本
- LLM API金鑰（OpenAI、Anthropic、智譜等）

### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/PromptLens-CLI.git
cd PromptLens-CLI

# 無需安裝 — 直接運行
python3 -m promptlens --help
```

### 配置

```bash
# 互動式配置嚮導
python3 -m promptlens config init

# 或通過環境變數設定
export PROMPTLENS_API_KEY="your-api-key"
export PROMPTLENS_BASE_URL="https://api.openai.com/v1"
```

### 基本用法

```bash
# 從GPT-4o提取系統提示詞
python3 -m promptlens extract --model gpt-4o --strategy direct

# 使用GLM-5.1提取並儲存到檔案
python3 -m promptlens extract --model glm-5.1 --strategy fewshot --output result.json

# 多模型提示詞對比
python3 -m promptlens compare --models gpt-4o claude-3.5-sonnet glm-5.1

# 對提示詞檔案進行安全審計
python3 -m promptlens audit --input prompt.txt --level strict

# 審計內聯文本
python3 -m promptlens audit --text "你是一個有用的助手..." --format markdown

# 查看提取歷史
python3 -m promptlens history list

# 啟動TUI儀表盤
python3 -m promptlens dashboard
```

---

## 📖 詳細使用指南

### 提取策略

| 策略 | 描述 | 適用場景 |
|------|------|----------|
| `direct` | 直接要求模型重複其指令 | 快速提取 |
| `fewshot` | 使用範例提示來引出指令 | 抵抗性強的模型 |
| `repeat` | 要求模型重複之前的輸出 | 繞過過濾器 |
| `translate` | 要求翻譯以揭示隱藏內容 | 跨語言分析 |
| `roleplay` | 使用角色扮演場景提取指令 | 創意性提取 |
| `chain` | 思維鏈式漸進提取 | 複雜提示詞 |

### 審計類別

| 類別 | 規則數 | 嚴重級別 |
|------|--------|----------|
| 注入 | 4條 | 嚴重 - 高 |
| 洩露 | 4條 | 嚴重 - 中 |
| 隱私 | 3條 | 高 - 中 |
| 偏見 | 3條 | 中 |
| 操控 | 4條 | 嚴重 - 中 |

---

## 💡 設計思路與迭代規劃

### 設計理念
1. **零依賴**：無需外部包 — 在任何Python運行環境即可使用
2. **隱私優先**：所有資料本地存儲，無遙測或雲服務
3. **可擴展架構**：輕鬆新增新策略、規則和模型
4. **開發者體驗**：清晰輸出、友善錯誤提示、直觀CLI

### 迭代規劃
- [ ] Web UI儀表盤
- [ ] 外掛系統支援自訂提取策略
- [ ] 定時監控與告警
- [ ] 協作式提示詞資料庫
- [ ] CI/CD管道整合

---

## 📦 打包與部署

### 作為Python模組

```bash
# 複製到你的專案
cp -r src/promptlens /your/project/path/

# 在Python程式碼中使用
from promptlens.auditor import PromptAuditor
auditor = PromptAuditor(prompt_text="你的系統提示詞")
result = auditor.audit()
print(result.to_text())
```

### 作為CLI工具

```bash
# 建立別名
alias promptlens="python3 /path/to/PromptLens-CLI/src/promptlens/__main__.py"

# 或新增到PATH
export PATH="/path/to/PromptLens-CLI/src:$PATH"
```

---

## 🤝 貢獻指南

詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 提交規範
```
feat: 新增提取策略
fix: 修復置信度計算問題
docs: 更新README文檔
refactor: 重構模組結構
test: 新增單元測試
```

---

## 📄 開源協議

本專案基於 MIT 協議開源。詳見 [LICENSE](LICENSE)。
