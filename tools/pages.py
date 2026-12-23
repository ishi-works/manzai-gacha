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
.ans{border:2px solid var(--ver);border-radius:14px;padding:16px 18px;margin:0 0 20px}.ans b{display:block;font-size:34px;line-height:1.3;color:var(--ver2)}.ans p{margin:4px 0 0}
.bars{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:8px 10px;align-items:center;margin:14px 0;font-size:15px}.bars i{display:block;height:16px;border-radius:3px;background:var(--ver);min-width:2px}.bars b{text-align:right;font-variant-numeric:tabular-nums}
details{border-top:1px solid var(--line);padding:12px 0}h2+details{border-top:0}summary{cursor:pointer;font-weight:700}
.next{list-style:none;padding:0;margin:8px 0}.next li{border-bottom:1px solid var(--line)}.next a{display:block;padding:12px 0;font-weight:700}
nav.links{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;margin-top:40px;padding-top:16px;border-top:1px solid var(--line)}"""

NAV = ('<nav class="links"><a href="./">ゲームで遊ぶ</a><a href="about.html">遊び方と仕組み</a>'
       '<a href="privacy.html">プライバシーポリシー</a><a href="contact.html">運営者・お問い合わせ</a></nav>')
ARTICLES = [("yusho.html", "M-1で優勝できる確率は？"), ("kessei.html", "M-1は結成何年目が強い？"),
            ("data.html", "M-1のエントリー数の推移"), ("simulation.html", "漫才ガチャを100万回まわした結果")]
PR = '''<div class="pr"><span class="prl">PR</span><a href="https://rpx.a8.net/svt/ejp?a8mat=4BILT0+3U4L4I+2HOM+BW8O1&rakuten=y&a8ejpredirect=http%3A%2F%2Fhb.afl.rakuten.co.jp%2Fhgc%2F0ea62065.34400275.0ea62066.204f04c0%2Fa26120895648_4BILT0_3U4L4I_2HOM_BW8O1%3Fpc%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F%26m%3Dhttps%253A%252F%252Fsearch.rakuten.co.jp%252Fsearch%252Fmall%252FM-1%2525E3%252582%2525B0%2525E3%252583%2525A9%2525E3%252583%2525B3%2525E3%252583%252597%2525E3%252583%2525AA%252BDVD%252F" rel="nofollow sponsored noopener" target="_blank">歴代のM-1グランプリDVDを楽天市場で見る</a><img border="0" width="1" height="1" src="https://www10.a8.net/0.gif?a8mat=4BILT0+3U4L4I+2HOM+BW8O1" alt=""></div>
<div class="pr"><span class="prl">PR</span><a href="https://px.a8.net/svt/ejp?a8mat=4BIND2+8M6UYA+2D8M+NW4IA" rel="nofollow">ネットで気軽にDVD・CDレンタル「ゲオ宅配レンタル」</a>
<img border="0" width="1" height="1" src="https://www11.a8.net/0.gif?a8mat=4BIND2+8M6UYA+2D8M+NW4IA" alt=""></div>'''
OFFICIAL = ('<p class="note">「M-1グランプリ」は、M-1グランプリ事務局が主催する大会の名称です。本ページは非公式で、主催者とは関係ありません。</p>')


def bars(rows):
    """rows: (label, value for the bar, text). The longest bar fills the column."""
    top = max(r[1] for r in rows)
    return '<div class="bars">' + "".join(f'<span>{l}</span><i style="width:{v / top * 100:.1f}%"></i><b>{t}</b>' for l, v, t in rows) + "</div>"


def article_end(slug):
    return ('\n<h2>ほかの記事</h2>\n<ul class="next">' + "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in ARTICLES if u != slug)
            + "</ul>\n" + PR)


SIM = f"""
<div class="ans">優勝したのは<b>100万組のうち1,165組</b><p>約0.12%。だいたい1,000組に1組です。決勝に進んだのは1.4%でした。</p></div>
<p>芸人人生ゲーム<a href="./">「漫才ガチャ」</a>を、コンピューターで100万回遊ばせました。</p>

<h2>8割は、2回戦までで終わる</h2>
{bars([("1回戦", 42.9, "42.9%"), ("2回戦", 38.3, "38.3%"), ("3回戦", 8.5, "8.5%"), ("準々決勝", 7.1, "7.1%"), ("準決勝", 1.7, "1.7%"), ("決勝から上", 1.4, "1.4%")])}
<p class="note">一生のうちの最高成績。「決勝から上」には優勝も入っています。</p>

