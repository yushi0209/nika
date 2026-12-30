#!/usr/bin/env python3
"""株式会社NIKA ホームページの生成スクリプト。
共通のヘッダー・フッターと各ページの本文を組み合わせて、5つのHTMLを書き出す。
使い方: python3 build.py
"""
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).parent
FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbwxYkC1hTIl6_Ny5FXvckbsNvi-RZknO8Nn7pEBw70UQ34uW41YE83n-245DgCl0kS1/exec"  # お問い合わせの送信先（Google Apps Script のURL）。空のままだと送信できない

NAV = [("service.html", "サービス", "SERVICE"), ("works.html", "実績", "WORKS"),
       ("company.html", "会社案内", "COMPANY")]


BASE = "https://nika-sns.com/"  # ホームページのアドレス（2026-12-30に独自のアドレスへ変更）


def url(page):
    return BASE + ("" if page == "index.html" else page)


def ld(page, title, desc):
    # 検索エンジン・AI向けの会社情報の名札（画面には出ない）。ページに書いてある事実だけを入れる
    org = {"@type": "Organization", "@id": BASE + "#org", "name": "株式会社NIKA", "alternateName": ["NIKA", "NIKA Inc."],
           "url": BASE, "logo": BASE + "assets/mark.png",
           "description": "TikTok・Instagram・YouTubeの企画・台本・撮影・編集・投稿・分析を定額で引き受けるSNS総合支援の会社。",
           "knowsAbout": ["SNS運用代行", "TikTok運用", "Instagram運用", "YouTube運用", "AI検索対策", "LINE公式アカウント構築", "広告・採用動画の制作"]}
    g = [org, {"@type": "WebPage", "@id": url(page), "url": url(page), "name": title, "description": desc,
               "inLanguage": "ja", "about": {"@id": BASE + "#org"}}]
    if page == "index.html":
        g.append({"@type": "WebSite", "@id": BASE + "#site", "url": BASE, "name": "株式会社NIKA", "inLanguage": "ja",
                  "publisher": {"@id": BASE + "#org"}})
    else:
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "トップ", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": title.split("｜")[0], "item": url(page)}]})
    if page == "service.html":
        g.append({"@type": "Service", "name": "SNS総合運用", "serviceType": "SNS運用代行", "provider": {"@id": BASE + "#org"},
                  "url": url(page), "description": desc})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


def head(page, title, desc):
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url(page)}">
<meta property="og:site_name" content="株式会社NIKA">
<link rel="canonical" href="{url(page)}">
<script type="application/ld+json">{ld(page, title, desc)}</script>
<link rel="icon" href="assets/mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v=1229zg">
</head>
<body>"""


def header(cur):
    cc = ' class="is-current"'
    links = "".join(
        f'<a href="{h}"{cc if h == cur else ""}>{jp}<small>{en}</small></a>'
        for h, jp, en in NAV)
    return f"""
<header class="hd">
  <div class="wrap">
    <a href="index.html" class="logo"><img src="assets/mark.png" alt=""><span>NIKA</span></a>
    <nav class="gnav">{links}
      <a href="contact.html" class="btn sm">無料診断に申し込む<span class="arw"></span></a>
    </nav>
    <button class="menu-btn" aria-label="メニュー"><span></span><span></span></button>
  </div>
</header>"""


CTA = """
<div class="cta-wrap"><div class="wrap">
  <div class="cta c3 rv">
    <h2>無料診断の<br class="sp">お申し込みは<br class="sp">かんたん3ステップ</h2>
    <ol>
      <li><small>STEP 1</small><b>フォームを<br class="sp">送信</b></li>
      <li><small>STEP 2</small><b>日程を<br class="sp">決める</b></li>
      <li><small>STEP 3</small><b>オンラインで<br class="sp">30分</b></li>
    </ol>
    <a href="contact.html" class="btn white big"><span class="b2"><small>オンライン30分で終わる</small>無料診断に申し込む</span><span class="arw"></span></a>
  </div>
</div></div>"""

FOOTER = """
<footer class="ft">
  <div class="wrap">
    <div class="top">
      <div>
        <a href="index.html" class="logo"><img src="assets/mark-white.png" alt=""><span>NIKA</span></a>
        <p class="desc">定額制のSNS総合支援<br>TikTok・Instagram・YouTubeの運用を、まるごと。</p>
      </div>
      <nav>
        <a href="index.html"><small>TOP</small>トップ</a>
        <a href="works.html"><small>WORKS</small>実績</a>
        <a href="service.html"><small>SERVICE</small>サービス</a>
        <a href="company.html"><small>COMPANY</small>会社案内</a>
        <a href="service.html#price"><small>PRICE</small>料金</a>
        <a href="contact.html"><small>CONTACT</small>お問い合わせ</a>
      </nav>
    </div>
    <p class="copy">© NIKA Inc. All Rights Reserved.</p>
  </div>
