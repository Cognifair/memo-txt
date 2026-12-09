from pathlib import Path
p = Path("web_media.py")
s = p.read_text(encoding="utf-8")
old = '    page.locator(\'.ql-editor[contenteditable="true"]:visible\').fill(text)'
new = ('    editor = page.locator(\'.ql-editor[contenteditable="true"]:visible\')\n'
       '    # 长稿（数万字）填进富文本编辑器会超过 Playwright 默认 15s，放宽到 120s\n'
       '    editor.fill(text, timeout=120_000)')
assert old in s, "未找到目标行"
p.write_text(s.replace(old, new), encoding="utf-8")
print("已修 web_media.py import_preview 的超时")
