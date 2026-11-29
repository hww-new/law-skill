#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验 skills/*/SKILL.md 是否符合 Hermes 技能规范。

用法：python scripts/validate_skills.py [仓库根目录]
退出码：0 = 全部通过；1 = 存在错误
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("需要 PyYAML：pip install pyyaml")

DESC_MAX = 60          # Hermes 系统提示中 description 的字符预算
REQUIRED_KEYS = ("name", "description")
RECOMMENDED_KEYS = ("version", "license", "platforms")

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
REF_RE = re.compile(r"`((?:references|templates|scripts|assets)/[^`]+?)`")

errors: list[str] = []
warnings: list[str] = []


def check_skill(skill_dir: Path) -> None:
    skill_md = skill_dir / "SKILL.md"
    rel = skill_md.as_posix()

    if not skill_md.is_file():
        errors.append(f"{skill_dir.as_posix()}: 缺少 SKILL.md")
        return

    text = skill_md.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    if not m:
        errors.append(f"{rel}: 缺少 YAML frontmatter（文件需以 --- 开头，且在前 20 行内闭合）")
        return

    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as exc:
        errors.append(f"{rel}: frontmatter 不是合法 YAML —— {exc}")
        return

    if not isinstance(fm, dict):
        errors.append(f"{rel}: frontmatter 必须是键值映射")
        return

    for key in REQUIRED_KEYS:
        if not fm.get(key):
            errors.append(f"{rel}: 缺少必填字段 `{key}`")

    for key in RECOMMENDED_KEYS:
        if not fm.get(key):
            warnings.append(f"{rel}: 建议补充 `{key}`")

    name = str(fm.get("name", "")).strip()
    if name and name != skill_dir.name:
        errors.append(
            f"{rel}: name `{name}` 与目录名 `{skill_dir.name}` 不一致（Hermes 按目录名寻址）"
        )
    if name and not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", name):
        errors.append(f"{rel}: name `{name}` 只能用小写字母、数字、连字符或下划线")

    desc = str(fm.get("description", "")).strip()
    if desc:
        if len(desc) > DESC_MAX:
            errors.append(
                f"{rel}: description 长度 {len(desc)} 超过 {DESC_MAX} 字符"
                f"（超出部分会被系统提示截断，破坏触发信号）"
            )
        if not desc.endswith(("。", ".", "！", "!")):
            warnings.append(f"{rel}: description 建议以句号结尾")
        if name and desc.startswith(name):
            warnings.append(f"{rel}: description 不要以技能名开头，浪费字符预算")

    # 正文引用的支持文件必须存在
    body = text[m.end():]
    for ref in sorted(set(REF_RE.findall(body))):
        if not (skill_dir / ref).is_file():
            errors.append(f"{rel}: 正文引用了不存在的文件 `{ref}`")

    print(f"· {'OK  ' if True else ''}{skill_dir.name:<32} 描述 {len(desc):>2} 字，引用文件 {len(set(REF_RE.findall(body)))} 个")


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    skills_root = root / "skills"

    if not skills_root.is_dir():
        sys.exit(f"未找到 skills/ 目录：{skills_root}")

    dirs = sorted(d for d in skills_root.iterdir() if d.is_dir())
    if not dirs:
        sys.exit("skills/ 下没有任何技能目录")

    print(f"校验 {len(dirs)} 个技能 @ {root}\n")
    for d in dirs:
        check_skill(d)

    print()
    for w in warnings:
        print(f"⚠ 警告  {w}")
    for e in errors:
        print(f"✗ 错误  {e}")

    print()
    if errors:
        print(f"结果：{len(errors)} 个错误，{len(warnings)} 个警告")
        return 1
    print(f"结果：全部通过（{len(warnings)} 个警告）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