</footer>
<script src="assets/main.js?v=1229zg"></script>
</body>
</html>
"""


def page_hero(en, jp, lead, extra="", img=""):
    return f"""
<section class="phero v2"><div class="wrap">
  <div><div class="crumb fade-in"><a href="index.html">TOP</a>　/　{en}</div>
  <div class="en-big fade-in">{en}</div>
  <h1 class="fade-in">{jp}</h1>
  <p class="fade-in">{lead}</p></div>
  {f'<div class="pimg fade-in">{img}</div>' if img else ""}{extra}
</div></section>"""


# ------------------------------------------------------------------ TOP
def movie(name, alt):
    # 自前の横動画ループ（assets/movie/名前.mp4＋名前.jpg）。画面に入った時だけ再生する（main.js）
    return (f'<video data-loop src="assets/movie/{name}.mp4?v=2" poster="assets/movie/{name}.jpg?v=2" '
            f'muted loop playsinline preload="none" aria-label="{alt}"></video>')


def pic(name, alt="", ext="jpg"):
    return f'<img src="assets/pic/{name}.{ext}" alt="{alt}" loading="lazy">'


def laurel(label, num, unit):
    # 月桂樹の枠に入れた実績の数字
    import math
    leaves = ""
    for k in range(8):
        a = math.radians(200 - k * 17)                      # 左の枝を下から上へ
        x, y = 62 + 52 * math.cos(a), 52 - 46 * math.sin(a)
        r = -math.degrees(a) + 62
        leaves += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="3.6" transform="rotate({r:.0f} {x:.1f} {y:.1f})"/>'
    svg = f'<svg viewBox="0 0 62 100" aria-hidden="true">{leaves}</svg>'
    return f'<div class="laurel">{svg}<div><small>{label}</small><b>{num}<em>{unit}</em></b></div>{svg}</div>'


def screens():
    # トップ右側：横動画を大きく、下に横動画3つ、その下に実績の数字3つ
    return f"""<div class="screens fade-in" style="animation-delay:.5s">
      <div class="laptop"><div class="lid">{movie("hero", "医療クリニック様のYouTube横動画")}</div><div class="base"></div></div>
      <div class="trio">
        <div class="shot">{movie("k4", "大腸カメラの検査に密着した横動画")}</div>
        <div class="shot">{movie("v1", "Web広告会社様のYouTube横動画")}</div>
        <div class="shot">{movie("m4", "医療クリニック様のYouTube横動画")}</div>
      </div>
      <ul class="proof"><li><span>制作を<br class="sp">担当</span><p><b>20</b>社以上</p></li><li><span>横動画<br class="sp">1本で</span><p><b>34</b>万回再生</p></li><li><span>YouTube<br class="sp">経由の売上</span><p><b>4,000</b>万円</p></li></ul>
    </div>"""


def band(kind="a"):
    # 区画の間にはさむ、無料診断の申し込みカード（写真か絵＋何が分かるか＋大きなボタン）
    img, alt, name, h, li = {
        "a": ("furikaeri", "パソコンの画面を見ながら相談する様子", "",
              '30分の<span class="ul">無料診断</span>で<br>ここまで分かります',
              ["貴社とSNSの相性", "力を入れるべきSNS", "成果につながる発信の内容"]),
        "b": ("soudan", "オンライン相談の様子", "",
              '貴社ならどんな動画で<br>集客できるか<br class="sp"><span class="ul">無料</span>でお伝えします',
              ["オンラインで30分", "事前準備なし", "SNSが貴社に合わない場合は<br>無理におすすめせず<br class=\"sp\">はっきりお伝えします"])}[kind]
    lis = "".join(f"<li>{x}</li>" for x in li)
    return f"""<div class="dx-sec"><div class="wrap"><div class="dx {kind} rv">
  <div class="ph">{pic(img, alt)}{name}</div>
  <div class="tx"><h2>{h}</h2><ul>{lis}</ul>
    <a href="contact.html" class="btn big"><span class="b2"><small>オンライン30分で終わる</small>無料診断に申し込む</span><span class="arw"></span></a></div>
