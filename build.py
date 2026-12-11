"""把 report.md 转成自包含的 GitHub Pages 单页站点。"""
from pathlib import Path
import html
import markdown

ROOT = Path(__file__).parent
src = (ROOT / "report.md").read_text(encoding="utf-8")

md = markdown.Markdown(
    extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"],
    extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}},
)
body = md.convert(src)


def build_toc(tokens, depth=0):
    out = []
    for t in tokens:
        if t["level"] > 3:
            continue
        out.append(
            f'<a class="toc-l{t["level"]}" href="#{html.escape(t["id"], quote=True)}">'
            f'{html.escape(t["name"])}</a>'
        )
        if t.get("children"):
            out.extend(build_toc(t["children"], depth + 1))
    return out


toc = "\n".join(build_toc(md.toc_tokens))

CSS = r"""
:root{--bg:#f6f8fb;--card:#ffffff;--text:#1e293b;--muted:#64748b;--line:#e2e8f0;
--accent:#2563eb;--accent-soft:#eff6ff;--warn:#b45309;--code:#f1f5f9;--shadow:0 1px 3px rgba(15,23,42,.06),0 12px 32px rgba(15,23,42,.05)}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
font-size:15.5px;line-height:1.85;-webkit-font-smoothing:antialiased}
.hero{background:radial-gradient(circle at 82% 15%,rgba(37,99,235,.45),transparent 42%),linear-gradient(125deg,#0b1220,#122243 55%,#0f2f5e);color:#fff;padding:64px 24px 58px;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:32px 32px;pointer-events:none}
.hero-in{max-width:1320px;margin:auto;position:relative;z-index:1}
.kicker{letter-spacing:.22em;font-size:12px;color:#93c5fd;text-transform:uppercase;font-weight:700;margin-bottom:14px}
h1.title{font-size:clamp(28px,4.2vw,44px);line-height:1.25;margin:0 0 14px;font-weight:800;letter-spacing:-.02em}
.subtitle{color:#cbd5e1;max-width:860px;margin:0 0 24px;font-size:16px;line-height:1.8}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.08);border-radius:999px;padding:6px 14px;font-size:13px;color:#e2e8f0}
.wrap{max-width:1320px;margin:0 auto;padding:36px 24px 80px;display:grid;grid-template-columns:250px minmax(0,1fr);gap:44px;align-items:start}
.sidebar{position:sticky;top:24px;max-height:calc(100vh - 48px);overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px 16px;box-shadow:var(--shadow)}
.sidebar h4{margin:0 0 14px;font-size:12px;letter-spacing:.16em;color:var(--muted);text-transform:uppercase}
.sidebar a{display:block;color:var(--muted);text-decoration:none;padding:5px 10px;border-radius:7px;font-size:13.5px;line-height:1.5;border-left:2px solid transparent}
.sidebar a:hover{background:var(--accent-soft);color:var(--accent)}
.sidebar a.toc-l3{padding-left:24px;font-size:12.5px;color:#94a3b8}
.sidebar a.active{background:var(--accent-soft);color:var(--accent);font-weight:600;border-left-color:var(--accent)}
article{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:38px 44px;box-shadow:var(--shadow);min-width:0}
article h2{font-size:25px;line-height:1.4;margin:56px 0 18px;padding-left:14px;border-left:4px solid var(--accent);letter-spacing:-.01em}
article h2:first-child{margin-top:0}
article h3{font-size:18.5px;margin:32px 0 12px;color:#0f172a}
article h4{font-size:16px;margin:24px 0 10px}
article p{margin:12px 0}
article strong{color:#0f172a}
article a{color:var(--accent);text-decoration:none;border-bottom:1px dotted var(--accent)}
article ul,article ol{padding-left:24px;margin:12px 0}
article li{margin:6px 0}
article hr{border:0;border-top:1px solid var(--line);margin:44px 0}
table{border-collapse:collapse;width:100%;margin:20px 0 24px;font-size:14px;display:block;overflow-x:auto;white-space:normal}
th,td{border:1px solid var(--line);padding:10px 13px;text-align:left;vertical-align:top;min-width:88px}
th{background:#f8fafc;font-weight:700;color:#0f172a;white-space:nowrap}
tbody tr:nth-child(even){background:#fbfcfe}
tbody tr:hover{background:var(--accent-soft)}
code{background:var(--code);padding:2px 6px;border-radius:5px;font-family:"SFMono-Regular",Consolas,"Liberation Mono",monospace;font-size:.9em;color:#b91c1c}
pre{background:#0f172a;color:#e2e8f0;padding:18px 20px;border-radius:10px;overflow-x:auto;line-height:1.7;margin:18px 0}
pre code{background:none;padding:0;color:inherit;font-size:13px}
blockquote{margin:18px 0;padding:12px 18px;border-left:3px solid #f59e0b;background:#fffbeb;color:#78350f;border-radius:0 8px 8px 0}
.footer{max-width:1320px;margin:0 auto 60px;padding:0 24px;color:var(--muted);font-size:13px;text-align:center}
.top{position:fixed;right:26px;bottom:26px;width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:var(--card);color:var(--accent);cursor:pointer;box-shadow:var(--shadow);font-size:18px;display:none;z-index:9}
.top.show{display:block}
.menubtn{display:none}
@media(max-width:960px){
.wrap{grid-template-columns:1fr;padding:20px 16px 60px;gap:18px}
.sidebar{position:static;max-height:none;display:none}
.sidebar.open{display:block}
.menubtn{display:inline-block;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.3);color:#fff;padding:7px 14px;border-radius:8px;cursor:pointer;margin-bottom:16px;font-size:13px}
article{padding:24px 20px}
.hero{padding:44px 18px 40px}
}
@media print{
.hero{background:#0f172a!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sidebar,.top,.menubtn{display:none!important}
.wrap{display:block;padding:0}
article{border:0;box-shadow:none;padding:0}
body{background:#fff;font-size:11pt}
article h2{break-after:avoid}table,pre{break-inside:avoid}
}
"""

