# SOCLogs - Security Operations Center Log Simulator
# SOCLogs - 安全运营中心日志仿真模拟系统

<p align="center">
  <img src="docs/assets/banner.png" alt="SOCLogs Banner" width="800px">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%20v3-blue.svg" alt="License GPL v3">
  <img src="https://img.shields.io/badge/Python-3.8+-green.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/Templates-680%2B-orange.svg" alt="680+ Templates">
  <img src="https://img.shields.io/badge/Framework-FastAPI-009688.svg" alt="FastAPI">
</p>

---

## 📖 简介 / Introduction

**SOCLogs** 是一款专为安全运营中心（SOC）、SIEM 系统和日志审计平台设计的**高性能日志仿真模拟系统**。它可以模拟产生超过 680 种不同厂商和协议的日志，帮助安全工程师验证告警规则、测试性能瓶颈以及演示安全场景。

**SOCLogs** is a **high-performance log simulation system** designed specifically for Security Operations Centers (SOC), SIEM systems, and log auditing platforms. It can simulate over 680 types of logs from various vendors and protocols, helping security engineers validate alert rules, test performance bottlenecks, and demonstrate security scenarios.

---

## ✨ 核心特性 / Key Features

- **🚀 庞大的模板库 / Massive Template Library**: 
  - 内置 **680+** 真实日志模板，覆盖全球及国产主流厂商。
  - Built-in **680+** real log templates covering global and domestic major vendors.
- **🛡️ 厂商覆盖 / Vendor Coverage**: 
  - **华为 (Huawei)**, **深信服 (Sangfor)**, **山石网科 (Hillstone)**, **启明星辰 (Venustech)**, **绿盟 (NSFOCUS)**, **奇安信 (QiAnXin)**, Cisco, Palo Alto, Fortinet, Check Point, etc.
- **🔌 多协议支持 / Multi-Protocol Support**: 
  - 支持 Syslog (UDP/TCP), JSON, KVP, GELF, RFC5424, CEF, LEEF, Apache CLF, Windows Event, etc.
- **⏰ 智能调度 / Intelligent Scheduling**: 
  - 基于 APScheduler 的高精度定时发送任务，模拟真实的流量波动。
  - High-precision scheduled sending tasks based on APScheduler to simulate real traffic fluctuations.
- **📊 性能与监控 / Performance & Monitoring**: 
  - 基于 FastAPI 的极速 API 响应，内置监控指标采集。
  - Lightning-fast API response based on FastAPI with built-in metrics collection.

---

## 🛠️ 安装与启动 / Installation & Setup

### 1. 克隆项目 / Clone the Repository
```bash
git clone https://github.com/your-username/SOCLogs.git
cd SOCLogs
```

### 2. 安装依赖 / Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. 运行系统 / Run the System
```bash
python main.py
```
系统将默认在 `http://localhost:8080` 启动。首次启动将自动从 `templates.json` 初始化 680+ 模板。

The system will start at `http://localhost:8080` by default. Upon first launch, it will automatically initialize 680+ templates from `templates.json`.

---

## 📂 项目结构 / Project Structure

- `src/`: 核心源代码 (Core source code)
- `data/`: 数据库存储 (SQLite database storage)
- `scripts/`: 工具脚本 (Utility scripts)
- `static/`: 前端静态文件 (Frontend static files)
- `docs/`: 项目文档与资源 (Project documentation & assets)

---

## 🤝 贡献指南 / Contributing

欢迎通过 Issue 或 Pull Request 提交新的日志模板或功能建议！
Please feel free to submit new log templates or feature suggestions via Issues or Pull Requests!

---

## 📄 开源协议 / License

本项目采用 [GPL v3](LICENSE) 开源协议。
This project is licensed under the [GPL v3](LICENSE) License.

---

## 📧 联系我们 / Contact Us

如有任何问题、建议或商务合作，请通过以下方式联系：
If you have any questions, suggestions, or business inquiries, please contact:

- **Email**: [iotsec@163.com](mailto:iotsec@163.com)
- **GitHub Issues**: [Report Here](https://github.com/your-username/SOCLogs/issues)

---

<p align="center">
  <b>SOCLogs - 让日志测试更简单 / Make Log Testing Easier</b>
</p>