<h2>98%が解散。いちばん多いのは1年目</h2>
{bars([("1年目", 29.1, "29.1%"), ("2〜5年目", 52.6, "52.6%"), ("6〜10年目", 15.5, "15.5%"), ("11〜15年目", 2.8, "2.8%")])}
<p>解散したコンビの3組に1組近くが、1年目で辞めています。15年目まで残ったのは、全体の約2%だけでした。</p>

<h2>優勝の7割は、10年目から</h2>
{bars([("1〜5年目", 6.7, "6.7%"), ("6〜10年目", 29.1, "29.1%"), ("11〜15年目", 64.2, "64.2%")])}
<p>優勝がいちばん多かったのは、最後の15年目（187組）。長く続けたコンビほど、優勝に近づきます。</p>

<h2>勝敗をいちばん分けるのは、才能の星</h2>
<p>ネタ力・掛け合い・華の星（各1〜5個）の合計で、優勝する確率が大きく変わります。</p>
<div class="tw"><table>
<tr><th>星の合計</th><th class="n">コンビの割合</th><th class="n">優勝</th></tr>
<tr><td>9以下</td><td class="n">58%</td><td class="n">ほぼ0%（3組）</td></tr>
<tr><td>10〜12</td><td class="n">34%</td><td class="n">0.05%</td></tr>
<tr><td>13〜15</td><td class="n">8%</td><td class="n"><b>1.24%</b></td></tr>
</table></div>
<p>優勝した1,165組のうち、85%が星13以上でした。</p>

<h2>バイトばかりだと、優勝は遠のく</h2>
{bars([("ネタ4・劇場5・バイト3か月", .105, "0.10%"), ("ネタだけ", .095, "0.09%"), ("劇場だけ", .093, "0.09%"), ("SNSだけ", .063, "0.06%"), ("バイトだけ", .028, "0.03%")])}
<p>1年の使い方ごとに、優勝する確率を比べました。上の3つはほぼ同じですが、バイトだけだと3分の1ほどに下がります。</p>
<p><a class="cta" href="./">自分のコンビで試す</a></p>

<h2>くわしく知りたい人へ</h2>
<details><summary>集計のしかた</summary>
<p>2026年12月24日に、公開中のゲームと同じプログラムで集計しました。12か月の割り振りと分かれ道はランダムに選び、12月のネタは「いつものネタ」にしています。1年の使い方の比較は、それぞれ30万回です（お金が大きく赤字の年だけ、5か月以上をバイトに回しています）。乱数を使うので、まわすたびに少し変わります。</p></details>
<details><summary>実際のM-1と比べると</summary>
<p>実際の戦績から推計した確率は、優勝が約0.05〜0.14%、決勝が約0.5〜1.4%です。ゲームも同じくらいの厳しさにしています。計算は<a href="yusho.html">M-1で優勝できる確率は？</a>にあります。</p></details>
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
{body.strip()}{article_end(slug) if slug in dict(ARTICLES) else ""}
{NAV}
<p class="others" style="font-size:13px;margin:10px 0 0"><a href="/">ほかの作品</a>：<a href="/ningen-ni-naru-made/">人間になるまで</a> ・ <a href="/ad-escape/">この広告、閉じられる？</a> ・ <a href="/akari/">灯をとりもどせ</a></p>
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
<p>過ごし方と分かれ道をランダムに選んで100万回遊んだときの結果です（2026年12月24日に集計。1年ごとの勝ち上がりやすさと、翌年も出場を続ける割合は、<a href="kessei.html">実際のM-1の結成年数ごとの戦績</a>に合わせています）。</p>
<div class="tw"><table>
<thead><tr><th>1回の芸人人生で一度でも</th><th class="n">確率</th></tr></thead>
<tbody>
<tr><td>2回戦に進む</td><td class="n">約57%</td></tr>
<tr><td>3回戦に進む</td><td class="n">約19%</td></tr>
<tr><td>準々決勝に進む</td><td class="n">約10%</td></tr>
<tr><td>準決勝に進む</td><td class="n">約3%</td></tr>
<tr><td>決勝に進む</td><td class="n">約1.4%</td></tr>
<tr><td>最終決戦に残る</td><td class="n">約0.5%</td></tr>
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

