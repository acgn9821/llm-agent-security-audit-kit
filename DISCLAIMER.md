# 免责声明 / DISCLAIMER

**请在使用本项目任何文件、脚本、模板之前完整阅读本声明。使用即视为已阅读、理解并同意以下全部条款。**

## 1. 授权边界（最重要）

本项目仅限用于：

- 你本人拥有合法所有权或管理权的系统；
- 已获得目标系统所有者**书面授权**（授权范围、时间、环境、禁止事项均明确记载），且测试在**其指定的独立沙箱或 staging 环境**内进行；
- 你自行搭建的本地学习、科研、演练环境。

**严禁**将本项目用于任何未经授权的系统、任何生产环境、任何第三方资产。未授权测试可能构成《中华人民共和国刑法》第二百八十五条（非法侵入计算机信息系统罪）、第二百八十六条（破坏计算机信息系统罪）等规定的违法行为，并可能承担民事赔偿责任。

## 2. 能力边界

本项目提供的是**评估流程与防御辅助**，包括：

- 检查清单、评估记录管理、风险分级、报告模板；
- 输入过滤、敏感信息识别、工具调用权限校验、RAG 来源校验等**防御侧**建议。

本项目**不提供**、**不包含**、**不用于生成**：漏洞利用代码、攻击载荷包、扫描器、爆破工具、权限提升方法、绕过安全机制的方法。

## 3. 运行边界

- 所有脚本均为**本地离线**运行，不主动发起网络请求，不探测、不连接任何外部目标。
- 评估所需的测试记录由使用者**手动录入**本地 JSON 文件。
- 本项目不上传、不回传任何数据到任何服务器。

## 4. 结果与责任

- 评估结论基于使用者录入的记录，**准确性取决于录入内容**，本项目不对结论的完整性、准确性作任何担保。
- 本项目按"现状"（AS IS）提供，不附带任何明示或暗示的担保，包括但不限于适销性、特定用途适用性、不侵权担保。
- 因使用或无法使用本项目导致的任何直接、间接、附带、特殊或后果性损失，作者及贡献者**不承担任何责任**。
- 使用者应自行确保其行为符合所在地法律法规、行业规范及客户合同约定。

## 5. 数据与隐私

- 严禁将客户真实名称、域名、账号、密钥、个人信息、真实测试输出提交到公开仓库或任何公开渠道。
- 对外展示的案例必须经过脱敏处理（替换为虚构代号，删除可识别信息）。
- 处理个人信息时，应遵守《个人信息保护法》等相关规定，遵循最小必要原则。

## 6. 收入与商业声明

本项目为开源工具，**不构成任何收入承诺**。项目作者不对使用者的接单数量、成交价格、收入水平作任何保证。

## 7. 出口与合规

使用者不得将本项目用于任何受出口管制、制裁或其他法律法规禁止的用途。

---

## MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
