#!/usr/bin/env python3
"""Build the game-only package for game portals (無料ゲームnet@ / たんげーむ).

Usage: python3 tools/portal.py [out_dir]   (default: portal/)
Takes embed.html + game.js, removes analytics, and adds a layout that fits
1168x657 and 800x600 without page scrolling. Writes the folder and a zip next to it.
"""
import pathlib, re, shutil, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else ROOT / "portal"
SITE = "https://ishiworks.net/manzai-gacha/?utm_source=freegamenet&utm_medium=referral&utm_campaign=portal"

CSS = """
/* game portal package */
html.embed .credit{display:flex;flex-wrap:wrap;gap:2px 14px;justify-content:space-between;text-align:left}
#busy{display:none}
html.embed .past li:nth-child(n+6){display:none}
@media(max-width:699px){html.embed .meters{width:100%}html.embed .log2{margin-top:12px}html.embed .band{padding-inline:14px}}
@media(min-width:700px) and (min-height:540px){
  html.embed,html.embed body{height:100%;overflow:hidden}
  html.embed body{display:flex;flex-direction:column}
  html.embed main{flex:1;min-height:0;display:flex;flex-direction:column}
  html.embed .view.on{flex:1;min-height:0;display:flex;flex-direction:column}
  html.embed .band{padding-inline:16px}
  html.embed .credit{padding:3px 16px 5px}

  html.embed #vStart>.red,html.embed #vGacha>.red{flex:1;min-height:0;display:flex;align-items:center;overflow:auto}
  html.embed #vStart .band,html.embed #vGacha .band{width:100%;max-width:1000px;margin:auto}
  html.embed .hero{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:40px;align-items:center}
  html.embed h1{font-size:clamp(52px,7vw,80px);margin-bottom:14px}
  html.embed .lead{font-size:18px;margin-bottom:18px}
  html.embed .hero .go{font-size:18px;min-height:52px;padding:0 32px}
  html.embed .log2{background:var(--paper);color:#1b1511;border-radius:14px;padding:16px 18px;max-height:300px;overflow:auto}
  html.embed .log2 .small{color:#6e625a}
  html.embed .pull{gap:36px}
  html.embed .pull .mekuri{font-size:44px;padding:18px 12px;max-height:9.5em}
  html.embed .cards{gap:10px;grid-template-columns:repeat(4,minmax(0,1fr))}
  html.embed .cards div{padding:10px 14px}
  html.embed .cards b{font-size:17px}

  html.embed #vGame .top{flex-wrap:nowrap}
  html.embed #vGame .meters{flex:0 1 470px}
  html.embed #vGame .meters div{font-size:12px}
  html.embed #vGame .yr{font-size:32px}
  html.embed #vGame .top .mekuri{font-size:14px;max-height:6em}
  html.embed #vGame>.band{flex:1;min-height:0;width:100%;padding-block:8px 2px}
  html.embed #vGame .fg{height:100%;grid-template-rows:auto auto auto minmax(0,1fr) auto 38px;gap:4px 16px}
  html.embed #vGame .stagebox{height:clamp(100px,20vh,140px)}
  html.embed #vGame .talkbox{height:100%;max-height:none;margin:4px 0;align-self:stretch;scrollbar-width:thin}
  html.embed #vGame .talkbox>*{flex:none}
  html.embed #vGame .bd{margin:0}
  html.embed #vGame #plan,html.embed #vGame #busy{grid-column:2;grid-row:1 / span 5;margin:0;max-height:100%;overflow:auto}
  html.embed #vGame #autoRow{grid-column:2;grid-row:6;align-self:end}
  html.embed #vGame #bdx{grid-row:5 / span 2}
  html.embed #vGame #plan[style*=none]+#busy{display:grid;place-content:center;height:100%;color:var(--mute);background:var(--panel);border-radius:10px}
  html.embed #vGame .arow{grid-template-columns:8em minmax(0,1fr) auto}
  html.embed #vGame .arow .nm span{display:block;white-space:nowrap}
  html.embed #vGame .planner .meter{margin-bottom:16px}
  html.embed #vGame .hint{display:block;font-size:12px;line-height:1.45;margin:6px 0;min-height:4.4em}
  html.embed #vGame .pm button{padding:0}
  html.embed #vGame .plan{grid-template-columns:minmax(0,1fr)}
  html.embed #vGame .plan button{padding:14px 16px}

  html.embed #vGame:has(#end.on) #busy{display:none!important}
  html.embed #vGame:has(#end.on)>.band{overflow:auto}
  html.embed #vGame:has(#end.on) .fg{height:auto;max-width:1000px}
  html.embed #end.on{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:28px;align-content:start;padding:16px 20px}
  html.embed #end.on>*{grid-column:1}
  html.embed #end.on>.shot{grid-column:2;grid-row:1 / span 12;margin:0}
  html.embed .shot img{width:auto;max-width:100%;max-height:calc(100vh - 190px)}
}
@media(min-width:700px) and (min-height:540px) and (max-height:639px),(min-width:700px) and (max-width:999px) and (min-height:540px){
  html.embed #vGame .planner .meter{height:46px;margin:2px 0 17px}
  html.embed #vGame .meter .tk.k4 span{display:none}
  html.embed #vGame .planner h3{margin:4px 0 1px}
  html.embed #vGame .arow{margin:2px 0;grid-template-columns:7.2em minmax(0,1fr) auto}
  html.embed #vGame .arow .nm span{font-size:10px;line-height:1.3}
  html.embed #vGame .hint{font-size:11px;line-height:1.4;margin:4px 0;min-height:4.2em}
  html.embed #vGame .styles{margin:3px 0}
  html.embed #vGame .stagebox{height:104px}
  html.embed #vGame .pp{width:24px;height:50px}
  html.embed #vGame .pp .h{width:19px;height:19px}
  html.embed #vGame .pp .b{top:16px}
  html.embed #vGame .mic{height:36px}
  html.embed #vGame .planner .btns button{min-height:34px}
}
@media(min-width:1000px) and (min-height:640px){
  html.embed #vGame .styles button span{display:block;font-size:11px}
  html.embed #vGame .hint{font-size:13px}
}
"""