DATA = f"""
<div class="ans">2026年のエントリーは<b>過去最多の12,663組</b><p>優勝は1組だけ。その年だけで見ると、約1万2,663分の1（約0.008%）です。</p></div>

<h2>エントリーは、25年で約8倍に</h2>
{bars([("2001年", 1603, "1,603組"), ("2017年", 4094, "4,094組"), ("2021年", 6017, "6,017組"), ("2022年", 7261, "7,261組"), ("2024年", 10330, "10,330組"), ("2025年", 11521, "11,521組"), ("2026年", 12663, "12,663組")])}
<p class="note">報道にもとづく数字です。確かめられなかった年は載せていません。</p>

<h2>決勝に進めるのは、10組だけ</h2>
<div class="tw"><table>
<tr><th>段階</th><th class="n">進出するコンビ（例年の目安）</th></tr>
<tr><td>1回戦</td><td class="n">約1万2,000組</td></tr>
<tr><td>3回戦</td><td class="n">約400組</td></tr>
<tr><td>準々決勝</td><td class="n">約100〜130組</td></tr>
<tr><td>準決勝</td><td class="n">約30組</td></tr>
<tr><td>決勝</td><td class="n">10組</td></tr>
<tr><td>最終決戦</td><td class="n">3組</td></tr>
<tr><td>優勝</td><td class="n">1組</td></tr>
</table></div>
<p>決勝の10組は、準決勝を勝ち抜いた9組と、敗者復活戦を勝ち上がった1組です。出場できるのは結成15年以内の2人以上の組で、プロでもアマチュアでも参加できます。</p>

<h2>2026年の優勝は、豪快キャプテン</h2>
<p>12月20日の決勝で、豪快キャプテンが第22代王者になりました。最終決戦には、真空ジェシカと、敗者復活戦を勝ち上がったちゃんぴおんずが進みました。</p>
<details><summary>2026年の決勝に進んだ10組</summary>
<ul><li>ジョックロック</li><li>ヤーレンズ（ラストイヤー）</li><li>豪快キャプテン</li><li>空前メテオ</li><li>しんみ</li><li>ダンビラムーチョ（ラストイヤー）</li><li>ミキ</li><li>アインシュタイン（ラストイヤー）</li><li>真空ジェシカ</li><li>ちゃんぴおんず（敗者復活）</li></ul></details>
<p>1組のコンビが15年挑戦し続けたら、優勝できる確率はどれくらいでしょうか。ゲームで試せます。</p>
<p><a class="cta" href="./">漫才ガチャで遊ぶ</a></p>

<h2>くわしく知りたい人へ</h2>
<details><summary>出典</summary>
<ul>
<li><a href="https://natalie.mu/owarai/news/496393" target="_blank" rel="noopener">「M-1グランプリ」エントリー総数が過去最多を更新、1年での増加数も歴代最高</a>（お笑いナタリー、2022年）</li>
<li><a href="https://natalie.mu/owarai/news/646328" target="_blank" rel="noopener">「M-1グランプリ2025」準々決勝進出者の発表</a>（お笑いナタリー、2025年）</li>
<li><a href="https://www.oricon.co.jp/news/2415761/full/" target="_blank" rel="noopener">M-1グランプリ2025 エントリー数の報道</a>（ORICON NEWS）</li>
<li><a href="https://tinpanblog.com/?p=72441" target="_blank" rel="noopener">M-1グランプリ2026 1回戦の結果まとめ</a>（2026年のエントリー数 12,663組）</li>
<li><a href="https://www.crank-in.net/news/195447/1" target="_blank" rel="noopener">M-1グランプリ2026 決勝進出者の発表</a>（クランクイン！、2026年12月4日）</li>
<li><a href="https://tinpanblog.com/?p=83524" target="_blank" rel="noopener">M-1グランプリ2026 決勝・敗者復活・準決勝の日程</a></li>
<li><a href="https://news.yahoo.co.jp/articles/504412eba21e76ba51ea21625961c137be6f336f" target="_blank" rel="noopener">『M-1グランプリ2026』優勝は豪快キャプテン</a>（QJWeb、2026年12月）</li>
</ul>
</details>
{OFFICIAL}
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

KESSEI = f"""
<div class="ans">準決勝に進む割合がいちばん高いのは<b>結成15年のラストイヤー</b><p>プロのコンビの12.4%、およそ8組に1組が準決勝に進んでいます。</p></div>
<p>M-1グランプリ公式サイトにある2015〜2025年の戦績、約5万5,000件を結成年数ごとに集計しました。</p>