</div></div></div>"""


def ttl(jp, en):
    return f'<div class="t2 rv"><h2>{jp}</h2><span>{en}</span></div>'


def cases(full=False):
    # 実績3つを横並び。full=True は実績ページ用（サムネイルと数字つき）
    ad = '<img src="assets/movie/ad1.jpg" alt="YouTubeサムネイル"><img src="assets/movie/ad3.jpg" alt="YouTubeサムネイル">'
    cl = pic("th1", "YouTubeサムネイル") + pic("th2", "YouTubeサムネイル")
    tk = pic("ch-tiktok", "美容系インフルエンサー様のTikTokアカウント")
    data = [(pic("ch-ad", "Web広告会社様のYouTubeチャンネル"), ad, "Web広告会社様", "YouTube経由の売上", "4,000万円", "集客用チャンネルの<br>企画から運用までを担当", [("動画本数", "50<em>本</em>"), ("媒体", "YouTube")]),
            (pic("ch-clinic", "医療クリニック様のYouTubeチャンネル"), cl, "医療クリニック様", "横動画1本の再生数", "34万回", "集患とブランディングの<br>両面に好影響", [("登録者（1年で）", "2,000<em>人突破</em>"), ("媒体", "YouTube")]),
            (tk, "", "美容系TikTok", "動画1本の再生数", "436万回", "TikTokの企画から<br>制作までを担当", [("フォロワー", "4.7<em>万人</em>"), ("累計いいね", "141<em>万</em>")])]
    out = ""
    for im, mini, cat, k, v, d, st in data:
        more = ""
        if full:
            more = f'<p>{d}</p><div class="st3">' + "".join(f"<div><small>{a}</small><b>{b}</b></div>" for a, b in st) + "</div>"
        m = f'<div class="mini">{mini}</div>' if full and mini else ""
        out += f'<article class="rv"><div class="vis{"" if m else " solo"}"><div class="big">{im}</div>{m}</div><div class="info"><span class="cat">{cat}</span><h3>{k}<b>{v}</b></h3>{more}</div></article>'
    return f'<div class="wk3{" full3" if full else ""}">{out}</div>'


def reel():
    # 実績の横動画がゆっくり流れる帯（同じ並びを2回つなげて切れ目をなくす）
    c, a = "医療クリニック様のYouTube横動画", "Web広告会社様のYouTube横動画"
    s = "住宅業界向けコンサル会社様のYouTube横動画"
    g = "パーソナルジム様のサービス紹介映像"
    # 検査の場面は胃カメラ(k1)と大腸カメラ(k4)の2本だけ。間に別の動画を5本はさみ、画面に同時に出ないようにする
    items = [movie("k1", c), movie("u1", s), movie("w1", g), movie("v1", a), movie("m4", c), movie("v3", a),
             movie("k4", c), movie("u2", s), movie("w2", g), movie("m6", c), movie("v2", a), movie("m5", c)]
    thumbs = ["th1", "th-su1", "ad", "th-bu2", "th3", "ad2", "th-bu1", "th2", "th5", "th4"]
    row = "".join(f"<li>{x}</li>" for x in items)
    row2 = "".join("<li>" + ('<img src="assets/movie/ad1.jpg" alt="YouTubeサムネイル">' if x == "ad" else
                             '<img src="assets/movie/ad3.jpg" alt="YouTubeサムネイル">' if x == "ad2" else pic(x, "YouTubeサムネイル")) + "</li>" for x in thumbs)
    return f"""<section class="reel-sec">
  {ttl('実際に<span class="ul">制作した動画</span>', "Movies")}
  <div class="reel"><ul>{row}</ul><ul aria-hidden="true">{row}</ul></div>
  <div class="reel back"><ul>{row2}</ul><ul aria-hidden="true">{row2}</ul></div>
</section>"""


def index():
    return head("index.html", "SNS運用代行｜初月5万円からの定額制｜株式会社NIKA",
                "株式会社NIKAは、TikTok・Instagram・YouTubeの企画・台本・撮影・編集・投稿・分析を定額で引き受けるSNS運用代行の会社です。初月5万円（税抜）から、最低契約期間なしで始められます。") + header("index.html") + f"""
