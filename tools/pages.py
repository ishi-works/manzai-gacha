"""Generate the text pages (about, data, privacy, contact) for 漫才ガチャ."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
U = "https://ishiworks.net/manzai-gacha/"
GAME = "漫才ガチャ"

CSS = """:root{color-scheme:light dark;--bg:light-dark(#fffdf8,#14100e);--ink:light-dark(#1b1511,#f3ece4);--mute:light-dark(#6e625a,#a99c92);--line:light-dark(#eadfd3,#2e2520);--ver:#d42a1c;--ver2:light-dark(#a51d12,#ff6a55)}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.85 "Zen Kaku Gothic New","Hiragino Sans","Yu Gothic",sans-serif}
header{background:var(--ver);color:#fff;padding:14px max(5vw,16px)}header a{color:#fff;font-weight:700;text-decoration:none}
main{max-width:780px;margin:0 auto;padding:24px 18px 60px}a{color:var(--ver2)}
h1{font-size:30px;line-height:1.3;margin:8px 0 18px}h2{font-size:21px;margin:34px 0 8px;border-bottom:2px solid var(--ver);padding-bottom:4px}h3{font-size:17px;margin:22px 0 4px}
.pr{border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:10px 0;font-weight:700}.prl{display:inline-block;font-size:11px;border:1px solid var(--mute);color:var(--mute);border-radius:4px;padding:0 5px;margin-right:8px;vertical-align:2px}.lead{font-size:17px}.note{font-size:13px;color:var(--mute)}
table{width:100%;border-collapse:collapse;font-size:15px;margin:10px 0}th,td{border-bottom:1px solid var(--line);padding:7px 6px;text-align:left;vertical-align:top}th{font-weight:700}td.n,th.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.tw{overflow-x:auto}.bar{display:inline-block;height:12px;background:var(--ver);border-radius:3px;vertical-align:middle}.cta{display:inline-block;background:var(--ver);color:#fff;text-decoration:none;font-weight:700;border-radius:10px;padding:10px 22px;margin:8px 0}
nav.links{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;margin-top:40px;padding-top:16px;border-top:1px solid var(--line)}"""

NAV = ('<nav class="links"><a href="./">ゲームで遊ぶ</a><a href="about.html">遊び方と仕組み</a>'
       '<a href="data.html">M-1のエントリー数と優勝確率</a><a href="simulation.html">100万回まわした結果</a><a href="kessei.html">M-1は結成何年目が強い？</a><a href="yusho.html">M-1で優勝できる確率</a><a href="privacy.html">プライバシーポリシー</a>'
       '<a href="contact.html">運営者・お問い合わせ</a><a href="/">ほかの作品</a></nav>')


SIM = """
<p class="lead">芸人人生ゲーム「漫才ガチャ」を、コンピューターで<b>100万回</b>遊ばせてみました。優勝できたのは何組か、何年目に勝つのか、何年目に解散するのか、ガチャで引いた何が結果を分けるのかを、数字でまとめます。</p>
<p class="note">2026年12月12日に、公開中のゲームと同じプログラムで集計しました。この日から、ゲームの確率は<a href="kessei.html">実際のM-1の戦績</a>に合わせています（1年ごとの勝ち上がりやすさと、翌年も出場を続ける割合の両方）。乱数を使うので、もう一度まわすと細かい数字は少し変わります。ゲームの大会や出来事はすべて架空です。</p>

<h2>集計のしかた</h2>
<ul>
<li>ゲームの最初のガチャ（入口・出身・相方・ネタ力・掛け合い・華・実家の太さ）を、ふつうに遊ぶときと同じ確率で100万回引きました。</li>
<li>毎年の作戦は「ネタを書く」「劇場に出る」を中心に、ときどき「SNS・動画」を選ぶ混ぜ方にしました。お金が大きく赤字のときだけ「バイトを増やす」にしています。</li>
<li>「分かれ道」の選択は、毎回ランダムに選びました。</li>
<li>1組ごとに、優勝・解散・結成15年のどれかで終わるまで続けました。</li>
</ul>

<h2>100万組の最高成績</h2>
<p>100万組のうち、優勝できたのは<b>961組（0.10%）</b>でした。だいたい<b>1,000組に1組</b>です。決勝まで行けたのは1.3%で、8割以上のコンビは2回戦より先に進めないまま終わります。</p>
<div class="tw"><table>
<tr><th>最高成績</th><th class="n">割合</th></tr>
<tr><td>1回戦で敗退</td><td class="n">43.1%</td></tr>
<tr><td>2回戦</td><td class="n">38.5%</td></tr>
<tr><td>3回戦</td><td class="n">8.4%</td></tr>
<tr><td>準々決勝</td><td class="n">7.1%</td></tr>
<tr><td>準決勝</td><td class="n">1.6%</td></tr>
<tr><td>決勝</td><td class="n">0.9%</td></tr>
<tr><td>最終決戦</td><td class="n">0.3%</td></tr>
<tr><td><b>優勝</b></td><td class="n"><b>0.10%</b></td></tr>
</table></div>
<p>そして<b>97.7%</b>のコンビが、15年を待たずに解散しました。結成15年のラストイヤーまでたどり着けるのは、約2%です。</p>

<h2>実際のM-1と比べると</h2>
<p>実際のM-1グランプリの記録（2015〜2025年）から、プロのコンビ1組が一生のうちに優勝する確率を推計すると、<b>約0.05〜0.14%</b>、一度でも決勝に進む確率は約0.5〜1.4%でした。ゲームの0.10%と1.3%は、この範囲に入っています。</p>
<p>結成15年目まで出場を続けるコンビも、実際は約2%です。くわしい数字は<a href="kessei.html">M-1は結成何年目が強い？</a>と<a href="yusho.html">M-1で優勝できる確率は？</a>にまとめています。</p>

<h2>解散するのは何年目？</h2>
<p>解散した97万6,800組を、解散した年で分けました。</p>
<div class="tw"><table>
<tr><th>結成何年目</th><th class="n">解散した割合</th></tr>
<tr><td>1年目</td><td class="n">29.1%</td></tr>
<tr><td>2〜5年目</td><td class="n">52.7%</td></tr>
<tr><td>6〜10年目</td><td class="n">15.4%</td></tr>
<tr><td>11〜15年目</td><td class="n">2.8%</td></tr>
</table></div>
<p>いちばん多いのは<b>1年目</b>で、解散したコンビの3組に1組近くが、最初の大会のあとで辞めています。1回戦で敗退した年ほど、翌年に辞めるコンビが多くなるように作っています（実際のM-1でも、1回戦で敗退したコンビが翌年も出場するのは約6割です）。</p>

<h2>優勝するのは何年目？</h2>
<p>優勝した961組を、優勝した年で分けました。</p>
<div class="tw"><table>
<tr><th>結成何年目</th><th class="n">優勝した組数</th></tr>
<tr><td>1〜5年目</td><td class="n">75組（7.8%）</td></tr>
<tr><td>6〜10年目</td><td class="n">275組（28.6%）</td></tr>
<tr><td>11〜12年目</td><td class="n">211組（22.0%）</td></tr>
<tr><td>13年目</td><td class="n">121組（12.6%）</td></tr>
<tr><td>14年目</td><td class="n">155組（16.1%）</td></tr>
<tr><td>15年目（ラストイヤー）</td><td class="n">124組（12.9%）</td></tr>
</table></div>
<p>いちばん多いのは<b>14年目</b>で、結成10年目以降の優勝が全体の<b>71%</b>を占めました。実際のM-1でも、2015〜2025年の優勝11回のうち6回は結成10年以上のコンビです。</p>
<p>はじめて決勝に進んだ年で見ると、10年目までが63%、13〜15年目が21%でした。</p>

<h2>結果をいちばん分けるのは「才能の星」</h2>
<p>ガチャでは、ネタ力・掛け合い・華の3つに、それぞれ星が1〜5個つきます。3つの星の合計で分けると、差がはっきり出ました。</p>
<div class="tw"><table>
<tr><th>星の合計</th><th class="n">コンビの割合</th><th class="n">優勝</th><th class="n">決勝進出</th><th class="n">解散</th></tr>
<tr><td>3〜6</td><td class="n">16%</td><td class="n">0組</td><td class="n">0.0%</td><td class="n">99.9%</td></tr>
<tr><td>7〜9</td><td class="n">42%</td><td class="n">4組</td><td class="n">0.0%</td><td class="n">99.5%</td></tr>
<tr><td>10〜12</td><td class="n">34%</td><td class="n">0.03%</td><td class="n">1.1%</td><td class="n">96.8%</td></tr>
<tr><td>13〜15</td><td class="n">8%</td><td class="n"><b>1.04%</b></td><td class="n"><b>11.4%</b></td><td class="n">87.6%</td></tr>
</table></div>
<p>星の合計が13以上のコンビは、全体の8%しかいません。それでも<b>優勝したコンビの88%</b>を占めました。星が9以下だと、100万回のうち優勝は4組だけです。引き直しを3回まで使えるのは、このためです。</p>

<h2>入口と出身は、少しだけ関係する</h2>
<div class="tw"><table>
<tr><th>入口</th><th class="n">優勝</th><th class="n">決勝進出</th><th class="n">解散</th></tr>
<tr><td>大学のお笑いサークル</td><td class="n">0.14%</td><td class="n">1.7%</td><td class="n">97.3%</td></tr>
<tr><td>NSC大阪</td><td class="n">0.11%</td><td class="n">1.6%</td><td class="n">97.5%</td></tr>
<tr><td>ほかの事務所の養成所</td><td class="n">0.09%</td><td class="n">1.1%</td><td class="n">97.9%</td></tr>
<tr><td>NSC東京</td><td class="n">0.08%</td><td class="n">1.2%</td><td class="n">97.9%</td></tr>
<tr><td>フリー・地下ライブ</td><td class="n">0.06%</td><td class="n">0.9%</td><td class="n">97.8%</td></tr>
</table></div>
<p>ゲームでは、大学のお笑いサークルはネタ力、NSC大阪は掛け合いに少しおまけがつきます。そのぶん少し有利で、差は最大2倍ほどです。出身地では、大阪が優勝0.12%、首都圏のほかが0.07%でした。実家の太さ（最初のお金）は、多い組が0.10%、少ない組が0.09%と、ほとんど差がありません。</p>

<h2>毎年の作戦で、どれだけ変わる？</h2>
<p>15年間ずっと同じ作戦を選び続けた場合も、30万回ずつ試しました（お金が大きく赤字の年だけは「バイトを増やす」にしています）。</p>
<div class="tw"><table>
<tr><th>作戦</th><th class="n">優勝</th><th class="n">決勝進出</th><th class="n">解散</th></tr>
<tr><td>ネタを書きまくる</td><td class="n">0.10%</td><td class="n">1.2%</td><td class="n">98.2%</td></tr>
<tr><td>（混ぜて選ぶ）</td><td class="n">0.10%</td><td class="n">1.3%</td><td class="n">97.7%</td></tr>
<tr><td>劇場に出まくる</td><td class="n">0.09%</td><td class="n">1.3%</td><td class="n">97.3%</td></tr>
<tr><td>SNS・動画に力を入れる</td><td class="n">0.06%</td><td class="n">1.1%</td><td class="n">97.9%</td></tr>
<tr><td>バイトを増やす</td><td class="n">0.03%</td><td class="n">0.7%</td><td class="n">97.6%</td></tr>
</table></div>
<p>「ネタを書きまくる」と「劇場に出まくる」がほぼ同じくらい強く、「バイトを増やす」は優勝が3分の1以下になりました。選んだ作戦によって、その年に起きやすい出来事も変わります（劇場なら劇場の出来事、SNSならネットや番組の出来事）。</p>

<h2>まとめ</h2>
<ul>
<li>優勝できるのは約0.1%（1,000組に1組）。実際のM-1から推計した確率と同じくらい。</li>
<li>97.7%のコンビが解散し、いちばん多いのは1年目。ラストイヤーまで残るのは約2%。</li>
<li>優勝は14年目が最多で、結成10年目以降に7割が集中する。</li>
<li>結果をいちばん分けるのは、ガチャで引いた才能の星。合計13以上なら、優勝率は約1%まで上がる。</li>
</ul>
<p><a class="cta" href="./">漫才ガチャで自分のコンビを試す</a></p>

<h2>本物の決勝を見返す</h2>
<p>実際の大会の決勝は、多くがDVDになっています。</p>
<div class="pr"><span class="prl">PR</span><a href="https://rpx.a8.net/svt/ejp?a8mat=4BILT0+3U4L4I+2HOM+BW8O1&rakuten=y&a8ejpredirect=http%3A%2F%2Fhb.afl.rakuten.co.jp%2Fhgc%2F0ea62065.34400275.0ea62066.204f04c0%2Fa26120895648_4BILT0_3U4L4I_2HOM_BW8O1%3Fpc%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F%26m%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F" rel="nofollow sponsored noopener" target="_blank">歴代のM-1グランプリDVDを楽天市場で見る</a><img border="0" width="1" height="1" src="https://www10.a8.net/0.gif?a8mat=4BILT0+3U4L4I+2HOM+BW8O1" alt=""></div>
"""


def page(slug, title, desc, body, extra=None, h1=None):
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": GAME, "item": U},
        {"@type": "ListItem", "position": 2, "name": title, "item": U + slug}]}
    extra_ld = ("\n<script type=\"application/ld+json\">" + json.dumps(extra, ensure_ascii=False) + "</script>") if extra else ""
    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜{GAME}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{U}{slug}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta property="og:type" content="article">
<meta property="og:url" content="{U}{slug}">
<meta property="og:title" content="{title}｜{GAME}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{U}og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>{extra_ld}
<script async src="https://www.googletagmanager.com/gtag/js?id=G-WRWCQLC3NX"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}(function(){{try{{var k="iw_notrack",q=location.search;if(/[?&]notrack=1/.test(q))localStorage.setItem(k,"1");if(/[?&]notrack=0/.test(q))localStorage.removeItem(k);if(location.hostname!=="ishiworks.net"||localStorage.getItem(k)==="1")window["ga-disable-G-WRWCQLC3NX"]=true}}catch(e){{}}}})();gtag("js",new Date());gtag("config","G-WRWCQLC3NX");</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6886239413739998" crossorigin="anonymous"></script>
</head>
<body>
<header><a href="./">← {GAME}（ゲーム）</a></header>
<main>
<h1>{h1 or title}</h1>
{body.strip()}
{NAV}
<p class="others" style="font-size:13px;margin:10px 0 0">ほかの作品：<a href="/ningen-ni-naru-made/">人間になるまで</a> ・ <a href="/ad-escape/">この広告、閉じられる？</a> ・ <a href="/akari/">灯をとりもどせ</a></p>
<p class="note">© 2026 ishi-works</p>
</main>
</body>
</html>
"""
    (ROOT / slug).write_text(html, encoding="utf-8")


ABOUT = """
<p class="lead">「漫才ガチャ」は、漫才コンビの芸人人生を1年ずつ生きるブラウザゲームです。才能や入口はガチャで決まり、人生ゲームのような出来事と分かれ道を越えながら、年末の漫才グランプリで優勝を目指します。無料で、登録もいりません。</p>
<p><a class="cta" href="./">ゲームで遊ぶ</a></p>

<h2>遊び方</h2>
<ol>
<li>「ガチャを回す」で、コンビ名、入口、出身、相方との出会い、結成時の年齢、才能（ネタ力・掛け合い・華を★1〜5）、実家の太さが決まります。気に入らなければ3回まで引き直せます。</li>
<li>毎年、1年の12か月を4つの過ごし方に割り振ります。<b>ネタを書く</b>（ネタ力が伸びるがお金が減る）、<b>劇場に出る</b>（掛け合いとやる気が伸びる）、<b>バイト</b>（お金が増えるがネタは鈍る）、<b>SNS・動画</b>（華と知名度が伸びる）。1つに全部つぎ込むより、少し分けたほうがわずかに伸びます。</li>
<li>割り振りを動かすと<b>実力メーター</b>が動き、その作戦なら何回戦くらいまで行けそうかが見えます。12月の大会に持っていくネタも、<b>安定ネタ</b>（ブレが小さい）、<b>いつものネタ</b>、<b>勝負ネタ</b>（大ウケか大スベリ。スベるとやる気が下がる）から選びます。</li>
<li>1年のあいだに、芸人としての出来事と、私生活の出来事が起き、舞台の二人が掛け合いで話します。多く月を使った過ごし方の出来事ほど起きやすくなります。年によっては「分かれ道」が現れ、2つの選択肢から選びます。</li>
<li>年末には漫才グランプリが開かれ、1回戦・2回戦・3回戦・準々決勝・準決勝・決勝・最終決戦と勝ち上がります。負けた年は「なぜそこで負けたか」が、ネタ力・掛け合い・華・年数・本番の出来の内訳で表示されます。結果は1年1枚の手札として15年分たまっていきます。</li>
<li>優勝するか、コンビを解散するか、結成15年のラストイヤーが終わるとゲーム終了です。最後に「その後の人生」が表示され、結果をLINEやXで共有できます。</li>
</ol>
<p>「おまかせで最後まで」を押すと、12か月の使い方、持っていくネタ、分かれ道を自動で選んで最後まで進みます。</p>

<h2>分かれ道の例</h2>
<ul>
<li>相方と大ゲンカした。自分から謝るか、本音でぶつかるか。</li>
<li>バイト先の店長に「社員にならないか」と誘われた。</li>
<li>別の事務所から移籍の誘いが来た。</li>
<li>東京に拠点を移すか、地元の劇場に残るか。</li>
<li>大物の先輩から番組のロケに誘われた。ただし大会の時期と重なる。</li>
<li>恋人に「そろそろ将来のこと、考えてる？」と聞かれた。</li>
<li>相方が「ピンでやってみたい」と言い出した。</li>
<li>来年はラストイヤー。すべてを懸けるか、いつも通りにやるか。</li>
</ul>

<h2>大会の勝ち上がりの仕組み</h2>
<p>コンビの実力は、ネタ力・掛け合い・華・芸歴・知名度から計算します。大会では、その年の調子（運）と各回戦の出来が加わり、回戦ごとの合格ラインを超えると次に進めます。準決勝で敗れても、まれに敗者復活戦から決勝に進めます。決勝では最終決戦に残り、さらに勝ち抜くと優勝です。</p>
<p>芸歴が長くなるほど実力は伸びやすいですが、やる気が尽きると解散してしまいます。1回戦や2回戦で負け続けると、やる気は年々減りやすくなります。お金が尽きると借金がふくらみ、やる気にも響きます。</p>

<h2>どれくらいの確率で優勝できる？</h2>
<p>過ごし方と分かれ道をランダムに選んで100万回遊んだときの結果です（2026年12月12日の版。1年ごとの勝ち上がりやすさと、翌年も出場を続ける割合は、<a href="kessei.html">実際のM-1の結成年数ごとの戦績</a>に合わせています）。</p>
<div class="tw"><table>
<thead><tr><th>1回の芸人人生で一度でも</th><th class="n">確率</th></tr></thead>
<tbody>
<tr><td>2回戦に進む</td><td class="n">約57%</td></tr>
<tr><td>3回戦に進む</td><td class="n">約18%</td></tr>
<tr><td>準々決勝に進む</td><td class="n">約10%</td></tr>
<tr><td>準決勝に進む</td><td class="n">約3%</td></tr>
<tr><td>決勝に進む</td><td class="n">約1.3%</td></tr>
<tr><td>最終決戦に残る</td><td class="n">約0.4%</td></tr>
<tr><td>優勝する</td><td class="n">約0.1%</td></tr>
<tr><td>（解散で終わる）</td><td class="n">約98%</td></tr>
</tbody></table></div>
<p>一生分の確率も、実際のM-1の記録から推計した値（優勝は約0.05〜0.14%、決勝は約0.5〜1.4%）と同じくらいです。実際の大会は1万組以上がエントリーし、優勝するのは1組だけです。くわしくは<a href="data.html">M-1のエントリー数と優勝確率</a>をご覧ください。</p>

<h2>よくある質問</h2>
<h3>M-1グランプリの公式ゲームですか？</h3>
<p>いいえ、非公式のファンゲームです。ゲームに出てくる大会・コンビ・出来事はすべて架空で、大会の仕組みや進出数を実在の大会から参考にしています。M-1グランプリ事務局や関係各社とは関係ありません。</p>
<h3>実在の芸人は出てきますか？</h3>
<p>出てきません。コンビ名は単語の組み合わせで自動的に作っています。</p>
<h3>入口の「NSC」とは？</h3>
<p>お笑いの大手事務所が運営する養成所です。ゲームでは、入口によって最初の才能に少し差がつきます（たとえば大学のお笑いサークル出身はネタ力が少し高め）。</p>
<h3>データは保存されますか？</h3>
<p>これまでのコンビの結果（コンビ名・芸歴・最高成績）だけを、お使いのブラウザに保存します。サーバーには送りません。</p>
"""

DATA = """
<p class="lead">M-1グランプリには毎年1万組以上の漫才師がエントリーし、優勝できるのは1組だけです。エントリー数の推移、各回戦に進めるコンビの数、優勝する確率をまとめました。</p>
<p>このページは、年末の漫才グランプリを目指す芸人人生ゲーム<a href="./">「漫才ガチャ」</a>（非公式）で参考にした数字の出典も兼ねています。</p>

<h2>M-1グランプリ2026の日程</h2>
<div class="tw"><table>
<thead><tr><th>段階</th><th>日程</th></tr></thead>
<tbody>
<tr><td>準々決勝</td><td>2026年11月18日（水）</td></tr>
<tr><td>準決勝</td><td>2026年12月3日（木）　東京・NEW PIER HALL</td></tr>
<tr><td>敗者復活戦</td><td>2026年12月20日（日）15:00〜18:30（生放送）</td></tr>
<tr><td>決勝</td><td>2026年12月20日（日）18:30〜22:10（ABCテレビ・テレビ朝日系で生放送）</td></tr>
</tbody></table></div>

<h2>M-1グランプリ2026の決勝進出者</h2>
<p>12月3日の準決勝で、決勝に進む9組が決まりました（発表順）。これに12月20日の敗者復活戦を勝ち上がった1組が加わり、10組で優勝を争います。</p>
<div class="tw"><table>
<thead><tr><th>コンビ</th><th>所属</th><th>決勝進出</th></tr></thead>
<tbody>
<tr><td>ジョックロック</td><td>吉本興業</td><td>2年ぶり2回目</td></tr>
<tr><td>ヤーレンズ</td><td>ケイダッシュステージ</td><td>4回目・ラストイヤー</td></tr>
<tr><td>豪快キャプテン</td><td>吉本興業</td><td></td></tr>
<tr><td>空前メテオ</td><td>吉本興業</td><td>初の準決勝から決勝へ</td></tr>
<tr><td>しんみ</td><td>プロダクション人力舎</td><td>ピン芸人2人によるユニット</td></tr>
<tr><td>ダンビラムーチョ</td><td>吉本興業</td><td>3年ぶり2回目・ラストイヤー</td></tr>
<tr><td>ミキ</td><td>吉本興業</td><td>8年ぶり</td></tr>
<tr><td>アインシュタイン</td><td>吉本興業</td><td>初・ラストイヤー</td></tr>
<tr><td>真空ジェシカ</td><td>プロダクション人力舎</td><td>6回目</td></tr>
</tbody></table></div>
<p>9組のうち3組が、結成15年目の「ラストイヤー」です。アインシュタインはラストイヤーで初めて決勝に進みました。決勝の司会は今田耕司さんと上戸彩さん、優勝賞金は1,000万円です。</p>
<p>敗者復活戦は、準決勝で敗れた21組が7組ずつ3ブロックに分かれて4分の漫才を披露し、観客の投票で各ブロックの1組を選び、最後に芸人の審査員が決勝に進む1組を選びます。</p>
<p class="note">出典：<a href="https://www.crank-in.net/news/195447/1" target="_blank" rel="noopener">クランクイン！（2026年12月4日）</a>。表の所属は記事の表記によります（表記のない組は吉本興業）。</p>

<h2>M-1で優勝する確率は？</h2>
<p>2026年はエントリーが12,663組で、優勝は1組です。単純に割ると<b>約1万2,663分の1（約0.008%）</b>です。決勝に進める10組に入る確率でも、約1,266分の1（約0.08%）になります。</p>
<p>ただし、エントリーにはアマチュアや、その年だけ組んだコンビも多く含まれます。プロとして何年も挑み続けるコンビに限れば確率は上がりますが、それでも決勝に一度も進めないまま結成15年を迎えるコンビがほとんどです。</p>
<p><a class="cta" href="./">ゲームで優勝を目指してみる</a></p>


<h2>エントリー数の移り変わり</h2>
<p>エントリーは年々増えていて、2024年に初めて1万組を超えました。</p>
<div class="tw"><table>
<thead><tr><th>年</th><th class="n">エントリー数</th><th>メモ</th></tr></thead>
<tbody>
<tr><td>2001年</td><td class="n">1,603組</td><td>第1回</td></tr>
<tr><td>2017年</td><td class="n">4,094組</td><td></td></tr>
<tr><td>2021年</td><td class="n">6,017組</td><td>当時の過去最多</td></tr>
<tr><td>2022年</td><td class="n">7,261組</td><td>1年での増加数も過去最多</td></tr>
<tr><td>2024年</td><td class="n">10,330組</td><td>初めて5桁に</td></tr>
<tr><td>2025年</td><td class="n">11,521組</td><td></td></tr>
<tr><td>2026年</td><td class="n">12,663組</td><td>過去最多</td></tr>
</tbody></table></div>
<p class="note">報道にもとづく数字です。掲載していない年は、確かめられた数字が見つからなかったためです。</p>

<h2>どこまで進めるか（例年の目安）</h2>
<div class="tw"><table>
<thead><tr><th>段階</th><th class="n">進出するコンビ</th><th>ゲームでの扱い</th></tr></thead>
<tbody>
<tr><td>1回戦</td><td class="n">約1万2,000組</td><td>アマチュアも含めて誰でも出場</td></tr>
<tr><td>3回戦</td><td class="n">約400組</td><td>2024年の報道より</td></tr>
<tr><td>準々決勝</td><td class="n">約100〜130組</td><td>シードのコンビを含む</td></tr>
<tr><td>準決勝</td><td class="n">約30組</td><td></td></tr>
<tr><td>決勝</td><td class="n">10組</td><td>準決勝から9組＋敗者復活戦から1組</td></tr>
<tr><td>最終決戦</td><td class="n">3組</td><td>決勝の上位3組</td></tr>
<tr><td>優勝</td><td class="n">1組</td><td></td></tr>
</tbody></table></div>
<p>2回戦に進む数は、まとまった公表が見つからなかったため載せていません。出場できるのは結成15年以内のコンビで、ゲームでも結成15年目を「ラストイヤー」としています。</p>

<h2>実際の大会とゲームの違い</h2>
<ul>
<li>ゲームの主人公は、プロとして芸人人生を始めたコンビです。実際のエントリーには、アマチュアや、その年だけ組んだコンビも多く含まれます。</li>
<li>実際に1組が優勝する確率は、2026年のエントリー数で割ると約1万2,663分の1（約0.008%）です。ゲームでは、1組が一生のうちに優勝する確率を、実際のM-1の記録から推計した値に合わせて約0.1%にしています。</li>
<li>同じコンビは毎年挑戦できるので、1組のコンビが15年のうちに優勝する確率は約0.05〜0.14%になります（<a href="yusho.html">M-1で優勝できる確率は？</a>）。</li>
<li>出来事や分かれ道、解散の起こりやすさはゲームとしての調整で、統計にもとづくものではありません。</li>
</ul>

<h2>M-1グランプリのよくある疑問</h2>
<h3>出場の条件は？</h3>
<p>結成15年以内の2人以上のコンビ・グループなら、プロでもアマチュアでも出場できます。15年目は「ラストイヤー」と呼ばれます。</p>
<h3>決勝には何組が出る？</h3>
<p>準決勝を勝ち抜いた9組と、敗者復活戦を勝ち上がった1組の、計10組です。決勝のファーストラウンドで上位3組が最終決戦に進み、優勝が決まります。</p>
<h3>敗者復活戦とは？</h3>
<p>準決勝で敗れたコンビが決勝当日にもう一度ネタを披露し、勝ち上がった1組だけが決勝に進める仕組みです。</p>
<h3>エントリーはどれくらい増えている？</h3>
<p>第1回の2001年は1,603組でした。2024年に初めて1万組を超え、2026年は過去最多の12,663組です。</p>

<h2>過去の大会を見返す</h2>
<p>過去の大会を見返したい人へ。M-1グランプリは、2001年の第1回をはじめ、多くの大会の決勝がDVDになっています。</p>
<div class="pr"><span class="prl">PR</span><a href="https://rpx.a8.net/svt/ejp?a8mat=4BILT0+3U4L4I+2HOM+BW8O1&rakuten=y&a8ejpredirect=http%3A%2F%2Fhb.afl.rakuten.co.jp%2Fhgc%2F0ea62065.34400275.0ea62066.204f04c0%2Fa26120895648_4BILT0_3U4L4I_2HOM_BW8O1%3Fpc%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F%26m%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F" rel="nofollow sponsored noopener" target="_blank">歴代のM-1グランプリDVDを楽天市場で見る</a><img border="0" width="1" height="1" src="https://www10.a8.net/0.gif?a8mat=4BILT0+3U4L4I+2HOM+BW8O1" alt=""></div>

<p>結成年数ごとの勝ち上がりは<a href="kessei.html">M-1は結成何年目が強い？2015〜2025年の公式戦績を集計</a>にまとめています。</p>

<h2>出典</h2>
<ul>
<li><a href="https://natalie.mu/owarai/news/496393" target="_blank" rel="noopener">「M-1グランプリ」エントリー総数が過去最多を更新、1年での増加数も歴代最高</a>（お笑いナタリー、2022年）</li>
<li><a href="https://natalie.mu/owarai/news/646328" target="_blank" rel="noopener">「M-1グランプリ2025」準々決勝進出者の発表</a>（お笑いナタリー、2025年）</li>
<li><a href="https://www.oricon.co.jp/news/2415761/full/" target="_blank" rel="noopener">M-1グランプリ2025 エントリー数の報道</a>（ORICON NEWS）</li>
<li><a href="https://tinpanblog.com/?p=72441" target="_blank" rel="noopener">M-1グランプリ2026 1回戦の結果まとめ</a>（2026年のエントリー数 12,663組）</li>
<li><a href="https://www.crank-in.net/news/195447/1" target="_blank" rel="noopener">M-1グランプリ2026 決勝進出者の発表</a>（クランクイン！、2026年12月4日）</li>
<li><a href="https://tinpanblog.com/?p=83524" target="_blank" rel="noopener">M-1グランプリ2026 決勝・敗者復活・準決勝の日程</a></li>
</ul>
<p class="note">「M-1グランプリ」は、M-1グランプリ事務局が主催する大会の名称です。本サイトは非公式で、主催者とは関係ありません。</p>
"""

PRIVACY = """
<p>「漫才ガチャ」（以下「本サイト」）は、ishiworks.net（以下「運営者」）が運営しています。本サイトでの情報の扱いについて、次のとおり定めます。</p>
<h2>1. 本サイトが保存する情報</h2>
<p>本サイトは会員登録やログインがなく、氏名やメールアドレスなどの個人情報を集めません。これまでに遊んだコンビの結果（コンビ名・芸歴・最高成績・日付）だけを、お使いのブラウザ内（localStorage）に保存します。この情報は運営者のサーバーには送られず、ブラウザのデータを消去すると削除されます。</p>
<h2>2. 外部サービスの利用</h2>
<ul>
<li><b>Google Fonts</b>：文字の表示に Google のフォント配信を使っています。フォントを読み込む際、IPアドレスなどが Google に送られます。</li>
<li><b>GitHub Pages</b>：本サイトは GitHub のサービス上で公開されています。アクセス時の情報は GitHub が処理します。</li>
<li><b>SNSでの共有</b>：共有ボタンを押すと、LINE・X の共有画面に移動します。移動先での情報の扱いは、各サービスのポリシーに従います。</li>
</ul>
<h2>3. 広告について</h2>
<p>本サイトでは、第三者配信の広告サービス「Google アドセンス」を利用することがあります。広告配信事業者は、ユーザーの興味に応じた広告を表示するため、Cookie を使用することがあります。</p>
<p>Google などの第三者配信事業者は Cookie を使い、ユーザーが本サイトや他のサイトに過去にアクセスした情報にもとづいて広告を配信します。Google が広告 Cookie を使うことで、Google やそのパートナーは、本サイトや他のサイトへのアクセス情報にもとづいて適切な広告を表示できます。</p>
<p>パーソナライズ広告は、<a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google の広告設定</a>で無効にできます。また、<a href="https://www.aboutads.info/" target="_blank" rel="noopener">www.aboutads.info</a> で、第三者配信事業者の Cookie を無効にできます。Google による情報の扱いについては、<a href="https://policies.google.com/technologies/partner-sites?hl=ja" target="_blank" rel="noopener">Google のポリシー</a>をご覧ください。</p>
<p>本サイトは、A8.net、もしもアフィリエイトなどのアフィリエイトプログラムに参加しています。紹介した商品やサービスのリンクから購入や申し込みがあった場合、運営者が紹介料を受け取ることがあります。アフィリエイトのリンクには「PR」と表示します。</p>
<p>本サイトはアフィリエイト広告（Amazonアソシエイト含む）を掲載しています。Amazonのアソシエイトとして、本サイトは適格販売により収入を得ています。</p>
<h2>4. アクセス解析について</h2>
<p>本サイトでは、Google が提供するアクセス解析ツール「Google アナリティクス」を利用しています。Google アナリティクスは、訪問者の利用状況（見たページ、滞在時間、おおよその地域、使っている端末など）を把握するために Cookie を使い、個人を特定しない形でデータを集めます。</p>
<p>集めたデータは、Google のプライバシーポリシーにもとづいて管理されます。くわしくは<a href="https://marketingplatform.google.com/about/analytics/terms/jp/" target="_blank" rel="noopener">Google アナリティクス利用規約</a>と、<a href="https://policies.google.com/technologies/partner-sites?hl=ja" target="_blank" rel="noopener">Google によるデータの使用</a>をご覧ください。ブラウザの設定で Cookie を無効にするか、<a href="https://tools.google.com/dlpage/gaoptout?hl=ja" target="_blank" rel="noopener">Google アナリティクス オプトアウト アドオン</a>を使うと、データの収集を止められます。</p>
<h2>5. 免責事項</h2>
<p>本サイトの大会・コンビ・出来事はすべて架空です。実在の大会の数字は報道にもとづく目安で、正確さを保証するものではありません。本サイトの利用によって生じた損害について、運営者は責任を負いません。</p>
<h2>6. 改定</h2>
<p>このポリシーは、必要に応じて改定します。改定後の内容は、このページに掲載した時点から適用されます。</p>
<p class="note">制定日：2026年12月8日</p>
"""

CONTACT = """
<h2>運営者</h2>
<p>ishiworks.net</p>
<h2>お問い合わせ</h2>
<p>ご意見、不具合の報告、データの誤りのご指摘は、GitHub の Issues からお送りください。</p>
<p><a href="https://github.com/ishi-works/manzai-gacha/issues" target="_blank" rel="noopener">お問い合わせ（GitHub Issues）</a></p>
<p class="note">投稿は GitHub 上で公開されます。個人情報は書かないようご注意ください。</p>
<h2>このサイトについて</h2>
<p>「漫才ガチャ」は、漫才コンビの芸人人生を1年ずつ生き、年末の漫才グランプリで優勝を目指すブラウザゲームです。仕組みは<a href="about.html">遊び方と仕組み</a>、参考にした数字は<a href="data.html">M-1のエントリー数と優勝確率</a>をご覧ください。本サイトは非公式のファンゲームで、実在の大会の主催者とは関係ありません。</p>
"""

KESSEI = '\n<p class="lead">M-1グランプリは、結成年数が長いコンビほど勝ち上がりやすいのでしょうか。M-1グランプリ公式サイトの「コンビ情報」に記録されている<b>2015〜2025年大会の約5万5,000エントリー</b>の戦績を、結成年数ごとに集計しました。</p>\n\n<h2>結論：年数を重ねるほど勝ち上がる。ただし差はゆるやか</h2>\n<ul>\n<li>プロのコンビが準決勝に進む割合は、結成1年で0.1%、結成5年で2.0%、結成10年で5.9%、<b>結成15年（ラストイヤー）で12.4%</b>。年数とともに、はっきり上がります。</li>\n<li>2015〜2025年の決勝進出者のべ108組のうち、<b>半分の54組が結成10年以上</b>。結成年数の真ん中の値は9.5年でした。</li>\n<li>一方で、結成5年以内で決勝に進んだのも、のべ20組。優勝11回のうち3回は結成5〜6年のコンビです。</li>\n<li>ラストイヤーで決勝に進んだのは10組。ラストイヤーのプロのコンビは、20組に1組が決勝に進んでいます（5.2%）。</li>\n</ul>\n\n<h2>集計のしかた</h2>\n<ul>\n<li>M-1グランプリ公式サイトの「コンビ情報」に載っている、各コンビの結成年と、大会ごとの戦績（何回戦で通過・敗退したか）を使いました。2026年12月に集計しています。</li>\n<li>対象は戦績がそろっている2015〜2025年大会です。全回戦を欠席したエントリーは除き、残りは5万5,417件でした（同じコンビの別の年は、別のエントリーとして数えています）。</li>\n<li><b>結成年数＝大会の年−結成年</b>です。たとえば2011年結成のコンビは、2026年大会で「結成15年（ラストイヤー）」になります。</li>\n<li>所属が「アマ」のエントリー（全体の46%）は、下の表から分けています。アマチュアで準決勝に進んだエントリーはありませんでした。</li>\n<li>公式サイトの記録をもとにした非公式の集計です。サイトに載っていないエントリーもあり（この期間の実際のエントリー数は約6万9,000組）、細かい数字には誤差があります。</li>\n</ul>\n\n<h2>結成年数ごとの勝ち上がり（プロ）</h2>\n<p>プロのコンビ（事務所所属とフリー）2万9,672件を、結成年数で分けました。「◯回戦以上」は、その回戦まで進んだエントリーの割合です。</p>\n<div class="tw"><table>\n<tr><th>結成年数</th><th class="n">エントリー</th><th class="n">2回戦以上</th><th class="n">3回戦以上</th><th class="n">準々決勝以上</th><th class="n">準決勝以上</th><th class="n">決勝進出</th></tr>\n<tr><td>結成した年</td><td class="n">10,861</td><td class="n">22.4%</td><td class="n">2.5%</td><td class="n">0.3%</td><td class="n">0.0%</td><td class="n">0組</td></tr>\n<tr><td>1年</td><td class="n">5,258</td><td class="n">31.1%</td><td class="n">4.7%</td><td class="n">0.8%</td><td class="n">0.1%</td><td class="n">1組</td></tr>\n<tr><td>2年</td><td class="n">3,272</td><td class="n">38.3%</td><td class="n">7.7%</td><td class="n">2.1%</td><td class="n">0.2%</td><td class="n">2組</td></tr>\n<tr><td>3年</td><td class="n">2,252</td><td class="n">47.6%</td><td class="n">12.7%</td><td class="n">4.0%</td><td class="n">0.4%</td><td class="n">3組</td></tr>\n<tr><td>4年</td><td class="n">1,672</td><td class="n">52.2%</td><td class="n">16.5%</td><td class="n">5.4%</td><td class="n">1.1%</td><td class="n">3組</td></tr>\n<tr><td>5年</td><td class="n">1,308</td><td class="n">56.7%</td><td class="n">18.8%</td><td class="n">6.4%</td><td class="n">2.0%</td><td class="n">11組</td></tr>\n<tr><td>6年</td><td class="n">1,039</td><td class="n">60.3%</td><td class="n">23.8%</td><td class="n">8.5%</td><td class="n">2.9%</td><td class="n">7組</td></tr>\n<tr><td>7年</td><td class="n">856</td><td class="n">66.9%</td><td class="n">26.5%</td><td class="n">11.0%</td><td class="n">2.6%</td><td class="n">3組</td></tr>\n<tr><td>8年</td><td class="n">693</td><td class="n">68.3%</td><td class="n">30.0%</td><td class="n">15.3%</td><td class="n">3.6%</td><td class="n">11組</td></tr>\n<tr><td>9年</td><td class="n">565</td><td class="n">73.6%</td><td class="n">32.4%</td><td class="n">18.1%</td><td class="n">4.1%</td><td class="n">13組</td></tr>\n<tr><td>10年</td><td class="n">473</td><td class="n">72.3%</td><td class="n">34.9%</td><td class="n">19.5%</td><td class="n">5.9%</td><td class="n">8組</td></tr>\n<tr><td>11年</td><td class="n">399</td><td class="n">74.4%</td><td class="n">36.1%</td><td class="n">20.6%</td><td class="n">7.0%</td><td class="n">8組</td></tr>\n<tr><td>12年</td><td class="n">328</td><td class="n">77.1%</td><td class="n">36.0%</td><td class="n">22.3%</td><td class="n">5.8%</td><td class="n">12組</td></tr>\n<tr><td>13年</td><td class="n">275</td><td class="n">79.3%</td><td class="n">42.2%</td><td class="n">24.0%</td><td class="n">8.7%</td><td class="n">9組</td></tr>\n<tr><td>14年</td><td class="n">228</td><td class="n">84.6%</td><td class="n">44.3%</td><td class="n">26.3%</td><td class="n">8.3%</td><td class="n">7組</td></tr>\n<tr><td>15年（ラストイヤー）</td><td class="n">193</td><td class="n">81.3%</td><td class="n">49.2%</td><td class="n">30.1%</td><td class="n">12.4%</td><td class="n">10組</td></tr>\n</table></div>\n<p>1回戦を突破できる割合は、結成した年の22%から、結成15年には81%まで上がります。準々決勝まで進む割合は、結成1年の0.8%から結成15年の30%まで、およそ35倍です。</p>\n<p>ただし、年数が長いエントリーには「長く続けられた＝もともと力のあるコンビ」が多く残っている点に注意が必要です。同じコンビが年数とともにどれだけ強くなったかと、強いコンビほど長く続くことの両方が、この数字に表れています。</p>\n\n<h2>決勝進出者のべ108組は、結成何年？</h2>\n<p>同じコンビが何度も決勝に進んだ場合は、その年ごとに数えています（コンビとしては61組）。</p>\n<div class="tw"><table>\n<tr><th>結成年数</th><th class="n">決勝進出</th><th></th></tr>\n<tr><td>1年</td><td class="n">1組</td><td><span class="bar" style="width:7px"></span></td></tr>\n<tr><td>2年</td><td class="n">2組</td><td><span class="bar" style="width:14px"></span></td></tr>\n<tr><td>3年</td><td class="n">3組</td><td><span class="bar" style="width:21px"></span></td></tr>\n<tr><td>4年</td><td class="n">3組</td><td><span class="bar" style="width:21px"></span></td></tr>\n<tr><td>5年</td><td class="n">11組</td><td><span class="bar" style="width:77px"></span></td></tr>\n<tr><td>6年</td><td class="n">7組</td><td><span class="bar" style="width:49px"></span></td></tr>\n<tr><td>7年</td><td class="n">3組</td><td><span class="bar" style="width:21px"></span></td></tr>\n<tr><td>8年</td><td class="n">11組</td><td><span class="bar" style="width:77px"></span></td></tr>\n<tr><td>9年</td><td class="n">13組</td><td><span class="bar" style="width:91px"></span></td></tr>\n<tr><td>10年</td><td class="n">8組</td><td><span class="bar" style="width:56px"></span></td></tr>\n<tr><td>11年</td><td class="n">8組</td><td><span class="bar" style="width:56px"></span></td></tr>\n<tr><td>12年</td><td class="n">12組</td><td><span class="bar" style="width:84px"></span></td></tr>\n<tr><td>13年</td><td class="n">9組</td><td><span class="bar" style="width:63px"></span></td></tr>\n<tr><td>14年</td><td class="n">7組</td><td><span class="bar" style="width:49px"></span></td></tr>\n<tr><td>15年</td><td class="n">10組</td><td><span class="bar" style="width:70px"></span></td></tr>\n</table></div>\n<p>決勝進出が多いのは結成9年（13組）、結成12年（12組）、結成5年と8年（11組ずつ）です。結成10年以上が54組で、ちょうど半分を占めました。</p>\n\n<h2>歴代王者の結成年数（2015〜2025年）</h2>\n<div class="tw"><table>\n<tr><th>大会</th><th>優勝</th><th class="n">結成年数</th></tr>\n<tr><td>2015年</td><td>トレンディエンジェル</td><td class="n">結成10年</td></tr>\n<tr><td>2016年</td><td>銀シャリ</td><td class="n">結成11年</td></tr>\n<tr><td>2017年</td><td>とろサーモン</td><td class="n">結成15年</td></tr>\n<tr><td>2018年</td><td>霜降り明星</td><td class="n">結成5年</td></tr>\n<tr><td>2019年</td><td>ミルクボーイ</td><td class="n">結成12年</td></tr>\n<tr><td>2020年</td><td>マヂカルラブリー</td><td class="n">結成13年</td></tr>\n<tr><td>2021年</td><td>錦鯉</td><td class="n">結成9年</td></tr>\n<tr><td>2022年</td><td>ウエストランド</td><td class="n">結成14年</td></tr>\n<tr><td>2023年</td><td>令和ロマン</td><td class="n">結成5年</td></tr>\n<tr><td>2024年</td><td>令和ロマン</td><td class="n">結成6年</td></tr>\n<tr><td>2025年</td><td>たくろう</td><td class="n">結成9年</td></tr>\n</table></div>\n<p>11回の優勝のうち、結成10年以上は6回、結成9年以下は5回です。結成年数の真ん中の値は10年でした。年数が浅い王者と、ラストイヤー近くの王者の両方がいます。</p>\n\n<h2>過去の決勝を見返す</h2>\n<p>歴代王者のネタを見返したい人へ。多くの大会の決勝がDVDになっています。</p>\n<div class="pr"><span class="prl">PR</span><a href="https://rpx.a8.net/svt/ejp?a8mat=4BILT0+3U4L4I+2HOM+BW8O1&rakuten=y&a8ejpredirect=http%3A%2F%2Fhb.afl.rakuten.co.jp%2Fhgc%2F0ea62065.34400275.0ea62066.204f04c0%2Fa26120895648_4BILT0_3U4L4I_2HOM_BW8O1%3Fpc%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F%26m%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F" rel="nofollow sponsored noopener" target="_blank">歴代のM-1グランプリDVDを楽天市場で見る</a><img border="0" width="1" height="1" src="https://www10.a8.net/0.gif?a8mat=4BILT0+3U4L4I+2HOM+BW8O1" alt=""></div>\n\n<h2>ラストイヤーは強い？</h2>\n<p>結成15年のプロのコンビは、準決勝に12.4%、決勝に5.2%が進んでいて、どちらも全年数の中でいちばん高い割合です。ラストイヤーまで出場を続けるコンビは数が少ないぶん、実力のあるコンビが残っていることも影響しています。</p>\n\n<h2>出場を続けること自体が難しい</h2>\n<p>同じコンビが翌年も出場したかどうかで見ると、結成1年のプロのコンビが翌年も出場した割合は59%でした。結成5年以降は毎年75〜82%ほどが翌年も出場しています。</p>\n<p>この割合を掛け合わせると、結成1年で出場したプロのコンビのうち、<b>結成15年まで出場し続けるのは約1.5%</b>という計算になります（年によって出場の傾向が違うので、おおよその目安です）。ユニットや短い期間だけのコンビも含んだ数字ですが、15年続けること自体の難しさがわかります。</p>\n\n<h2>この数字で、芸人人生を体験する</h2>\n<p>芸人人生ゲーム「漫才ガチャ」は、この集計に合わせて、1年ごとの勝ち上がりやすさと、翌年も出場を続ける割合を調整しています。ゲームで優勝できるのは約0.1%、ラストイヤーまで残るのは約2%で、実際のM-1とほぼ同じ厳しさです。才能も相方もガチャで決まるコンビで、ラストイヤーまで挑戦できます。</p>\n<p><a class="cta" href="./">漫才ガチャで遊ぶ</a></p>\n<p>1組のコンビが一生のうちに優勝する確率は<a href="yusho.html">M-1で優勝できる確率は？</a>で計算しました。</p>\n<p>ゲームを100万回まわした結果は<a href="simulation.html">漫才ガチャを100万回まわしてわかった、優勝と解散の確率</a>に、エントリー数の推移は<a href="data.html">M-1グランプリのエントリー数の推移と優勝する確率</a>にまとめています。</p>\n\n<h2>よくある疑問</h2>\n<h3>M-1は結成何年目のコンビが一番強い？</h3>\n<p>勝ち上がる割合がいちばん高いのは、結成15年（ラストイヤー）です。プロのコンビの12.4%が準決勝、5.2%が決勝に進んでいます。ただし優勝は結成5年から15年まで幅広く、結成年数の真ん中の値は10年です。</p>\n<h3>M-1の決勝進出者は結成何年目が多い？</h3>\n<p>2015〜2025年の決勝進出者のべ108組では、結成9年が13組でいちばん多く、結成10年以上が半分の54組でした。</p>\n<h3>結成1〜2年目でも決勝に行ける？</h3>\n<p>まれですが、あります。2015〜2025年に結成3年以内で決勝に進んだのは6組でした。</p>\n<h3>ラストイヤーとは？</h3>\n<p>M-1グランプリに出場できるのは結成15年以内のコンビです。出場できる最後の年を「ラストイヤー」と呼びます。</p>\n\n<h2>出典</h2>\n<ul>\n<li><a href="https://www.m-1gp.com/combi/" target="_blank" rel="noopener">M-1グランプリ公式サイト「コンビ情報」</a>（各コンビの結成年と出場情報・結果）</li>\n</ul>\n<p class="note">「M-1グランプリ」は、M-1グランプリ事務局が主催する大会の名称です。本ページは非公式の集計で、主催者とは関係ありません。</p>\n'
FAQ_K = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': 'M-1は結成何年目のコンビが一番強い？', 'acceptedAnswer': {'@type': 'Answer', 'text': '2015〜2025年大会の戦績では、勝ち上がる割合がいちばん高いのは結成15年（ラストイヤー）で、プロのコンビの12.4%が準決勝、5.2%が決勝に進んでいます。優勝は結成5年から15年まで幅広く、結成年数の真ん中の値は10年です。'}}, {'@type': 'Question', 'name': 'M-1の決勝進出者は結成何年目が多い？', 'acceptedAnswer': {'@type': 'Answer', 'text': '2015〜2025年の決勝進出者のべ108組では、結成9年が13組でいちばん多く、結成10年以上が半分の54組でした。'}}, {'@type': 'Question', 'name': '結成1〜2年目でもM-1の決勝に行ける？', 'acceptedAnswer': {'@type': 'Answer', 'text': 'まれですが、2015〜2025年に結成3年以内で決勝に進んだのは6組ありました。'}}, {'@type': 'Question', 'name': 'M-1のラストイヤーとは？', 'acceptedAnswer': {'@type': 'Answer', 'text': 'M-1グランプリに出場できるのは結成15年以内のコンビで、出場できる最後の年をラストイヤーと呼びます。'}}]}
page("kessei.html", "M-1は結成何年目が強い？2015〜2025年の公式戦績5万5,000件を集計", "M-1グランプリ公式サイトの戦績約5万5,000件を結成年数ごとに集計。準決勝進出率は結成5年で2.0%、10年で5.9%、ラストイヤーで12.4%。決勝進出者のべ108組の半分は結成10年以上。歴代王者の結成年数もまとめました。", KESSEI, extra=FAQ_K)
YUSHO = '\n<p class="lead">M-1グランプリにエントリーしたコンビが、いつか優勝できる確率はどれくらいでしょうか。M-1グランプリ公式サイトの「コンビ情報」に記録されている2015〜2025年大会の戦績から、<b>1組のコンビが結成から15年間で優勝する確率</b>を計算しました。</p>\n\n<h2>結論：優勝は約1,000組に1組。15年続くコンビは約2%</h2>\n<ul>\n<li>プロのコンビ1組が、15年のうちに一度でも決勝に進む確率は<b>約0.5〜1.4%</b>、優勝する確率は<b>約0.05〜0.14%</b>でした。だいたい1,000組に1組です。</li>\n<li>いちばんの壁は、勝ち上がりよりも<b>出場を続けること</b>。結成した年に出場したプロのコンビのうち、15年目のラストイヤーまで出場を続けるのは<b>約1〜2%</b>です。</li>\n<li>1回戦で敗退したコンビが翌年も出場するのは<b>59%</b>。準々決勝まで進んだコンビは<b>92%</b>が翌年も出場します。</li>\n<li>アマチュアのエントリーで、2015〜2025年に準決勝まで進んだものはありませんでした。</li>\n</ul>\n\n<h2>「エントリー1件」と「コンビ1組の一生」は違う</h2>\n<p>M-1グランプリ2026のエントリーは12,663組。優勝は1組なので、1件のエントリーが優勝する確率は約0.008%です。</p>\n<p>ただ、同じコンビは毎年エントリーできます。結成15年までの間に何度も挑戦できるので、<b>1組のコンビが一生のうちに優勝する確率</b>は、これより高くなります。一方で、多くのコンビは数年で出場をやめてしまいます。この2つを、実際の戦績から計算しました。</p>\n\n<h2>集計のしかた</h2>\n<ul>\n<li>M-1グランプリ公式サイトの「コンビ情報」に載っている、各コンビの結成年と、大会ごとの戦績（何回戦で通過・敗退したか）を使いました。2026年12月に集計しています。</li>\n<li>対象は2015〜2025年大会の5万5,417件（全回戦を欠席したものを除く）。そのうち、所属が「アマ」ではないプロのコンビが2万9,672件です。</li>\n<li>「翌年も出場した」は、同じコンビが次の年の大会にもエントリーしているかで判定しました。2025年大会は翌年のデータがないので、この計算からは除いています。</li>\n<li>公式サイトの記録をもとにした非公式の集計です。サイトに載っていないエントリーもあり、細かい数字には誤差があります。</li>\n</ul>\n\n<h2>何回戦まで進むと、翌年も出場する？</h2>\n<p>プロのコンビが、その年の結果ごとに、翌年もエントリーした割合です。</p>\n<div class="tw"><table>\n<tr><th>その年の結果</th><th class="n">翌年も出場</th><th></th></tr>\n<tr><td>1回戦で敗退</td><td class="n">58.8%</td><td><span class="bar" style="width:118px"></span></td></tr>\n<tr><td>2回戦で敗退</td><td class="n">75.2%</td><td><span class="bar" style="width:150px"></span></td></tr>\n<tr><td>3回戦で敗退</td><td class="n">84.2%</td><td><span class="bar" style="width:168px"></span></td></tr>\n<tr><td>準々決勝で敗退</td><td class="n">91.8%</td><td><span class="bar" style="width:184px"></span></td></tr>\n<tr><td>準決勝から上</td><td class="n">約90%</td><td><span class="bar" style="width:180px"></span></td></tr>\n</table></div>\n<p>1回戦で負けた年は、4割のコンビがそれきり出場しなくなります。逆に、準々決勝まで進めたコンビは、ほとんどが翌年も挑戦しています。結果が出るほど続けられる、という流れがはっきり出ました。</p>\n<p>結成年数で見ると、結成した年に出場したプロのコンビが翌年も出場するのは39%、結成1年のコンビでは59%。結成7〜13年のコンビは、毎年77〜82%が翌年も出場しています。</p>\n\n<h2>15年続くのは約2%</h2>\n<p>この「翌年も出場する割合」を毎年掛け合わせると、15年目のラストイヤーまで出場を続けるコンビの割合がわかります。</p>\n<ul>\n<li>結成した年から出場したプロのコンビ：約<b>0.7%</b></li>\n<li>結成1年から出場したプロのコンビ：約<b>1.9%</b></li>\n</ul>\n<p>結成2〜6年の割合は、前後の年の値から補った目安です。ユニットや短い期間だけのコンビも含んだ数字ですが、15年続けること自体が、決勝に進むのと同じくらい難しいことがわかります。</p>\n\n<h2>一生のうちに決勝・優勝する確率</h2>\n<p>結成年数ごとの「準決勝・決勝に進む割合」（<a href="kessei.html">結成年数ごとの集計</a>）に、その年まで出場を続けている割合を掛けて、15年分を足しました。</p>\n<div class="tw"><table>\n<tr><th>プロのコンビ1組が、15年のうちに一度でも</th><th class="n">結成した年から出場</th><th class="n">結成1年から出場</th></tr>\n<tr><td>決勝に進む</td><td class="n">約0.5%</td><td class="n">約1.4%</td></tr>\n<tr><td>優勝する</td><td class="n">約0.05%</td><td class="n">約0.14%</td></tr>\n<tr><td>（参考）ラストイヤーまで出場を続ける</td><td class="n">約0.7%</td><td class="n">約1.9%</td></tr>\n</table></div>\n<p>優勝は、おおよそ<b>1,000組に1組</b>。エントリー1件あたりの約0.008%と比べると10倍ほど高い一方で、ほとんどのコンビは、決勝の舞台に立つ前に出場をやめています。</p>\n\n<h2>アマチュアはどこまで行ける？</h2>\n<p>所属が「アマ」のエントリーは2万5,745件で、全体の46%を占めました。そのうち2回戦に進んだのは7.5%、3回戦に進んだのは0.3%。準々決勝まで進んだエントリーは9件あり、準決勝まで進んだものはありませんでした。</p>\n\n<h2>この厳しさを、ゲームで体験する</h2>\n<p>芸人人生ゲーム「漫才ガチャ」は、この集計に合わせて作っています。1年ごとの勝ち上がりやすさと、翌年も出場を続ける割合を実際の戦績に合わせた結果、<a href="simulation.html">100万回遊ばせると</a>優勝は0.10%、決勝は1.3%、ラストイヤーまで残るのは約2%になりました。</p>\n<p><a class="cta" href="./">漫才ガチャで遊ぶ</a></p>\n\n<h2>よくある疑問</h2>\n<h3>M-1で優勝できる確率は？</h3>\n<p>エントリー1件あたりでは約0.008%（2026年は12,663組で優勝1組）です。1組のプロのコンビが15年のうちに優勝する確率は、2015〜2025年の戦績から計算すると約0.05〜0.14%、だいたい1,000組に1組です。</p>\n<h3>M-1の決勝に進めるコンビはどれくらい？</h3>\n<p>プロのコンビ1組が15年のうちに一度でも決勝に進む確率は、約0.5〜1.4%でした。</p>\n<h3>M-1にラストイヤーまで出場を続けるコンビはどれくらい？</h3>\n<p>結成1年から出場したプロのコンビのうち、15年目まで出場を続けるのは約2%です。</p>\n<h3>1回戦で負けたコンビは翌年も出る？</h3>\n<p>プロのコンビの58.8%が、翌年もエントリーしていました。準々決勝まで進んだコンビでは91.8%です。</p>\n\n<h2>過去の決勝を見返す</h2>\n<p>約1,000組に1組の優勝コンビのネタを見返したい人へ。多くの大会の決勝がDVDになっています。</p>\n<div class="pr"><span class="prl">PR</span><a href="https://rpx.a8.net/svt/ejp?a8mat=4BILT0+3U4L4I+2HOM+BW8O1&rakuten=y&a8ejpredirect=http%3A%2F%2Fhb.afl.rakuten.co.jp%2Fhgc%2F0ea62065.34400275.0ea62066.204f04c0%2Fa26120895648_4BILT0_3U4L4I_2HOM_BW8O1%3Fpc%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F%26m%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F" rel="nofollow sponsored noopener" target="_blank">歴代のM-1グランプリDVDを楽天市場で見る</a><img border="0" width="1" height="1" src="https://www10.a8.net/0.gif?a8mat=4BILT0+3U4L4I+2HOM+BW8O1" alt=""></div>\n\n<h2>出典</h2>\n<ul>\n<li><a href="https://www.m-1gp.com/combi/" target="_blank" rel="noopener">M-1グランプリ公式サイト「コンビ情報」</a>（各コンビの結成年と出場情報・結果）</li>\n</ul>\n<p class="note">「M-1グランプリ」は、M-1グランプリ事務局が主催する大会の名称です。本ページは非公式の集計で、主催者とは関係ありません。</p>\n'
FAQ_Y = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': 'M-1で優勝できる確率は？', 'acceptedAnswer': {'@type': 'Answer', 'text': 'エントリー1件あたりでは約0.008%（2026年は12,663組で優勝1組）です。1組のプロのコンビが15年のうちに優勝する確率は、2015〜2025年の戦績から計算すると約0.05〜0.14%、だいたい1,000組に1組です。'}}, {'@type': 'Question', 'name': 'M-1の決勝に進めるコンビはどれくらい？', 'acceptedAnswer': {'@type': 'Answer', 'text': 'プロのコンビ1組が15年のうちに一度でも決勝に進む確率は、約0.5〜1.4%でした。'}}, {'@type': 'Question', 'name': 'M-1にラストイヤーまで出場を続けるコンビはどれくらい？', 'acceptedAnswer': {'@type': 'Answer', 'text': '結成1年から出場したプロのコンビのうち、15年目まで出場を続けるのは約2%です。'}}, {'@type': 'Question', 'name': '1回戦で負けたコンビは翌年もM-1に出る？', 'acceptedAnswer': {'@type': 'Answer', 'text': 'プロのコンビの58.8%が、翌年もエントリーしていました。準々決勝まで進んだコンビでは91.8%です。'}}]}
page("yusho.html", "M-1で優勝できる確率は？1組のコンビの15年で計算すると約1,000組に1組", "M-1グランプリ公式サイトの2015〜2025年の戦績から、1組のプロのコンビが15年のうちに優勝する確率を計算。優勝は約0.05〜0.14%、決勝は約0.5〜1.4%。ラストイヤーまで出場を続けるのは約2%。1回戦で負けたコンビの4割は翌年出場しない。", YUSHO, extra=FAQ_Y)
page("about.html", "遊び方と仕組み", "漫才ガチャの遊び方、分かれ道の例、大会の勝ち上がりの仕組み、優勝できる確率をまとめました。", ABOUT)
FAQ = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in [
        ("M-1グランプリで優勝する確率は？", "2026年はエントリー12,663組に対して優勝は1組で、単純に割ると約1万2,663分の1（約0.008%）です。"),
        ("M-1グランプリ2026の決勝はいつ？", "2026年12月20日（日）18時30分から、ABCテレビ・テレビ朝日系で生放送です。敗者復活戦は同日15時からです。"),
        ("M-1グランプリの出場条件は？", "結成15年以内の2人以上のコンビ・グループなら、プロでもアマチュアでも出場できます。"),
        ("M-1グランプリの決勝には何組が出る？", "準決勝を勝ち抜いた9組と、敗者復活戦を勝ち上がった1組の計10組です。"),
        ("M-1グランプリ2026の決勝進出者は？", "ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、アインシュタイン、真空ジェシカの9組（発表順）と、敗者復活戦の勝者1組です。"),
        ("M-1グランプリのエントリー数の推移は？", "2001年の第1回は1,603組で、2024年に初めて1万組を超え、2026年は過去最多の12,663組です。")]]}
page("data.html", "M-1グランプリのエントリー数の推移と優勝する確率", "M-1グランプリのエントリー数は2001年の1,603組から2026年は過去最多の12,663組に。優勝する確率は約1万2,663分の1。2026年の決勝進出者9組と日程、各回戦に進めるコンビ数、出場条件もまとめました。", DATA, extra=FAQ)
page("simulation.html", "漫才ガチャを100万回まわしてわかった、優勝と解散の確率", "芸人人生ゲーム「漫才ガチャ」を100万回シミュレーション。優勝は0.10%（1,000組に1組）、解散は98%。実際のM-1の記録から推計した確率と同じくらい。解散は1年目が最多、優勝は14年目が最多。才能の星・入口・出身・作戦で、結果がどれだけ変わるかを数字でまとめました。", SIM)
page("privacy.html", "プライバシーポリシー", "「漫才ガチャ」のプライバシーポリシー（保存する情報、外部サービス、広告、Cookie について）。", PRIVACY)
page("contact.html", "運営者・お問い合わせ", "「漫才ガチャ」の運営者とお問い合わせ先。", CONTACT)

pages = ["", "about.html", "data.html", "simulation.html", "kessei.html", "yusho.html", "privacy.html", "contact.html"]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{U}{p}</loc><lastmod>2026-12-12</lastmod></url>\n" for p in pages)
    + "</urlset>\n", encoding="utf-8")
print("ok")
