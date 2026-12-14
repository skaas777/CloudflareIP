"""校验生成文件是否仍被仓库内页面/订阅/下载引用，且格式可用于生成 VLESS 链接。

用法：
    python py/check_outputs.py            # 校验 index.html 引用的文件
    python py/check_outputs.py --all      # 同时校验工作流会提交的全部生成文件

成功时退出码 0；任何一项不满足时打印问题并以退出码 1 结束。
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"

# 工作流会提交的全部生成文件（README / index.html 之外的下载入口）
GENERATED = [
    "All.txt", "Cdtools.txt", "Cfxyz.txt", "Domain.txt", "Vless.txt", "Me.txt",
    "DE.txt", "JP.txt", "NL.txt", "SG.txt", "US.txt",
]

IP_LINE = re.compile(r"^(\d{1,3}(?:\.\d{1,3}){3}|[a-z0-9][a-z0-9.-]*\.[a-z]{2,})(?:#.*)?$", re.I)
VLESS_LINE = re.compile(r"^vless://[^@\s]+@[^:\s]+:\d+\?")


def referenced_files(text: str) -> list[str]:
    """提取 index.html 中以 raw.githubusercontent.com 形式引用的本仓库文件。"""
    names = re.findall(r"CloudflareIP/refs/heads/main/([A-Za-z0-9_.-]+\.txt)", text)
    # 保持顺序去重
    return list(dict.fromkeys(names))


def check_file(name: str, allow_vless: bool) -> list[str]:
    path = ROOT / name
    if not path.is_file():
        return [f"{name}: 文件不存在"]
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        return [f"{name}: 文件为空"]
    problems = []
    for i, line in enumerate(lines, 1):
        if allow_vless and VLESS_LINE.match(line):
            continue
        if not IP_LINE.match(line):
            problems.append(f"{name}:{i}: 无法解析为 IP/域名#备注：{line[:60]}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true", help="同时校验全部生成文件")
    args = parser.parse_args()

    if not INDEX.is_file():
        print("index.html 不存在", file=sys.stderr)
        return 1

    refs = referenced_files(INDEX.read_text(encoding="utf-8"))
    if not refs:
        print("index.html 中未找到任何生成文件引用", file=sys.stderr)
        return 1

    problems: list[str] = []
    for name in refs:
        problems += check_file(name, allow_vless=False)

    if args.all:
        for name in GENERATED:
            problems += check_file(name, allow_vless=name == "Vless.txt")

    print(f"index.html 引用的文件: {', '.join(refs)}")
    if args.all:
        print(f"工作流生成的文件: {', '.join(GENERATED)}")
    if problems:
        for p in problems:
            print(f"::error::{p}" if not sys.stderr.isatty() else p)
        return 1
    print("全部校验通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