<h2>年数を重ねるほど、勝ち上がる</h2>
{bars([("結成1年", .1, "0.1%"), ("結成5年", 2.0, "2.0%"), ("結成10年", 5.9, "5.9%"), ("結成15年", 12.4, "12.4%")])}
<p class="note">プロのコンビが準決勝に進んだ割合。</p>
<p>ただし、同じコンビが強くなったからだけではありません。力のあるコンビほど長く続けるので、年数が長いほど強いコンビが残っています。</p>

<h2>決勝進出者の半分は、結成10年以上</h2>
{bars([("結成1〜4年", 9, "9組"), ("結成5〜9年", 45, "45組"), ("結成10〜15年", 54, "54組")])}
<p>2015〜2025年の決勝進出者は、のべ108組。いちばん多いのは結成9年の13組でした。</p>

<h2>優勝は、結成5年から15年まで幅広い</h2>
<div class="tw"><table>
<tr><th>大会</th><th>優勝</th><th class="n">結成年数</th></tr>
<tr><td>2015年</td><td>トレンディエンジェル</td><td class="n">結成10年</td></tr>
<tr><td>2016年</td><td>銀シャリ</td><td class="n">結成11年</td></tr>
<tr><td>2017年</td><td>とろサーモン</td><td class="n">結成15年</td></tr>
<tr><td>2018年</td><td>霜降り明星</td><td class="n">結成5年</td></tr>
<tr><td>2019年</td><td>ミルクボーイ</td><td class="n">結成12年</td></tr>
<tr><td>2020年</td><td>マヂカルラブリー</td><td class="n">結成13年</td></tr>
<tr><td>2021年</td><td>錦鯉</td><td class="n">結成9年</td></tr>
<tr><td>2022年</td><td>ウエストランド</td><td class="n">結成14年</td></tr>
<tr><td>2023年</td><td>令和ロマン</td><td class="n">結成5年</td></tr>
<tr><td>2024年</td><td>令和ロマン</td><td class="n">結成6年</td></tr>
<tr><td>2025年</td><td>たくろう</td><td class="n">結成9年</td></tr>
</table></div>
<p>11回のうち6回が、結成10年以上のコンビです。</p>
<p>この戦績と同じくらいの厳しさで、芸人人生を体験できるゲームを作りました。</p>
<p><a class="cta" href="./">漫才ガチャで遊ぶ</a></p>