<main>
<section class="hero">
  <div class="wrap">
    <div>
      <div class="eyebrow fade-in">SUBSCRIPTION SNS SUPPORT</div>
      <h1><span class="row"><span>SNSを<span class="ul grad-t">定額</span>で</span></span><span class="row"><span><span class="ul">丸ごと</span>お任せ！</span></span></h1>
      <p class="lead fade-in" style="animation-delay:.5s">TikTok・Instagram・YouTubeの<br class="sp">企画から投稿まで<br class="pc">SNSマーケティングを<br class="sp">総合的に支援いたします。</p>
      <div class="price fade-in" style="animation-delay:.65s">
        <p class="from">月<b>5</b>万円から<span class="ul">運用可能</span><small>初月・税抜</small></p>
      </div>
      <div class="ctas fade-in" style="animation-delay:.8s">
        <div class="cta-box"><a href="contact.html" class="btn big"><span class="b2"><small>オンライン30分で終わる</small>無料診断に申し込む</span><span class="arw"></span></a></div>
        <a href="service.html#price" class="btn line big">料金を見る<span class="arw"></span></a>
      </div>
    </div>
    {screens()}
  </div>
  <div class="scroll-cue">SCROLL</div>
</section>

{reel()}

<section class="s2 pain"><div class="wrap">
  <div class="t2 rv"><span class="fuki">SNSをやったほうがいいのは分かっているのに</span><h2>こんな<em class="box">お悩み</em><br class="sp">はありませんか？</h2></div>
  <div class="cards3">
    <figure class="pc-card rv">{pic("tsuzukanai", "仕事に追われる担当者")}<figcaption>担当者がいなくて<br><b>続かない</b></figcaption></figure>
    <figure class="pc-card rv d1">{pic("shikou", "企画に悩む担当者")}<figcaption>何を投稿すればいいか<br><b>分からない</b></figcaption></figure>
    <figure class="pc-card rv d2">{pic("nayami", "再生されず悩む経営者")}<figcaption>動画を出しても<br><b>見てもらえない</b></figcaption></figure>
  </div>
</div></section>

<section class="s2 only"><div class="wrap">
  <p class="answer rv">貴社にやっていただくのは<br class="sp"><b>撮影のみ</b></p>
  <div class="ba rv">
    <div class="row old"><div class="lab">自社で<br>やると</div><div class="chips"><span>企画</span><span>台本</span><span>撮影</span><span>編集</span><span>投稿</span><span>分析</span></div></div>
    <div class="row new"><div class="lab">NIKAに<br>任せると</div><div class="arrow">企画から分析まで<br class="sp">すべてNIKA</div><div class="chips"><span>撮影のみ</span></div></div>
  </div>
</div></section>

<section class="s2 warm"><div class="wrap">
  {ttl('NIKAの<span class="ul">4つの強み</span>', "Strength")}
  <div class="st4">
    <article class="rv"><div class="no">強み1</div><div class="im">{pic("soudan", "相談の様子")}</div><h3><b>少額予算</b>からでも<br>SNS運用が可能</h3></article>
    <article class="rv d1"><div class="no">強み2</div><div class="im lg"><span>{pic("logo-youtube", "YouTube", "png")}</span><span>{pic("logo-tiktok", "TikTok", "png")}</span><span>{pic("logo-instagram", "Instagram", "png")}</span></div><h3><b>3媒体</b>の<br><b>同時運用</b>が可能</h3></article>
    <article class="rv"><div class="no">強み3</div><div class="im mv">{pic("hp-prof", "制作した動画の画面")}{pic("hp-kensa", "検査シーンの動画の画面")}{pic("hp-samu", "制作したサムネイル")}</div><h3><small>企画・台本・撮影・<br>編集・投稿・分析まで</small>SNSの<b>全業務</b>を<br><b>巻き取り</b></h3></article>
    <article class="rv d1"><div class="no">強み4</div><div class="im">{pic("uchiawase", "代表との打ち合わせの様子")}</div><h3>全プロジェクト<br><b>代表が対応</b></h3></article>
  </div>
</div></section>

<section class="s2"><div class="wrap">
  {ttl('支援した会社の<span class="ul">成果</span>', "Works")}
  {cases()}
  <div class="more rv"><a href="works.html" class="btn line">実績をくわしく見る<span class="arw"></span></a></div>
</div></section>

{band("a")}

