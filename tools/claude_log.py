"""Prints a short summary of the last Claude run in this job (searches, errors, final answer), so a lost slot can be explained later."""
import json
import pathlib

F = pathlib.Path("/home/runner/work/_temp/claude-execution-output.json")
if F.exists():
    for m in json.loads(F.read_text()):
        content = (m.get("message") or {}).get("content") if isinstance(m.get("message"), dict) else None
        if m.get("type") == "assistant":
            for c in content or []:
                if c.get("type") == "text":
                    print("CLAUDE:", c["text"][:500])
                elif c.get("type") == "tool_use":
                    print("TOOL:", c.get("name"), json.dumps(c.get("input"))[:160])
        elif m.get("type") == "user" and isinstance(content, list):
            for c in content:
                if c.get("type") == "tool_result" and c.get("is_error"):
                    print("TOOL ERROR:", str(c.get("content"))[:200])
        elif m.get("type") == "result":
            print("RESULT:", str(m.get("result"))[:700])