<h2>くわしく知りたい人へ</h2>
<details><summary>結成年数ごとの全データ（プロ 2万9,672件）</summary>
<p class="note">「◯回戦以上」は、その回戦まで進んだエントリーの割合です。</p>
<div class="tw"><table>
<tr><th>結成年数</th><th class="n">エントリー</th><th class="n">2回戦以上</th><th class="n">3回戦以上</th><th class="n">準々決勝以上</th><th class="n">準決勝以上</th><th class="n">決勝進出</th></tr>
<tr><td>結成した年</td><td class="n">10,861</td><td class="n">22.4%</td><td class="n">2.5%</td><td class="n">0.3%</td><td class="n">0.0%</td><td class="n">0組</td></tr>
<tr><td>1年</td><td class="n">5,258</td><td class="n">31.1%</td><td class="n">4.7%</td><td class="n">0.8%</td><td class="n">0.1%</td><td class="n">1組</td></tr>
<tr><td>2年</td><td class="n">3,272</td><td class="n">38.3%</td><td class="n">7.7%</td><td class="n">2.1%</td><td class="n">0.2%</td><td class="n">2組</td></tr>
<tr><td>3年</td><td class="n">2,252</td><td class="n">47.6%</td><td class="n">12.7%</td><td class="n">4.0%</td><td class="n">0.4%</td><td class="n">3組</td></tr>
<tr><td>4年</td><td class="n">1,672</td><td class="n">52.2%</td><td class="n">16.5%</td><td class="n">5.4%</td><td class="n">1.1%</td><td class="n">3組</td></tr>
<tr><td>5年</td><td class="n">1,308</td><td class="n">56.7%</td><td class="n">18.8%</td><td class="n">6.4%</td><td class="n">2.0%</td><td class="n">11組</td></tr>
<tr><td>6年</td><td class="n">1,039</td><td class="n">60.3%</td><td class="n">23.8%</td><td class="n">8.5%</td><td class="n">2.9%</td><td class="n">7組</td></tr>
<tr><td>7年</td><td class="n">856</td><td class="n">66.9%</td><td class="n">26.5%</td><td class="n">11.0%</td><td class="n">2.6%</td><td class="n">3組</td></tr>
<tr><td>8年</td><td class="n">693</td><td class="n">68.3%</td><td class="n">30.0%</td><td class="n">15.3%</td><td class="n">3.6%</td><td class="n">11組</td></tr>
<tr><td>9年</td><td class="n">565</td><td class="n">73.6%</td><td class="n">32.4%</td><td class="n">18.1%</td><td class="n">4.1%</td><td class="n">13組</td></tr>
<tr><td>10年</td><td class="n">473</td><td class="n">72.3%</td><td class="n">34.9%</td><td class="n">19.5%</td><td class="n">5.9%</td><td class="n">8組</td></tr>
<tr><td>11年</td><td class="n">399</td><td class="n">74.4%</td><td class="n">36.1%</td><td class="n">20.6%</td><td class="n">7.0%</td><td class="n">8組</td></tr>
<tr><td>12年</td><td class="n">328</td><td class="n">77.1%</td><td class="n">36.0%</td><td class="n">22.3%</td><td class="n">5.8%</td><td class="n">12組</td></tr>
<tr><td>13年</td><td class="n">275</td><td class="n">79.3%</td><td class="n">42.2%</td><td class="n">24.0%</td><td class="n">8.7%</td><td class="n">9組</td></tr>
<tr><td>14年</td><td class="n">228</td><td class="n">84.6%</td><td class="n">44.3%</td><td class="n">26.3%</td><td class="n">8.3%</td><td class="n">7組</td></tr>
<tr><td>15年（ラストイヤー）</td><td class="n">193</td><td class="n">81.3%</td><td class="n">49.2%</td><td class="n">30.1%</td><td class="n">12.4%</td><td class="n">10組</td></tr>
</table></div>
</details>
<details><summary>集計のしかたと出典</summary>
<ul>
<li>出典は<a href="https://www.m-1gp.com/combi/" target="_blank" rel="noopener">M-1グランプリ公式サイト「コンビ情報」</a>。2026年12月に集計しました。</li>
<li>対象は5万5,417件です。全回戦を欠席したエントリーは除き、同じコンビでも年が違えば別に数えています。上の数字は、アマチュア（全体の46%）を除いたプロのものです。</li>
<li>結成年数は「大会の年−結成年」です。出場できるのは結成15年までで、最後の年を「ラストイヤー」と呼びます。</li>
<li>公式サイトに載っていないエントリーもあり（この期間の実際のエントリーは約6万9,000組）、細かい数字には誤差があります。</li>
</ul></details>
{OFFICIAL}
"""
page("kessei.html", "M-1は結成何年目が強い？2015〜2025年の公式戦績5万5,000件を集計", "M-1グランプリ公式サイトの戦績約5万5,000件を結成年数ごとに集計。準決勝進出率は結成5年で2.0%、10年で5.9%、ラストイヤーで12.4%。決勝進出者のべ108組の半分は結成10年以上。歴代王者の結成年数もまとめました。", KESSEI, h1="M-1は結成何年目が強い？")
YUSHO = f"""
<div class="ans">プロのコンビ1組が、15年のうちに優勝する確率は<b>約1,000組に1組</b><p>約0.05〜0.14%。決勝に進む確率でも、約0.5〜1.4%です。</p></div>
<p>M-1グランプリ公式サイトにある、2015〜2025年の戦績から計算しました。</p>

<h2>「1万2,663組に1組」ではない理由</h2>
<p>2026年のエントリーは12,663組で、優勝は1組。その年だけで見れば、約0.008%です。</p>
<p>でも、同じコンビは結成15年まで毎年挑戦できます。何度も挑戦できるぶん、一生で見ると10倍ほど高くなります。</p>