<section class="s2 full" id="plan"><div class="wrap">
  <div class="t2 rv"><h2 class="h28"><span><b>初月5万円</b>から</span><span><b>最大15本</b>の投稿が可能</span></h2><span>Price</span></div>
  <div class="sp15 rv">
    <div class="a"><p>ショート動画を<b>5</b>本制作</p><div>{"".join(f'<img src="assets/pic/sh{m}.jpg" alt="" loading="lazy">' for m in range(1, 6))}</div></div>
    <i></i>
    <div class="b"><p>3つのSNSに投稿</p><ul><li><img src="assets/pic/logo-youtube.png" alt="">YouTube<b>5</b></li><li><img src="assets/pic/logo-tiktok.png" alt="">TikTok<b>5</b></li><li><img src="assets/pic/logo-instagram.png" alt="">Instagram<b>5</b></li></ul></div>
  </div>
</div></section>

<section class="s2" id="hikaku"><div class="wrap">
  {ttl('料金の<span class="ul">比較</span>', "Compare")}
  <div class="cmp rv"><table>
    <thead><tr><th></th><th class="me"><img src="assets/mark-white.png" alt="">NIKA</th><th>一般的な相場</th></tr></thead>
    <tbody>
      <tr><th>月額</th><td class="me"><span class="all">全SNSを<br class="sp">一括運用</span><span class="nw"><i>初月</i><b>5</b>万円〜</span></td><td><small>YouTubeだけで</small>月20万〜60万円<small class="m">Instagramだけで</small>月20万〜30万円</td></tr>
      <tr><th>最低<br class="sp">契約期間</th><td class="me"><b class="jp">なし</b></td><td>6ヶ月〜1年の<br class="sp">場合あり</td></tr>
    </tbody></table>
    <p><span>※NIKAは税抜で、2ヶ月目からは月15万円〜。</span><span>交通費と初期構築費は別途。</span><span>相場は公開情報をもとにした目安（2026年12月 当社調べ）</span></p></div>
</div></section>

{band("b")}

<section class="s2"><div class="wrap">
  {ttl('よくある<span class="ul">ご質問</span>', "Q&amp;A")}
  <div class="faq f2 rv">{faq_items()}</div>
</div></section>
{CTA}
</main>""" + FOOTER


def flow_steps():
    steps = [("無料診断", "オンラインで30分", "soudan"), ("ご提案・ご契約", "内容と方針を決定", "furikaeri"),
             ("初回の撮影", "貴社へ伺います", "satsuei"), ("投稿スタート", "毎月の運用が始まります", "toiawase")]
    return "".join(f'<li>{pic(im, t)}<div><small>STEP {i+1}</small><h3>{t}</h3><p>{d}</p></div></li>'
                   for i, (t, d, im) in enumerate(steps))


# ------------------------------------------------------------------ SERVICE
def feat(items):
    # (見出し, 説明) か (見出し, 説明, 絵の名前)
    return '<div class="feat">' + "".join(
        f'<div class="rv{" im" if len(x) > 2 else ""}">{pic(x[2]) if len(x) > 2 else f"<i>0{i+1}</i>"}<div><h3>{x[0]}</h3><p>{x[1]}</p></div></div>'
        for i, x in enumerate(items)) + "</div>"


def service():
    anchors = '<div class="anchor-nav fade-in">' + "".join(
        f'<a href="#{a}">{t}</a>' for a, t in [("sns", "SNS総合運用"), ("price", "料金"), ("other", "その他のサービス"), ("flow", "運用開始までの流れ")]) + "</div>"
    jobs = [("企画・台本", "kikaku"), ("撮影", "satsuei"), ("編集", "henshu"), ("投稿", "toiawase"), ("月1回の振り返り", "furikaeri")]
    other = [("aio", "AI検索対策", pic("kensaku", "検索で調べる様子"), "AIに聞かれたときに<br>貴社が紹介されやすくします", "月<b>1</b>万円"),
             ("line", "LINE構築", pic("toiawase", "問い合わせが届いた様子"), "公式アカウントの構築から<br>配信の運用まで行います", "初期<b>10</b>万円＋月<b>1</b>万円"),
             ("video", "広告・採用動画の制作", pic("henshu", "動画編集の様子"), "SNS広告や採用で使う<br>動画を制作します", "お見積り")]
    return head("service.html", "SNS運用代行の料金・サービス内容｜株式会社NIKA", "SNS運用代行の料金は初月5万円〜、2ヶ月目以降は月15万円〜（税抜）。企画・台本・撮影・編集・投稿まで含みます。AI検索対策、LINE構築、広告・採用動画の制作も追加できます。") + header("service.html") + page_hero(
        "SERVICE", "サービス",
        "集客に必要な発信を<br>ひとつの窓口でまとめて引き受けます。", anchors) + f"""
