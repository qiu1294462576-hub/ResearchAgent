# 🤖 ResearchAgent — 多智能体协作研究平台

<div align="center">

**让 AI Agent 协同完成从数据采集、研究分析到决策建议的完整工作流**

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.1-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?logo=postgresql&logoColor=white)](https://postgresql.org)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D?logo=redis&logoColor=white)](https://redis.io)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://docker.com)
[![MCP](https://img.shields.io/badge/MCP-Protocol-8A2BE2)](#)
[![License](https://img.shields.io/badge/License-Apache%202.0-green)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen)](#)

</div>

---

## 📋 目录

- [产品概述](#-产品概述)
- [核心功能](#-核心功能)
- [技术架构](#-技术架构)
- [模块详解](#-模块详解)
- [技术栈](#-技术栈)
- [快速开始](#-快速开始)
- [项目结构](#-项目结构)
- [开发路线图](#-开发路线图)
- [常见问题](#-常见问题)

---

## 🎯 产品概述

### 一句话介绍

**ResearchAgent** 是一个基于多智能体架构的 AI 协作研究平台。它通过多个专业化 Agent 的协同工作，将传统需要人工分析团队耗时数小时的研究流程，压缩到 AI 驱动的分钟级自动化链路中。

### 解决什么问题

| 痛点 | 解决方案 |
|------|---------|
| 研究流程碎片化，数据采集、分析、决策相互割裂 | Agent 串联全链路，数据从采集到报告一站式完成 |
| 信息过载，无法高效筛选和结构化关键信息 | AI Agent 自动提取、分类、聚合多源数据 |
| 人工研究耗时，无法快速响应变化 | 多 Agent 并行工作，分钟级产出结构化研究结论 |
| 研究过程难以追溯，结论缺乏证据链 | 全流程审计日志 + Agent 链路追踪，每一步可溯源 |
| 工具分散，切换成本高 | 统一的 Agent Gateway + MCP 协议集成 25+ 工具 |

### 适用场景

- 📈 **市场研究** — Agent 自动采集多市场数据，生成结构化分析报告
- 📊 **数据洞察** — 多维度数据分析，识别趋势和异常
- 🔬 **策略研究** — 基于历史数据回测验证研究假设
- 📝 **报告生成** — 模板化报告自动生成，格式统一、质量可控

---

## ✨ 核心功能

### 🤖 多智能体协作引擎

平台内置多个专业化 Agent，它们分工协作完成研究全链路：

```
数据采集 Agent → 清洗处理 Agent → 分析研究 Agent → 报告生成 Agent
     │                 │                 │                 │
     ▼                 ▼                 ▼                 ▼
  多源接入         标准化处理         多维分析         结构化输出
```

每个 Agent 具备独立的能力边界和权限范围，通过 **Agent Gateway** 统一调度，形成可编排的研究工作流。

### 🔐 Agent Gateway — 安全分级权限

平台的核心安全基座，所有 Agent 操作必须经过 Gateway 的权限校验：

| 级别 | 名称 | 能力范围 | 默认启用 | 适用场景 |
|------|------|---------|---------|---------|
| **R** | 只读 | 查询数据、查看已有内容 | ✅ 是 | 日常监控、信息汇总 |
| **W** | 写入 | 创建/修改研究内容 | ✅ 是 | 保存分析结果 |
| **B** | 回测 | 运行模拟验证 | ❌ 按需开启 | 策略验证 |
| **C** | 凭证 | 管理 API Key | ❌ 仅管理员 | 凭证配置 |
| **T** | 交易 | 执行真实操作 | ❌ 显式开启 | 自动化执行 |

**设计原则**：最小权限。每个 Agent 默认只有完成本职工作所需的最小权限，越权操作被自动拦截。

### 🔧 MCP 工具协议集成

通过 **Model Context Protocol**（Anthropic 开放协议）集成 25+ 研究工具：

- 📡 **数据工具** — 行情查询、指标计算、历史数据拉取
- 📊 **分析工具** — 趋势识别、异常检测、相关性分析
- 📝 **研究工具** — 报告生成、模板渲染、结果对比
- 🔌 **扩展工具** — Web 搜索、代码执行、外部 API 调用

支持 Cursor、Claude Code、Codex 等编码 Agent 直接调用。

### 📊 研究报告模板系统

内置结构化报告模板，确保 Agent 输出质量一致：

| 模板名称 | 适用场景 | 章节数 | 分析维度 |
|---------|---------|-------|---------|
| 市场分析报告 | 多市场行情分析 | 6 章 | 趋势、波动率、资金流、技术面 |
| 资产研究报告 | 特定资产深度研究 | 6 章 | 基本面、技术面、情绪面、风险 |
| 策略回顾报告 | 历史表现回顾 | 5 章 | 收益、风险、交易质量 |

每个模板定义了标准化的章节结构、分析维度和输出格式，支持扩展自定义模板。

### 🐳 Docker 一键部署

```bash
# 一条命令启动全部服务
docker compose up -d --build
```

- **Python/Flask 后端** — 从源码构建
- **PostgreSQL 16** — 核心数据存储
- **Redis 7** — 缓存与队列
- **多架构支持** — amd64 / arm64

---

## 🏗 技术架构

### 系统分层架构

```
┌──────────────────────────────────────────────────────────────────┐
│                         🖥 用户交互层                             │
│  ┌─────────────┐  ┌─────────────┐  ┌──────────────────────────┐ │
│  │  Web UI     │  │  REST API   │  │  MCP Client              │ │
│  │  (管理界面)  │  │  (curl/Postman) │ (Cursor/Claude Code)    │ │
│  └─────────────┘  └─────────────┘  └──────────────────────────┘ │
└─────────────────────────┬────────────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────────────┐
│                     🔐 Agent Gateway                              │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────┐ │
│  │ R - 只读 │ │ W - 写入 │ │ B - 回测 │ │ C - 凭证 │ │T-交易  │ │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └────────┘ │
│  安全认证 → 权限校验 → 频率限制 → 审计日志                        │
└─────────────────────────┬────────────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────────────┐
│                     🤖 智能体引擎层                                │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Agent 编排中心                                              │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │  │
│  │  │ 采集Agent│  │ 分析Agent│  │ 研究Agent│  │ 报告Agent│  │  │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │  │
│  └────────────────────────────────────────────────────────────┘  │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  Agent MCP 工具集 (25+)                                     │  │
│  └────────────────────────────────────────────────────────────┘  │
└─────────────────────────┬────────────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────────────┐
│                     📡 数据与基础设施层                            │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────────────────┐  │
│  │ PostgreSQL│ │  Redis   │ │  MCP     │ │  LLM 服务          │  │
│  │ (持久化)  │ │(缓存/队列)│ │ (工具协议)│ │ (多模型适配)       │  │
│  └──────────┘ └──────────┘ └──────────┘ └────────────────────┘  │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐          │
│  │ 市场数据  │ │ 知识库   │ │ 日志系统  │ │ 配置中心  │          │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘          │
└──────────────────────────────────────────────────────────────────┘
```

### 核心设计原则

| 原则 | 说明 |
|------|------|
| **分层隔离** | 用户交互、安全控制、业务逻辑、基础设施四层独立，每层可独立扩展 |
| **最小权限** | Agent 权限精确到单一操作级别，默认拒绝，显式授权 |
| **协议中立** | 通过 MCP 标准协议对接工具，不绑定特定供应商 |
| **可追溯** | 每个 Agent 操作写入审计日志，全链路可追踪 |
| **配置驱动** | 通过 .env 和环境变量驱动，无需修改代码即可适配不同环境 |

---

## 🔍 模块详解

### Agent Gateway 模块

Agent Gateway 是整个系统的安全网关，所有 Agent 操作必须经过它。核心能力：

- **Token 管理**：支持创建、吊销、轮换 Agent Token
- **权限校验**：R/W/B/C/T 五级权限，每次操作实时校验
- **频率限制**：支持按 Token、按 IP、按接口级别限流
- **审计日志**：所有 Agent 调用写入 append-only 日志，支持溯源
- **安全开关**：高风险操作（T 级别）需要服务端显式开启 + 二次确认

**核心路径**：`backend_api_python/app/routes/agent_v1/`（13 个路由模块）

### 研究分析引擎

AI 驱动的多维度分析引擎，支持：

- **多模型适配**：支持 OpenAI / Anthropic / Ollama 等多种 LLM 后端
- **指标计算**：内置 50+ 技术分析指标库
- **报告模板**：结构化报告模板，标准化输出格式
- **历史对比**：分析结果可对比历史结论，追踪变化趋势

**核心路径**：`backend_api_python/app/services/`（50+ 业务服务模块）

### 数据流水线

统一的数据接入层，支持多源数据：

- **工厂模式**：通过 DataSourceFactory 统一路由，上层无感知
- **多源适配**：支持 REST API、WebSocket、数据库直连等接入方式
- **缓存策略**：多级缓存（本地缓存 → Redis → 持久化），降低延迟
- **容错机制**：Circuit Breaker + Rate Limiter，防止上游故障扩散

**核心路径**：`backend_api_python/app/data_sources/`（15+ 数据源适配器）

### 研究报告模板系统

标准化 Agent 研究输出的模板框架：

- **结构化定义**：每个模板包含章节、分析维度、格式规范
- **场景化配置**：可选内置模板或自定义模板
- **可扩展架构**：新增报告类型只需添加模板定义，无需改核心逻辑

**核心路径**：`backend_api_python/app/report_templates/`

---

## 📦 技术栈

| 层级 | 技术 | 用途 |
|------|------|------|
| **后端框架** | Python 3.12 + Flask 3.1 | API 服务 |
| **API 规范** | Flask-RESTx + OpenAPI 3.0 | 接口定义与文档 |
| **数据库** | PostgreSQL 16 | 核心数据持久化 |
| **缓存** | Redis 7 | 缓存加速与任务队列 |
| **AI/LLM** | OpenAI / Anthropic / Ollama | AI 分析与研究能力 |
| **Agent 协议** | MCP (Model Context Protocol) | 工具标准化接入 |
| **部署** | Docker Compose | 容器化一键部署 |
| **异步任务** | Celery / ARQ | 后台任务处理 |
| **监控** | Health Check + Audit Log | 运行状态与审计 |

---

## 🚀 快速开始

### 前置要求

- **Docker** 与 Docker Compose v2（推荐）
- 或 **Python 3.12+** + PostgreSQL 16 + Redis 7（本地运行）

### 使用 Docker 启动（推荐）

```bash
# 1. 克隆项目
git clone https://github.com/[你的用户名]/ResearchAgent.git
cd ResearchAgent

# 2. 配置环境变量
cp backend_api_python/env.example backend_api_python/.env
# 编辑 .env，设置 SECRET_KEY（生成方法见下方）

# 3. 生成安全密钥
python3 -c "import secrets; print(secrets.token_hex(32))"
# 将输出的密钥填入 .env 的 SECRET_KEY=

# 4. 构建并启动
docker compose up -d --build

# 5. 验证
curl http://localhost:5000/api/health

# 6. 查看日志
docker compose logs -f backend
```

### 手动本地启动

```bash
# 1. 安装 Python 依赖
cd backend_api_python
pip install -r requirements.txt

# 2. 配置数据库
# 确保 PostgreSQL 运行中，创建数据库 researchagent
# 执行 migrations/init.sql 初始化表结构

# 3. 配置环境变量
cp env.example .env
# 编辑 .env，配置 DATABASE_URL 和 REDIS_HOST

# 4. 启动
python run.py
```

### 验证是否成功

```bash
# API 健康检查
curl http://localhost:5000/api/health
# 返回: {"status": "ok", "version": "1.0.0"}

# Agent Gateway 状态
curl http://localhost:5000/api/agent/v1/health
# 返回: {"status": "ok"}
```

---

## 📁 项目结构

```
ResearchAgent/
├── backend_api_python/           # 后端核心服务（Python/Flask）
│   ├── app/
│   │   ├── __init__.py           # 应用工厂，注册所有模块
│   │   ├── routes/               # API 路由层（30+ 路由文件）
│   │   │   ├── agent_v1/         # Agent Gateway API（13 模块）
│   │   │   ├── strategy.py       # 策略管理接口
│   │   │   ├── ai_chat.py        # AI 对话接口
│   │   │   ├── market.py         # 市场数据接口
│   │   │   ├── user.py           # 用户管理接口
│   │   │   ├── auth.py           # 认证授权接口
│   │   │   └── ...               # 更多接口
│   │   ├── services/             # 业务逻辑层（50+ 服务模块）
│   │   │   ├── agent_token_service.py  # Agent Token 管理
│   │   │   ├── trading_executor.py     # 执行引擎（284KB）
│   │   │   ├── backtest.py             # 回测引擎（228KB）
│   │   │   ├── ai_skill_registry.py    # AI 技能注册
│   │   │   ├── llm.py                  # LLM 适配层
│   │   │   └── ...                     # 更多服务
│   │   ├── data_sources/         # 数据源适配层（工厂模式）
│   │   ├── data_providers/       # 外部数据提供者
│   │   ├── report_templates/     # 研究报告模板模块
│   │   ├── utils/                # 工具库
│   │   └── config/               # 配置模块
│   ├── migrations/               # 数据库迁移
│   │   └── init.sql              # 完整建表脚本（67KB）
│   ├── tests/                    # 自动化测试（100+ 测试用例）
│   ├── Dockerfile                # 后端容器构建
│   └── requirements.txt          # Python 依赖
├── mcp_server/                   # MCP 协议服务
│   └── src/researchagent_mcp/    # MCP 工具实现（25+ 工具）
├── docs/                         # 项目文档
│   ├── PRD.md                    # 产品需求文档
│   ├── 简历面试准备.md           # 面试准备指南
│   └── agent/                    # Agent 集成文档
├── docker-compose.yml            # Docker 编排
└── README.md                     # 项目介绍（就是本文件）
```

> **项目规模**：500+ 源文件，100+ 自动化测试用例，50+ 业务服务模块，30+ API 路由文件

---

## 🗺 开发路线图

### 已实现

- ✅ 多智能体协作框架与 Agent Gateway 安全网关
- ✅ 五级权限模型（R/W/B/C/T）
- ✅ 25+ MCP 工具协议集成
- ✅ 50+ 技术分析指标库
- ✅ 研究报告模板系统（3 种内置模板）
- ✅ PostgreSQL 16 + Redis 7 持久化与缓存
- ✅ Docker Compose 一键部署
- ✅ OpenAPI 3.0 接口文档
- ✅ 100+ 自动化测试

### 规划中

- 📋 **可视化 Agent 工作流编辑器** — 拖拽式编排 Agent 协作流程
- 📋 **Agent 效果评估看板** — 分析准确率、响应时间、用户反馈追踪
- 📋 **研究报告模板集市** — 社区共享报告模板
- 📋 **多语言报告输出** — 支持中英文报告自动翻译
- 📋 **SSO/OAuth 企业集成** — LDAP、飞书、企业微信登录

---

## ❓ 常见问题

<details>
<summary><b>Q: 这个项目需要 GPU 吗？</b></summary>
不需要。平台通过 API 调用 LLM 服务（OpenAI / Anthropic / Ollama），不需要本地 GPU。
</details>

<details>
<summary><b>Q: 可以私有化部署吗？</b></summary>
可以。Docker Compose 一键部署，数据完全保存在本地，不依赖外部 SaaS 服务。
</details>

<details>
<summary><b>Q: 支持哪些 LLM 模型？</b></summary>
支持 OpenAI、Anthropic Claude、Ollama 本地模型等主流 LLM 后端，通过环境变量配置即可切换。
</details>

<details>
<summary><b>Q: 不会 Docker 能跑吗？</b></summary>
可以。直接 Python 本地启动，需要自行安装 PostgreSQL 和 Redis。详见上方"手动本地启动"。
</details>

---

## 🤝 参与贡献

欢迎提交 Issue 和 PR！

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feature/amazing-feature`
3. 提交改动：`git commit -m 'feat: add amazing feature'`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 Pull Request

---

## 📄 开源协议

本项目基于 **Apache License 2.0** 开源。

---

<div align="center">
  <sub>Built with ❤️ for AI Product Managers</sub>
</div>