JS = r"""
const links=[...document.querySelectorAll('.sidebar a')];
const sections=links.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
if('IntersectionObserver' in window){
 const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.remove('active'));const a=links.find(a=>a.getAttribute('href')==='#'+e.target.id);if(a){a.classList.add('active');a.scrollIntoView({block:'nearest'})}}})},{rootMargin:'-12% 0px -78% 0px'});
 sections.forEach(s=>io.observe(s));
}
const btn=document.querySelector('.top');
window.addEventListener('scroll',()=>btn.classList.toggle('show',window.scrollY>500),{passive:true});
btn.addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));
document.querySelector('.menubtn').addEventListener('click',()=>document.querySelector('.sidebar').classList.toggle('open'));
"""

html_out = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>工业制造：极限降本 · 工序消除 · 质量规则化</title>
<meta name="description" content="把制造成本拆解到材料、工艺、设备、能源四层，推演 90% 降本路线；用 DFMA 让三分之一工序消失；把历史质量事故转成可回归测试的生产检测规则。">
<meta property="og:title" content="工业制造：极限降本 · 工序消除 · 质量规则化">
<meta property="og:description" content="四层成本拆解 · 90% 降本量化推演 · DFMA 工序消除 · 质量事故规则化">
<meta property="og:type" content="article">
<style>{CSS}</style>
</head>
<body>
<header class="hero"><div class="hero-in">
  <div class="kicker">Industrial Manufacturing / Cost Engineering</div>
  <h1 class="title">工业制造：极限降本 · 工序消除 · 质量规则化</h1>
  <p class="subtitle">把制造成本拆解到材料、工艺、设备、能源四层，推演 90% 降本的可达边界；用 DFMA 让三分之一生产工序彻底消失；把历史质量事故转成可执行、可回归测试的生产检测规则。</p>
  <div class="chips"><span class="chip">2026-11-29</span><span class="chip">四层成本模型</span><span class="chip">DFMA</span><span class="chip">事故 → 规则</span><span class="chip">案例与量化推演</span></div>
  <button class="menubtn" type="button">目录</button>
</div></header>
<div class="wrap">
  <nav class="sidebar"><h4>目录</h4>{toc}</nav>
  <article>{body}</article>
</div>
<div class="footer">研究笔记 · 数据口径与证据边界见报告第六节 · <a href="report.md">查看原始 Markdown</a></div>
<button class="top" type="button" aria-label="回到顶部">↑</button>
<script>{JS}</script>
</body>
</html>
"""
(ROOT / "index.html").write_text(html_out, encoding="utf-8")
print("written:", ROOT / "index.html", len(html_out), "chars")