<main>
<section class="sec" id="sns"><div class="wrap">
  {ttl('3つのSNSを<br class="sp"><span class="ul">定額で丸ごと</span>運用', "SNS")}
  <ul class="jobs rv">{"".join(f'<li>{pic(im, t)}<b>{t}</b></li>' for t, im in jobs)}</ul>
  <div class="onlyb rv"><b>貴社にやっていただくのは撮影のみ</b></div>
</div></section>

<section class="sec warm" id="price"><div class="wrap">
  {ttl('<span class="ul">初月5万円</span>から<br class="sp">運用できます', "Price")}
  <div class="ptb rv"><table>
    <thead><tr><th></th><th><small>初月</small>お試しプラン</th><th><small>2ヶ月目以降</small>定額運用</th></tr></thead>
    <tbody>
      <tr class="y"><th>料金</th><td><b>5</b>万円〜</td><td>月<b>15</b>万円〜</td></tr>
      <tr><th>YouTube<br class="sp">メイン</th><td>横動画<br class="sp"><b>2</b>本</td><td><span>毎月<b>28</b>投稿</span><small>（横動画4本、<br class="sp">切り抜き8本）</small></td></tr>
      <tr><th>Instagram・<br>TikTokメイン</th><td><span>最大<b>15</b>投稿</span><small>（ショート動画5本）</small></td><td><span>毎月<b>24</b>投稿</span><small>（ショート動画8本）</small></td></tr>
      <tr class="in"><th>含まれる<br class="sp">内容</th><td colspan="2">企画・台本・撮影・編集・投稿 <br class="sp">すべて込み</td></tr>
    </tbody></table></div>
  <dl class="cond c2 rv">
    <div><dt>契約期間</dt><dd>1ヶ月から</dd></div>
    <div><dt>解約</dt><dd>前月5日まで</dd></div>
    <div><dt>お支払い</dt><dd>毎月定額</dd></div>
  </dl>
  <p class="pr-n rv"><span>※税抜。交通費と、継続時の初期構築費は別途。</span><span>お試しは1社1回まで</span></p>
</div></section>

<section class="sec" id="other"><div class="wrap">
  {ttl('その他の<span class="ul">サービス</span>', "Other")}
  <div class="oth">{"".join(f'<article class="rv" id="{i}">{im}<div><h3>{n}</h3><p>{d}</p><span>{y}</span></div></article>' for i, n, im, d, y in other)}</div>
  <p class="pr-n rv"><span>※すべてSNS総合運用のオプションです（税抜）</span></p>
</div></section>

<section class="sec warm" id="flow"><div class="wrap">
  {ttl('運用開始までの<span class="ul">流れ</span>', "Flow")}
  <ol class="steps2 f4 rv">{flow_steps()}</ol>
</div></section>

<section class="s2" id="faq"><div class="wrap">
  {ttl('料金とサービスの<br class="sp"><span class="ul">ご質問</span>', "Q&amp;A")}
  <div class="faq f2 rv">{faq_items(SERVICE_QA)}</div>
</div></section>
{CTA}
</main>""" + FOOTER


# 答えは、料金表などページに載っている内容だけで書く（新しい約束を足さない）
SERVICE_QA = [
    ("初月5万円で何本投稿できますか？", "最大15投稿です。ショート動画を5本制作し、YouTube・TikTok・Instagramの3つに投稿します。YouTubeメインの場合は、横動画2本です。"),
    ("2ヶ月目からの料金は？", "月15万円〜（税抜）の定額です。企画・台本・撮影・編集・投稿まで含めて、YouTubeメインなら毎月28投稿、Instagram・TikTokメインなら毎月24投稿です。"),
    ("別でかかる費用はありますか？", "交通費と、2ヶ月目以降も続ける場合の初期構築費が別途かかります。"),
    ("撮影に来てもらえますか？", "はい。貴社へ伺って撮影します。"),
    ("どのSNSを選べばいいですか？", "オンライン30分の無料診断で、貴社が力を入れるべきSNSをお伝えします。SNSが貴社に合わない場合は、無理におすすめせず、はっきりお伝えします。")]


def faq_items(qa=None):
    qa = qa or [("解約はできますか？", "はい。最低契約期間はなく、1ヶ月ごとに解約できます。解約したい月の前月5日までにお申し出ください。"),
          ("どんな業種でも相談できますか？", "はい。医療・広告・美容など、業種を問わず支援しています。"),
          ("SNSの知識がなくても大丈夫ですか？", "大丈夫です。貴社にやっていただくのは撮影のみです。")]
    return "".join(f'<details><summary><span class="q">Q</span>{q}<span class="pm"></span></summary><div class="a">{a}</div></details>' for q, a in qa)


# ------------------------------------------------------------------ WORKS
def client(no, cat, screen, k, v, d, facts, groups, note=""):
    # 実績1社分：左にチャンネル画面（ノートPCの枠）、右に成果、下にサムネイルと動画の画面
    fx = "".join(f"<li><small>{a}</small><b>{b}</b></li>" for a, b in facts)
    gs = "".join(f'<div class="g g{len(items)}"><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for t, items in groups)
    return f"""<section class="s2 cl{" warm" if no % 2 == 0 else ""}"><div class="wrap">
  <div class="cl-top rv">
    <div class="laptop"><div class="lid">{screen}</div><div class="base"></div></div>
    <div class="cl-tx"><span class="cat">{cat}</span>
      <h2>{k}<b>{v}</b></h2>
      <p class="d">{d}</p>
      <ul class="fx">{fx}</ul>{f'<p class="nt">{note}</p>' if note else ""}
    </div>
  </div>
  <div class="cl-im rv">{gs}</div>