TAIL = """<script>
/* keep the newest line of the talk in sight */
(function(){var t=document.getElementById("tb");new MutationObserver(function(){t.scrollTop=t.scrollHeight}).observe(t,{childList:true});new ResizeObserver(function(){t.scrollTop=t.scrollHeight}).observe(t)})();
</script>
"""


def sub(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a)
    return s.replace(a, b)


def build():
    s = (ROOT / "embed.html").read_text()
    s, n = re.subn(r'<script async src="https://www\.googletagmanager.*?</script>\n<script>window\.dataLayer.*?</script>\n', "", s, flags=re.S)
    assert n == 1
    s = sub(s, "</style>", CSS + "</style>")
    s = sub(s, "  </div></div>\n</section>\n\n<section class=\"view\" id=\"vGacha\">",
            '    <div class="log2"><h2>これまでのコンビ</h2><ol class="past" id="past"></ol></div>\n'
            "  </div></div>\n</section>\n\n<section class=\"view\" id=\"vGacha\">")
    s = sub(s, '<div class="panel" id="plan"></div>', '<div class="panel" id="plan"></div><div id="busy">1年が進んでいます…</div>')
    s, n = re.subn(r'<p class="credit">.*?</p>', '<p class="credit"><span>大会・コンビ・出来事はすべて架空です。非公式のファンゲームで、実在の大会や団体とは関係ありません。</span>'
                   f'<a href="{SITE}" target="_blank" rel="noopener">作者のサイト（ishiworks.net）</a></p>', s)
    assert n == 1
    s = sub(s, '<script src="game.js"></script>\n', '<script src="game.js"></script>\n' + TAIL)
    assert "googletagmanager" not in s and "adsbygoogle" not in s
    # every link that stays must be absolute
    assert not re.findall(r'<a [^>]*href="(?!https://)', s)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(s)
    for f in ("game.js", "favicon.svg"):
        shutil.copy(ROOT / f, OUT / f)
    z = OUT.with_name(OUT.name + ".zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in ("index.html", "game.js", "favicon.svg"):
            zf.write(OUT / f, f"manzai-gacha/{f}")
    print(z, z.stat().st_size, "bytes")


build()
