"""Gera index.html (PT) e en/index.html (EN) a partir de template.html e strings.py."""
import json, os, re, html, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from strings import PT, EN, WA, LINKS

tpl = open(os.path.join(here, "template.html"), encoding="utf-8").read()
out_root = os.path.dirname(here)
RAW = {"wa_text", "wa_text_co"}  # já vêm codificados para endereço

def render(d):
    d = dict(d, wa=WA)
    data = dict(d["data"], links=LINKS, wa=WA, root=d["root"],
                colist=d["co_list"].split("|"), vid=d["vid_label"], social=d["ct_social"])
    def sub(m):
        k = m.group(1)
        if k == "data":
            return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
        if k not in d:
            raise KeyError(k)
        v = d[k]
        return v if k in RAW else html.escape(v, quote=True)
    return re.sub(r"\{\{(\w+)\}\}", sub, tpl)

for d, path in ((PT, "index.html"), (EN, "en/index.html")):
    p = os.path.join(out_root, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    s = render(d)
    if "—" in s or "–" in s:
        raise SystemExit(f"travessão encontrado em {path}")
    open(p, "w", encoding="utf-8").write(s)
    print("built", path)