</div></section>
"""


def works():
    ad = lambda n: f'<img src="assets/movie/{n}.jpg" alt="YouTubeサムネイル" loading="lazy">'
    th = lambda n: pic(n, "YouTubeサムネイル")
    a, c = "Web広告会社様のYouTube横動画", "医療クリニック様のYouTube横動画"
    return head("works.html", "SNS運用・YouTube運用の実績｜株式会社NIKA", "BtoB集客チャンネルでYouTube経由の累計売上4,000万円、医療クリニックの横動画34万回再生、美容系TikTok 1本436万回再生。") + header("works.html") + page_hero(
        "WORKS", "実績", "さまざまな業種の企業様の<br>SNS・YouTubeを支援してきました。") + f"""
<main>
{client(1, "Web広告会社様", pic("ch-ad", "Web広告会社様のYouTubeチャンネル"), "YouTube経由の売上", "4,000<em>万円</em>",
        "集客用チャンネルの企画から運用までを担当し<br>動画から相談と売上が生まれています",
        [("見込み客の獲得", "毎月<em>50件</em>"), ("投稿した動画", "<em>50本</em>")],
        [("サムネイル", [ad("ad1"), ad("ad3"), ad("ad2")]), ("動画の画面", [movie("v1", a), movie("v2", a)])])}
{client(2, "医療クリニック様", pic("ch-clinic", "医療クリニック様のYouTubeチャンネル"), "横動画1本の再生数", "34<em>万回</em>",
        "クリニックの公式YouTubeの運用を担当し<br>患者様に見つけてもらえる発信を続けています",
        [("チャンネル登録者", "1年で<em>2,000人</em>突破"), ("内視鏡検査の数（月）", "約250件→<em>400件超</em>")],
        [("サムネイル", [th("th1"), th("th2"), th("th5")]), ("動画の画面", [movie("k4", c), movie("m6", c)])],
        "※検査数は1年間の変化で、YouTubeと広告運用を掛け合わせた結果です")}
{client(3, "美容系インフルエンサー様", pic("ch-tiktok", "美容系インフルエンサー様のTikTokアカウント"), "動画1本の再生数", "436<em>万回</em>",
        "TikTokの企画から制作までを担当し<br>10万回再生以上の動画を複数制作しました",
        [("フォロワー", "<em>4.7万人</em>"), ("累計いいね", "<em>141万</em>")],
        [("投稿した動画", [pic(f"tk{i}", "TikTokの動画") for i in range(1, 9)])])}
<div class="gap"></div>
{CTA}
</main>""" + FOOTER


# ------------------------------------------------------------------ COMPANY
def company():
    return head("company.html", "会社概要｜SNS総合支援の株式会社NIKA", "株式会社NIKAの会社概要。代表は田中勇士。SNS総合運用、AI検索対策、LINE公式アカウント構築、広告・採用動画の制作を行っています。") + header("company.html") + page_hero(
        "COMPANY", "会社案内", "株式会社NIKAの会社概要をご紹介します。") + f"""
