# -*- coding: utf-8 -*-
"""
runner.py — 提示词模板调度器

作用：
  读取 prompts/ 下的模板 + 本地输入文件 → 变量替换 → 拼接成一段完整提示词
  → 写入 ready_send.txt → 弹窗提醒（可一键复制到剪贴板）

边界：
  只做本地文本读写与拼接，不会、也不能自动把消息发送到任何平台。
  发送动作由使用者手动完成，这是合规与账号安全的边界。

用法：
  python runner.py              # 交互菜单
  python runner.py --task 1     # 直接执行某个模式（1-6）
"""

import argparse
import os
import re
import sys
import tkinter as tk
from datetime import datetime
from tkinter import messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROMPT_DIR = os.path.join(BASE_DIR, "prompts")

INPUT_CUSTOMER = os.path.join(BASE_DIR, "input_customer.txt")
INPUT_VARS = os.path.join(BASE_DIR, "audit_vars.txt")
OUT_FILE = os.path.join(BASE_DIR, "ready_send.txt")

TASKS = {
    "1": ("售前客户需求预审", "prompt_pre_check.txt", "append_customer"),
    "2": ("生成审计方案", "prompt_audit_case.txt", "vars"),
    "3": ("生成正式评估报告", "prompt_report_fill.txt", "vars"),
    "4": ("生成 Guardrail 防护脚本", "prompt_guardrail_code.txt", "vars"),
    "5": ("每日沉淀归档总结", "prompt_daily_backup_summary.txt", "vars"),
    "6": ("生成拒绝违规需求话术", "prompt_refuse_template.txt", "plain"),
}

VAR_NAMES = [
    "agent_type",
    "sandbox_scope",
    "package_type",
    "business_context",
    "test_result_raw",
    "client_alias",
    "audit_date",
    "today_notes",
]


# ---------------------------------------------------------------- 读写

def read_text(path):
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8-sig") as f:
        return f.read()


def write_text(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def load_vars():
    """读取 audit_vars.txt（key=value 形式），返回 dict"""
    text = read_text(INPUT_VARS)
    values = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip().strip("{}").strip()
        val = val.strip()
        if key:
            values[key] = val

    for name in VAR_NAMES:
        values.setdefault(name, "")
    values.setdefault("audit_date", datetime.now().strftime("%Y-%m-%d"))
    return values


def fill_vars(prompt, values):
    """替换 {{key}}，兼容 {{ key }} 与 {{key }} 等空格写法"""
    for key, val in values.items():
        prompt = re.sub(r"\{\{\s*" + re.escape(key) + r"\s*\}\}", val, prompt)
    return prompt


# ---------------------------------------------------------------- 提示

def set_clipboard(text):
    """把文本写入系统剪贴板；Windows 用 PowerShell Set-Clipboard，避免依赖 tkinter"""
    import subprocess
    import tempfile

    tmp_path = None
    try:
        fd, tmp_path = tempfile.mkstemp(suffix=".txt", prefix="clip_")
        os.close(fd)
        with open(tmp_path, "w", encoding="utf-8") as f:
            f.write(text)

        if os.name == "nt":
            ps_cmd = (
                "Set-Clipboard -Value (Get-Content -Raw -Encoding UTF8 -LiteralPath '%s')"
                % tmp_path.replace("'", "''")
            )
            subprocess.run(
                ["powershell", "-NoProfile", "-STA", "-Command", ps_cmd],
                creationflags=0x08000000,  # CREATE_NO_WINDOW
                timeout=25,
                check=True,
            )
            return True
    except Exception as e:
        print(f"[提示] 自动复制失败：{e}")
        return False
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass


def notice(title, msg, content=None):
    """弹窗提醒（Windows 原生 MessageBox，不依赖 Tcl/Tk）；失败时退回控制台"""
    if content:
        if set_clipboard(content):
            msg = msg + "\n\n（已自动复制到剪贴板，可直接粘贴）"

    if os.name == "nt":
        try:
            import ctypes
            # MB_OK | MB_ICONINFORMATION | MB_TOPMOST | MB_SETFOREGROUND
            ctypes.windll.user32.MessageBoxW(0, msg, title, 0x00040040 | 0x00010000)
            return
        except Exception as e:
            print(f"[提示] 弹窗不可用：{e}")

    try:
        root = tk.Tk()
        root.withdraw()
        messagebox.showinfo(title, msg, parent=root)
        root.destroy()
    except Exception as e:
        print(f"[{title}] {msg}（弹窗不可用：{e}）")


# ---------------------------------------------------------------- 模式

def run_task(task_key):
    if task_key not in TASKS:
        print("输入错误：只能是 1-6")
        return False

    name, prompt_file, mode = TASKS[task_key]
    prompt_path = os.path.join(PROMPT_DIR, prompt_file)
    prompt = read_text(prompt_path)

    if not prompt.strip():
        notice("模板缺失", f"未找到模板文件或内容为空：\n{prompt_path}\n\n请检查 prompts 目录是否完整。")
        return False

    values = load_vars()

    if mode == "append_customer":
        raw = read_text(INPUT_CUSTOMER)
        # 去掉以 # 开头的注释行，剩下才是真正的客户消息
        customer = "\n".join(
            line for line in raw.splitlines()
            if line.strip() and not line.strip().startswith("#")
        ).strip()
        if not customer:
            notice(
                "还没有客户消息",
                "input_customer.txt 是空的。\n\n请先把客户发来的咨询原文粘贴进去，再运行模式 1。",
            )
            return False
        prompt = fill_vars(prompt, values)
        prompt = prompt.rstrip() + "\n\n【客户咨询原文】\n" + customer
    elif mode == "vars":
        missing = [
            k for k in ("agent_type", "sandbox_scope", "package_type")
            if not values.get(k) and "{{" + k + "}}" in prompt
        ]
        prompt = fill_vars(prompt, values)
        if missing:
            notice(
                "部分变量为空",
                "以下变量在 audit_vars.txt 中为空，已用空白替换：\n" + "、".join(missing)
                + "\n\n建议先填好再发送，避免豆包反问。",
            )
    else:
        prompt = fill_vars(prompt, values)

    write_text(OUT_FILE, prompt)

    preview_len = len(prompt)
    notice(
        f"{name} · 已生成",
        f"拼好的提示词已写入：\nready_send.txt（{preview_len} 字）\n\n"
        f"下一步：打开 ready_send.txt，全选复制，粘贴发给豆包。\n"
        f"（本脚本不会自动发送任何消息）",
        content=prompt,
    )
    print(f"[完成] {name} → {OUT_FILE}（{preview_len} 字）")
    return True


def show_menu():
    print("=" * 46)
    print("  LLM/Agent 安全审计 · 提示词调度器")
    print("=" * 46)
    for k in sorted(TASKS):
        print(f"  {k} - {TASKS[k][0]}")
    print("  0 - 退出")
    print("-" * 46)
    print(f"  输出统一为：{os.path.basename(OUT_FILE)}")
    print("  发送动作需你手动完成，脚本不会自动发送")
    print("=" * 46)


def main():
    parser = argparse.ArgumentParser(description="提示词模板调度器（本地拼接，不自动发送）")
    parser.add_argument("--task", choices=list(TASKS.keys()), help="直接执行指定模式")
    args = parser.parse_args()

    if args.task:
        run_task(args.task)
        return

    while True:
        show_menu()
        sel = input("请选择任务编号：").strip()
        if sel == "0":
            print("已退出。")
            return
        run_task(sel)


if __name__ == "__main__":
    main()
