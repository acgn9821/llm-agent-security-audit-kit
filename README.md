# LLM & Agent Security Audit Kit

> **English one-liner**: A lightweight, local-only toolkit for **authorized** security assessment of LLM / RAG / MCP-Agent systems — test-case management, risk scoring, and standardized Markdown reporting.
>
> **中文一句话**：一套**仅限授权范围内**使用的 LLM / RAG / MCP-Agent 安全评估工具箱，本地离线运行，负责测试用例管理、风险分级与标准化评估报告生成。

---

## ⚠️ 使用前提（务必先读 DISCLAIMER）

本项目**只能**用于以下场景：

1. 你本人拥有，或已获得**书面授权**的系统；
2. 客户/甲方以文字形式明确授权你在**其指定的独立沙箱或 staging 环境**内进行安全评估；
3. 教学、科研、自我演练中**你自己搭建的**本地测试环境。

本项目**不是**、也**不会**成为：扫描器、爆破工具、漏洞利用框架、未授权测试工具。所有脚本均为**本地离线**运行，不主动访问任何外部地址、不探测任何目标。

---

## 项目定位

面向独立开发者、小型技术团队、以及自建 RAG 知识库 / MCP 智能体的团队，提供标准化的 **LLM 应用安全评估流程**：

- OWASP LLM Top 10 检查清单
- 授权边界与测试范围确认单
- 评估测试记录的结构化管理与风险分级
- 可直接交付客户的 Markdown 评估报告
- 防御侧加固建议（输入过滤 / 权限收缩 / 来源校验 / 输出约束）

不做"卖攻击载荷"，只做**评估流程 + 检测方法 + 风险报告 + 防护方案**。

---

## 目录结构

```
llm-agent-security-audit-kit/
├── README.md                     # 本文件
├── DISCLAIMER.md                 # 独立免责声明（必读）
├── authorization.md              # 客户书面授权确认单模板
├── checklist.md                  # OWASP LLM Top 10 评估检查清单
├── report_template.md            # 评估报告模板（脚本自动填充）
├── audit_template.py             # 本地离线评估脚本（用例管理 + 风险分级 + 出报告）
├── cases_schema.json             # 测试用例数据格式示例
├── runner.py                     # 提示词模板调度器（拼接 prompt，不自动发送）
├── 启动.bat                      # Windows 双击启动调度器
├── 核对自检表.md                  # 交付前/发布前自检清单
├── prompts/
│   ├── prompt_pre_check.txt
│   ├── prompt_audit_case.txt
│   ├── prompt_report_fill.txt
│   ├── prompt_guardrail_code.txt
│   ├── prompt_daily_backup_summary.txt
│   └── prompt_refuse_template.txt
├── templates/
│   └── （留空，供你放自己沉淀的行业模板）
├── samples/
│   └── cases_demo.json           # 脱敏演示用例（不含真实客户数据）
├── input_customer.txt            # 粘贴客户咨询原文
├── audit_vars.txt                # 审计任务变量（Agent 类型 / 沙箱边界 / 套餐）
└── ready_send.txt                # 调度器输出：拼好的 prompt，复制去用
```

---

## 快速开始

### 1. 运行评估脚本（本地离线）

```bash
python audit_template.py --cases samples/cases_demo.json --meta samples/meta_demo.json --out report.md
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `--cases` | 测试记录 JSON（格式见 `cases_schema.json`） |
| `--meta` | 本次评估元信息：客户代号、Agent 类型、沙箱范围、套餐、评估人 |
| `--out` | 输出报告路径，默认 `report.md` |
| `--check` | 只做数据校验，不生成报告 |

脚本行为：**读取本地 JSON → 校验字段 → 按风险矩阵分级 → 填充 report_template.md → 输出 Markdown**。
全程无网络请求，无目标探测，不上传任何数据。

### 2. 运行提示词调度器（半自动）

```bash
python runner.py
```

或直接双击 `启动.bat`。功能：读取 `prompts/` 下的模板 + 你的本地输入，拼接成一段完整 prompt 写入 `ready_send.txt`，并弹窗提醒。

> 它**不会**自动把消息发到任何平台。发送这一步由你手动完成，这是合规边界。

---

## 服务套餐（对外报价参考）

| 套餐 | 内容 | 参考价 |
| --- | --- | --- |
| A｜轻量 Prompt 安全体检 | OWASP LLM Top10 检查表 + 18–25 组检测用例设计 + 简版风险报告 | ¥299–399 |
| B｜Agent 完整安全评估 | 威胁建模 + 提示注入/间接注入/RAG 投毒/工具越权/系统提示泄露/PII 泄露/幻觉风险 全维度评估 + 可复现验证记录 + 正式报告 + 加固建议 | ¥799–1299 |
| C｜防护脚本定制 | 输入净化、敏感信息识别、工具调用权限校验、RAG 来源校验等 Guardrail 模块（防御逻辑，不含攻击代码） | ¥1200–2000 |

**接单硬性前置条件**：客户提供可用于测试的独立环境 + 签署 `authorization.md`。无授权，一律不接。

---

## 开源协议

MIT License，详见 `DISCLAIMER.md` 末尾。

- 允许：学习、修改、自用、商用集成（保留版权声明）。
- 禁止：任何未授权测试、任何违法用途、任何攻击性改造。

---

## 联系与定制

- 开源版本仅供个人学习与研究使用。
- 定制评估、企业内训、防护脚本开发等合作，请通过商品页留言联系（不在仓库内放置私人联系方式，避免仓库被判定为广告而限流）。

---

## 维护说明

- 所有客户真实数据、真实报告、真实系统信息**一律不得提交到本仓库**。
- 演示用例必须完全虚构、脱敏。
- 新增能力优先做"检测 + 防御"，不做"利用"。