<main>
<section class="sec" id="outline"><div class="wrap">
  {ttl('<span class="ul">会社概要</span>', "Company")}
  <div class="co rv">
    <dl class="outline">
      <div><dt>会社名</dt><dd>株式会社NIKA（NIKA Inc.）<small>※2027年6月 設立予定</small></dd></div>
      <div><dt>代表</dt><dd>田中 勇士</dd></div>
      <div><dt>事業内容</dt><dd>SNS総合運用<br class="sp">（TikTok・Instagram・YouTube）<br>AI検索対策（AIO・LLMO対策）<br>LINE公式アカウント構築<br>広告・採用動画の制作</dd></div>
      <div><dt>お問い合わせ</dt><dd><a href="contact.html" style="color:var(--o2);font-weight:700">お問い合わせフォーム</a>より<br class="sp">ご連絡ください</dd></div>
    </dl>
  </div>
</div></section>
""" + CTA + "\n</main>" + FOOTER


# ------------------------------------------------------------------ CONTACT
def contact():
    svcs = ["SNS総合運用", "AI検索対策", "動画制作", "サービス紹介映像", "LINE構築", "まだ決まっていない"]
    checks = "".join(f'<label><input type="checkbox" name="service" value="{s}">{s}</label>' for s in svcs)
    return head("contact.html", "SNS運用の無料診断・お問い合わせ｜株式会社NIKA", "オンライン30分の無料診断で、貴社とSNSの相性や力を入れるべきSNSをお伝えします。お申し込み・お問い合わせはこちらから。") + header("contact.html") + page_hero(
        "CONTACT", "お問い合わせ", "無料診断のお申し込みやご質問は<br>こちらのフォームからお送りください。") + f"""
<main>
<section class="sec warm"><div class="wrap ct">
  <div class="side rv">
    <h2><span class="ul">30分の無料診断</span>で<br>貴社とSNSの相性を<br>お伝えします</h2>
    <p>いまの集客の状況をうかがい<br>成果につながるSNSと発信の内容をお伝えします。</p>
    <div class="points">
      <div><b>01</b>事前準備はいりません</div>
      <div><b>02</b>オンラインで30分</div>
      <div class="hi"><b>03</b><span>貴社とSNSの相性が悪い場合は<br><em>はっきりお伝えいたします</em></span></div>
    </div>
  </div>
  <form id="contact-form" class="form rv d2" data-endpoint="{FORM_ENDPOINT}">
    <div class="fields">
      <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
      <div class="field"><label for="f-company">会社名<span class="req">必須</span></label><input id="f-company" type="text" name="company" required autocomplete="organization"></div>
      <div class="field"><label for="f-name">お名前<span class="req">必須</span></label><input id="f-name" type="text" name="name" required autocomplete="name"></div>
      <div class="field"><label for="f-mail">メールアドレス<span class="req">必須</span></label><input id="f-mail" type="email" name="email" required autocomplete="email"></div>
      <div class="field"><label for="f-tel">電話番号<span class="opt-t">任意</span></label><input id="f-tel" type="tel" name="tel" autocomplete="tel"></div>
      <div class="field"><div class="lb">ご興味のあるサービス<span class="opt-t">任意</span></div><div class="checks">{checks}</div></div>
      <div class="field"><label for="f-msg">ご相談内容<span class="opt-t">任意</span></label><textarea id="f-msg" name="message" placeholder="いまの集客の状況や、気になっていることをご自由にお書きください"></textarea></div>
      <label class="agree"><input type="checkbox" required>いただいた情報は、ご連絡とご提案のためだけに使用します</label>
      <div class="submit"><button type="submit" class="btn"><span class="lbl">送信する</span><span class="arw"></span></button></div>
    </div>
    <div class="form-msg"><h3>送信が完了しました</h3><p>お問い合わせいただき、ありがとうございます。<br>内容を確認のうえ、担当よりご連絡いたします。</p></div>
  </form>
</div></section>
</main>""" + FOOTER


if __name__ == "__main__":
    for name, fn in [("index.html", index), ("service.html", service), ("works.html", works),
                     ("company.html", company), ("contact.html", contact)]:
        (ROOT / name).write_text(fn(), encoding="utf-8")
        print("wrote", name)
    # 検索エンジンに渡すページの一覧表
    day = datetime.date.today().isoformat()
    urls = "".join(f"<url><loc>{url(p)}</loc><lastmod>{day}</lastmod></url>" for p in ["index.html", "service.html", "works.html", "company.html", "contact.html"])
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    (ROOT / "CNAME").write_text("nika-sns.com\n", encoding="utf-8")  # GitHub Pages の独自アドレス設定。消すと元のアドレスに戻る
