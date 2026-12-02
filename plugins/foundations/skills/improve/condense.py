#!/usr/bin/env python3
"""Print the readable text of a Claude Code session transcript (.jsonl). Read only.

Usage: condense.py <file.jsonl> [--max-chars N]
Prints lines like "USER: ..." and "CLAUDE: ...", and "[TOOL] name" for tool calls.
Tool results are skipped. Writes nothing.
"""
import json
import sys


def text_of(content):
    if isinstance(content, str):
        return content
    parts = []
    if isinstance(content, list):
        for c in content:
            if not isinstance(c, dict):
                continue
            t = c.get("type")
            if t == "text":
                parts.append(c.get("text", ""))
            elif t == "tool_use":
                name = c.get("name", "?")
                inp = c.get("input", {})
                hint = inp.get("skill") or inp.get("command") or inp.get("file_path") or ""
                parts.append(f"[TOOL] {name} {str(hint)[:120]}".rstrip())
    return "\n".join(p for p in parts if p)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    max_chars = 1500
    if "--max-chars" in sys.argv:
        max_chars = int(sys.argv[sys.argv.index("--max-chars") + 1])
    with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                d = json.loads(line)
            except Exception:
                continue
            msg = d.get("message") or {}
            role = msg.get("role") or d.get("type")
            if role not in ("user", "assistant"):
                continue
            content = msg.get("content")
            if role == "user" and isinstance(content, list) and all(
                isinstance(c, dict) and c.get("type") == "tool_result" for c in content
            ):
                continue  # tool output, not the user's words
            txt = text_of(content).strip()
            if not txt:
                continue
            label = "USER" if role == "user" else "CLAUDE"
            if len(txt) > max_chars:
                txt = txt[:max_chars] + " [...]"
            print(f"{label}: {txt}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
