#!/usr/bin/env python3
"""Regenerate index.html from the files in reports/ (newest first)."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted((f for f in os.listdir(os.path.join(ROOT, "reports"))
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.html", f)), reverse=True)
latest = files[0][:-5] if files else None
items = "\n".join(f'<li><a href="reports/{f}">{f[:-5]} 報告</a></li>' for f in files)
latest_block = (f'<div class="card"><div class="muted">最新一期</div>'
                f'<a class="big" href="reports/{latest}.html">BTC 每日報告 {latest} →</a></div>'
                if latest else '<p>尚無報告。</p>')
html = f"""<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BTC 每日報告</title>
<style>
:root{{--bg:#f7f7f5;--card:#fff;--fg:#1d1d1f;--muted:#666;--line:#e3e3e0;--accent:#e08a00}}
@media (prefers-color-scheme:dark){{:root{{--bg:#121214;--card:#1c1c1f;--fg:#ececec;--muted:#a0a0a5;--line:#2e2e33;--accent:#ffb340}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.7 -apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC",sans-serif}}
main{{max-width:760px;margin:0 auto;padding:24px 16px 48px}}
a{{color:var(--accent)}} .muted{{color:var(--muted);font-size:.9rem}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin:16px 0}}
.big{{font-size:1.3rem;font-weight:700;text-decoration:none}}
ul{{padding-left:1.2em}} li{{margin:.3em 0}}
footer{{margin-top:40px;border-top:1px solid var(--line);padding-top:12px;font-size:.88rem;color:var(--muted)}}
</style></head><body><main>
<h1>BTC 與總體經濟每日報告</h1>
<p class="muted">每天台北時間晚上自動更新。</p>
{latest_block}
<h2>歷史報告</h2>
<ul>
{items}
</ul>
<footer>本報告由 AI 自動產生，僅供資訊參考，不構成任何投資建議。數據可能有誤或延遲，請以原始來源為準。</footer>
</main></body></html>
"""
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
    fh.write(html)
print("index.html written;", len(files), "reports")
