#!/usr/bin/env python3
"""ضع بريد التواصل في كل صفحات الموقع:  python3 set-contact.py you@example.com [momaninews]"""
import pathlib, re, sys
if len(sys.argv) < 2 or not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", sys.argv[1]):
    sys.exit("الاستخدام: python3 set-contact.py you@example.com [مجلد_الموقع]")
d = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "momaninews")
n = 0
for f in d.glob("*.html"):
    t = f.read_text(encoding="utf-8")
    if "{{CONTACT_EMAIL}}" in t:
        f.write_text(t.replace("{{CONTACT_EMAIL}}", sys.argv[1]), encoding="utf-8"); n += 1
print(f"تم تحديث {n} صفحة. تحقق: grep -r '{{{{' {d}")