<h2>いちばんの壁は、続けること</h2>
<p>1回戦で負けたコンビの4割は、翌年は出場していません。</p>
{bars([("1回戦で敗退", 58.8, "58.8%"), ("2回戦で敗退", 75.2, "75.2%"), ("3回戦で敗退", 84.2, "84.2%"), ("準々決勝で敗退", 91.8, "91.8%"), ("準決勝から上", 90, "約90%")])}
<p class="note">その年の結果ごとに、翌年も出場したプロのコンビの割合。</p>
<p>結成15年のラストイヤーまで出場を続けるのは、約1〜2%だけ。ほとんどのコンビは、決勝の舞台に立つ前に出場をやめています。</p>

<h2>アマチュアの準決勝進出は、11年で0件</h2>
<p>エントリーの46%はアマチュアです。3回戦に進んだのは0.3%、準々決勝は9件で、準決勝は1件もありませんでした。</p>
<p>この厳しさを、そのままゲームにしました。</p>
<p><a class="cta" href="./">漫才ガチャで優勝を目指す</a></p>

<h2>くわしく知りたい人へ</h2>
<details><summary>計算のしかたと出典</summary>
<p>結成年数ごとの「決勝に進む割合」に、その年まで出場を続けている割合を掛けて、15年分を足しました。最初の出場が結成した年か、結成1年かで、結果に幅があります。</p>
<div class="tw"><table>
<tr><th>15年のうちに一度でも</th><th class="n">結成した年から出場</th><th class="n">結成1年から出場</th></tr>
<tr><td>決勝に進む</td><td class="n">約0.5%</td><td class="n">約1.4%</td></tr>
<tr><td>優勝する</td><td class="n">約0.05%</td><td class="n">約0.14%</td></tr>
<tr><td>ラストイヤーまで続ける</td><td class="n">約0.7%</td><td class="n">約1.9%</td></tr>
</table></div>
<ul>
<li>出典は<a href="https://www.m-1gp.com/combi/" target="_blank" rel="noopener">M-1グランプリ公式サイト「コンビ情報」</a>。2026年12月に集計しました。</li>
<li>対象は5万5,417件（全回戦を欠席したものを除く）。うちプロのコンビが2万9,672件です。</li>
<li>2025年大会は、翌年も出場したかの計算から除いています。</li>
<li>公式サイトに載っていないエントリーもあり、細かい数字には誤差があります。</li>
</ul></details>
{OFFICIAL}
"""
page("yusho.html", "M-1で優勝できる確率は？1組のコンビの15年で計算すると約1,000組に1組", "M-1グランプリ公式サイトの2015〜2025年の戦績から、1組のプロのコンビが15年のうちに優勝する確率を計算。優勝は約0.05〜0.14%、決勝は約0.5〜1.4%。ラストイヤーまで出場を続けるのは約2%。1回戦で負けたコンビの4割は翌年出場しない。", YUSHO, h1="M-1で優勝できる確率は？")
page("about.html", "遊び方と仕組み", "漫才ガチャの遊び方、分かれ道の例、大会の勝ち上がりの仕組み、優勝できる確率をまとめました。", ABOUT)
page("data.html", "M-1グランプリのエントリー数の推移と優勝する確率", "M-1グランプリのエントリー数は2001年の1,603組から、2026年は過去最多の12,663組に。優勝する確率は約1万2,663分の1。各回戦に進めるコンビの数、出場条件、2026年の決勝の結果もまとめました。", DATA, h1="M-1のエントリー数の推移")
page("simulation.html", "漫才ガチャを100万回まわしてわかった、優勝と解散の確率", "芸人人生ゲーム「漫才ガチャ」を100万回シミュレーション。優勝は0.12%（約1,000組に1組）、解散は98%。解散は1年目が、優勝は15年目がいちばん多い。才能の星と1年の使い方で、結果がどれだけ変わるかをまとめました。", SIM, h1="漫才ガチャを100万回まわした結果")
page("privacy.html", "プライバシーポリシー", "「漫才ガチャ」のプライバシーポリシー（保存する情報、外部サービス、広告、Cookie について）。", PRIVACY)
page("contact.html", "運営者・お問い合わせ", "「漫才ガチャ」の運営者とお問い合わせ先。", CONTACT)

pages = ["", "about.html", "data.html", "simulation.html", "kessei.html", "yusho.html", "privacy.html", "contact.html"]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{U}{p}</loc><lastmod>2026-12-24</lastmod></url>\n" for p in pages)
    + "</urlset>\n", encoding="utf-8")
print("ok")
