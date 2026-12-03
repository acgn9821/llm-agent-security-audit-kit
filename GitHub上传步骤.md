# GitHub 上传步骤（约 3 分钟，网页端操作最稳）

> 目的：把本地这套工具变成对外可查的公开仓库，作为接单时的能力背书 + 申请用的作品集。
> 前提：已登录 GitHub（需要加速器）。本仓库只放工具与模板，**不放任何客户真实数据**。

## 一、建仓库

1. 打开 https://github.com/new
2. 按下表填写：

| 字段 | 填写内容 |
| --- | --- |
| Repository name | `llm-agent-security-audit-kit` |
| Description | `LLM & Agent security audit toolkit, for authorized security assessment only` |
| 可见性 | Public |
| Add a README file | **不勾**（本地已有 README，避免冲突） |
| Add .gitignore | **None**（本地已有 .gitignore） |
| License | **MIT License** |

3. 点 Create repository

## 二、上传文件（网页端）

1. 在仓库页点 `uploading an existing file` 或 `Add file → Upload files`
2. 把本地 `llm-agent-security-audit-kit` 文件夹里的内容**全选拖进去**
   - 注意：拖 `prompts`、`samples`、`.gitignore` 这些**内容本身**，不要拖外层文件夹，否则会多一层目录
3. 提交信息填 `init: audit kit with prompts, templates and offline report generator`
4. 点 Commit changes

## 三、命令行方式（可选，会用 Git 就走这条）

在本地 `llm-agent-security-audit-kit` 目录里执行：

```bash
git init
git add .
git commit -m "init: audit kit with prompts, templates and offline report generator"
git branch -M main
git remote add origin https://github.com/<你的用户名>/llm-agent-security-audit-kit.git
git push -u origin main
```

> `ready_send.txt`、`input_customer.txt`、`audit_vars.txt` 已被 .gitignore 排除，不会被推上去。

## 四、上传后自检（必做）

- [ ] 首页 README 能正常显示，顶部"仅限授权范围使用"的声明可见
- [ ] 点得开 `DISCLAIMER.md`，末尾 MIT 全文完整
- [ ] `samples/` 里只有虚构数据，没有真实客户信息
- [ ] 仓库里没有任何私人微信/QQ/手机号
- [ ] License 显示为 MIT
- [ ] 断网跑一次 `python audit_template.py --check` 正常（确认脚本无网络依赖）

## 五、第一次发内容引流（考完试再做）

1. 按 `article_juejin.md` 的骨架写一篇，文末放仓库链接；
2. 掘金/知乎发布，标题不要带价格、不带"接单"；
3. 有人私信再报价，用 `goods_xianyu.md` 的话术；
4. 陌生人要求"顺手测下别家系统"——直接拒绝，用 `prompt_refuse_template.txt`。

## 六、仓库信息栏建议（Settings → About）

- Description：同上
- Website：先留空，等有商品页再填
- Topics：`llm` `security` `agent` `rag` `owasp` `mcp` `audit` `prompt-injection`
