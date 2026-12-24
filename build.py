#!/usr/bin/env python3
"""株式会社NIKA ホームページの生成スクリプト。
共通のヘッダー・フッターと各ページの本文を組み合わせて、5つのHTMLを書き出す。
使い方: python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbwxYkC1hTIl6_Ny5FXvckbsNvi-RZknO8Nn7pEBw70UQ34uW41YE83n-245DgCl0kS1/exec"  # お問い合わせの送信先（Google Apps Script のURL）。空のままだと送信できない

NAV = [("service.html", "サービス", "SERVICE"), ("works.html", "実績", "WORKS"),
       ("company.html", "会社案内", "COMPANY")]


def head(title, desc):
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
<link rel="icon" href="assets/mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v=1224s4">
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
      <a href="contact.html" class="btn sm">無料診断を申し込む<span class="arw"></span></a>
    </nav>
    <button class="menu-btn" aria-label="メニュー"><span></span><span></span></button>
  </div>
</header>"""


CTA = """
<div class="cta-wrap"><div class="wrap">
  <div class="cta c3 rv">
    <h2>無料診断の<br class="sp">お申し込みは<br class="sp">かんたん3ステップ</h2>
    <ol>
      <li><small>STEP 1</small><b>フォームを送信</b></li>
      <li><small>STEP 2</small><b>日程を決める</b></li>
      <li><small>STEP 3</small><b>オンラインで30分</b></li>
    </ol>
    <a href="contact.html" class="btn white">無料診断を申し込む<span class="arw"></span></a>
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
<script src="assets/main.js?v=1224s4"></script>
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
  <div class="pimg fade-in">{img}</div>{extra}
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
      <div class="shot big">{movie("hero", "医療クリニック様のYouTube横動画")}</div>
      <div class="trio">
        <div class="shot">{movie("k4", "大腸カメラの検査に密着した横動画")}</div>
        <div class="shot">{movie("v1", "Web広告会社様のYouTube横動画")}</div>
        <div class="shot">{movie("m4", "医療クリニック様のYouTube横動画")}</div>
      </div>
      <ul class="proof"><li><span>制作を担当</span><p><b>20</b>社以上</p></li><li><span>横動画1本で</span><p><b>34</b>万回再生</p></li><li><span>YouTube経由の売上</span><p><b>4,000</b>万円</p></li></ul>
    </div>"""


def band(kind="a"):
    # 区画の間にはさむ、無料診断の申し込みカード（写真か絵＋何が分かるか＋大きなボタン）
    img, alt, name, h, li = {
        "a": ("tanaka-band", "代表 田中 勇士", '<p class="nm"><small>診断の担当</small>代表 <b>田中 勇士</b></p>',
              '30分の<span class="ul">無料診断</span>で<br>ここまで分かります',
              ["貴社とSNSの相性", "力を入れるべきSNS", "成果につながる発信の内容"]),
        "b": ("soudan", "オンライン相談の様子", "",
              '貴社なら<br class="sp">どんな動画で<br>集客できるか<br class="sp"><span class="ul">無料</span>でお伝えします',
              ["オンラインで30分", "事前準備なし", "合わない場合も正直に回答"])}[kind]
    lis = "".join(f"<li>{x}</li>" for x in li)
    return f"""<div class="dx-sec"><div class="wrap"><div class="dx {kind} rv">
  <div class="ph">{pic(img, alt)}{name}</div>
  <div class="tx"><h2>{h}</h2><ul>{lis}</ul>
    <a href="contact.html" class="btn">無料診断を申し込む<span class="arw"></span></a></div>
</div></div></div>"""


def ttl(jp, en):
    return f'<div class="t2 rv"><h2>{jp}</h2><span>{en}</span></div>'


def reel():
    # 実績の横動画がゆっくり流れる帯（同じ並びを2回つなげて切れ目をなくす）
    c, a = "医療クリニック様のYouTube横動画", "Web広告会社様のYouTube横動画"
    # k1・k2＝胃カメラ、k3・k4＝大腸カメラ、k5＝検査前の準備、v1〜v3＝広告会社様。似た絵が隣り合わない順
    items = [movie("k1", c), movie("v1", a), movie("k4", c), movie("m4", c), movie("v2", a),
             movie("k5", c), movie("k2", c), movie("v3", a), movie("k3", c), movie("m6", c)]
    thumbs = ["th1", "th3", "ad", "th2", "th5", "ad2", "th4"]
    row = "".join(f"<li>{x}</li>" for x in items)
    row2 = "".join("<li>" + ('<img src="assets/movie/ad1.jpg" alt="YouTubeサムネイル">' if x == "ad" else
                             '<img src="assets/movie/ad3.jpg" alt="YouTubeサムネイル">' if x == "ad2" else pic(x, "YouTubeサムネイル")) + "</li>" for x in thumbs)
    return f"""<section class="reel-sec">
  {ttl('実際に<span class="ul">制作した動画</span>', "Movies")}
  <div class="reel"><ul>{row}</ul><ul aria-hidden="true">{row}</ul></div>
  <div class="reel back"><ul>{row2}</ul><ul aria-hidden="true">{row2}</ul></div>
</section>"""


def index():
    return head("株式会社NIKA｜定額制のSNS総合支援",
                "株式会社NIKAは、TikTok・Instagram・YouTubeの運用を定額でまるごと引き受けます。初月は5万円のお試しから、2ヶ月目以降は撮影まで込みで月15万円から。") + header("index.html") + f"""
<main>
<section class="hero">
  <div class="wrap">
    <div>
      <div class="eyebrow fade-in">SUBSCRIPTION SNS SUPPORT</div>
      <h1><span class="row"><span>SNSを<span class="ul grad-t">定額</span>で</span></span><span class="row"><span><span class="ul">丸ごと</span>任せる</span></span></h1>
      <p class="lead fade-in" style="animation-delay:.5s">TikTok・Instagram・YouTubeの<br class="sp">企画から投稿まで<br>すべてNIKAが引き受けます</p>
      <div class="price fade-in" style="animation-delay:.65s">
        <div class="k">初月お試し<br>（税抜）</div>
        <div class="v en">5<small>万円</small></div>
        <div class="incl">2ヶ月目からは撮影も込みで<br>月15万円〜の定額制</div>
      </div>
      <div class="ctas fade-in" style="animation-delay:.8s">
        <div class="cta-box"><span class="cta-note">事前準備なし・30分</span>
          <a href="contact.html" class="btn">無料診断を申し込む<span class="arw"></span></a></div>
        <a href="service.html#price" class="btn line">料金を見る<span class="arw"></span></a>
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
  <div class="chev rv"><i></i><i></i><i></i></div>
  <p class="answer rv">NIKAに任せると<br class="sp"><b>出演と確認だけ</b></p>
  <div class="ba rv">
    <div class="row old"><div class="lab">自社で<br>やると</div><div class="chips"><span>企画</span><span>台本</span><span>撮影</span><span>編集</span><span>投稿</span><span>分析</span></div></div>
    <div class="row new"><div class="lab">NIKAに<br>任せると</div><div class="arrow">企画から分析まで<br class="sp">すべてNIKA</div><div class="chips"><span>動画に<br>出演</span><span>内容の<br>確認</span></div></div>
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
  <article class="case2 rv">
    <div class="pics"><div class="pcs">{pic("ch-clinic", "医療クリニック様のYouTubeチャンネル")}</div><div class="mini">{pic("th1", "YouTubeサムネイル")}{pic("th2", "YouTubeサムネイル")}{pic("th3", "YouTubeサムネイル")}</div></div>
    <div class="info"><span class="cat">医療クリニック様</span><h3>1本の横動画が<br><b>34万回</b>再生</h3>
      <dl><div><dt>チャンネル登録者</dt><dd>1年で<b>2,000</b>人突破</dd></div><div><dt>変化</dt><dd>集患とブランディングに<br>好影響</dd></div></dl></div>
  </article>
  <article class="case2 flip rv">
    <div class="pics"><div class="pcs">{pic("ch-ad", "Web広告会社様のYouTubeチャンネル")}</div></div>
    <div class="info"><span class="cat">Web広告会社様</span><h3>YouTube経由の売上<br>累計<b>4,000万円</b></h3>
      <dl><div><dt>投稿した動画</dt><dd><b>50</b>本</dd></div><div><dt>媒体</dt><dd>YouTube（横動画）</dd></div></dl></div>
  </article>
  <article class="tk rv"><img src="assets/pic/logo-tiktok.png" alt="TikTok"><span>美容系アカウント</span>
    <div><small>1本の再生数</small><b>436<em>万回</em></b></div><div><small>フォロワー</small><b>4.7<em>万人</em></b></div><div><small>累計いいね</small><b>13.9<em>万</em></b></div></article>
  <div class="more rv"><a href="works.html" class="btn line">実績をくわしく見る<span class="arw"></span></a></div>
</div></section>

{band("a")}

<section class="s2 full" id="plan"><div class="wrap">
  <div class="t2 rv"><h2>横動画4本が<br class="sp">毎月<b>最大28投稿</b>に</h2><span>Price</span></div>
  <div class="spread2 rv">
    <div class="src"><div class="shot">{movie("m6", "横動画")}</div><p>横動画 <b>4</b>本</p></div>
    <i class="ar"></i>
    <div class="src"><div class="kiri">{"".join(f'<img src="assets/movie/{m}.jpg?v=2" alt="" loading="lazy">' for m in ["m1", "m4", "m5", "m2", "m7", "m6", "hero", "m3"])}</div><p>切り抜き <b>8</b>本</p></div>
    <i class="ar"></i>
    <ul><li><img src="assets/pic/logo-youtube.png" alt="">YouTube<b>12</b></li><li><img src="assets/pic/logo-tiktok.png" alt="">TikTok<b>8</b></li><li><img src="assets/pic/logo-instagram.png" alt="">Instagram<b>8</b></li></ul>
  </div>
  <div class="cmp rv"><table>
    <thead><tr><th></th><th class="me"><img src="assets/mark-white.png" alt="">NIKA</th><th>一般的な相場</th></tr></thead>
    <tbody>
      <tr><th>月額</th><td class="me"><small>3つのSNSをまとめて</small>月<b>15</b>万円〜<span class="tri">初月は5万円</span></td><td><small>YouTubeだけで</small>月20万〜60万円<small class="m">Instagramだけで</small>月20万〜30万円</td></tr>
      <tr><th>最低契約期間</th><td class="me"><b class="jp">なし</b></td><td>6ヶ月〜1年の<br class="sp">場合あり</td></tr>
    </tbody></table>
    <p>※NIKAは税抜。交通費と初期構築費は別途。相場は公開情報をもとにした目安です（2026年12月 当社調べ）</p></div>
</div></section>

{band("b")}

<section class="s2 warm"><div class="wrap">
  {ttl('集客に必要なことも<br class="sp"><span class="ul">まとめて</span>おまかせ', "Service")}
  <div class="cards3 sv">
    <a href="service.html#youtube" class="sv-card rv"><div class="vis2">{pic("th5", "YouTubeサムネイル")}</div><h3>YouTube運用代行</h3><p>企画から分析まで本格的に</p></a>
    <a href="service.html#aio" class="sv-card rv d1"><div class="vis2 chat"><p class="q">おすすめの会社を教えて</p><p class="a"><img src="assets/mark.png" alt="">貴社の名前を<b>AIが紹介</b></p></div><h3>AI検索対策</h3><p>ChatGPTやGoogleのAIに選ばれる</p></a>
    <a href="service.html#video" class="sv-card rv d2"><div class="vis2">{pic("toiawase", "問い合わせが届いた様子")}</div><h3>動画制作・LINE構築</h3><p>問い合わせにつながる仕組みを</p></a>
  </div>
</div></section>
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
        f'<a href="#{a}">{t}</a>' for a, t in [("sns", "SNS総合運用"), ("price", "料金"), ("youtube", "YouTube運用代行"),
                                              ("aio", "AIO・LLMO対策"), ("video", "動画制作・LINE構築"), ("flow", "運用開始までの流れ")]) + "</div>"
    return head("サービス｜株式会社NIKA", "SNS総合運用（初月お試し5万円・2ヶ月目以降は月15万円〜の定額制）、YouTube運用代行、AIO・LLMO対策、動画制作・LINE構築。") + header("service.html") + page_hero(
        "SERVICE", "サービス",
        "定額のSNS総合運用を中心に、YouTube、AI検索対策、動画制作、LINE構築まで。集客に必要な発信を、ひとつの窓口でまとめて引き受けます。", anchors, pic("satsuei", "撮影の様子")) + f"""
<main>
<section class="sec" id="sns"><div class="wrap svc-block">
  <div class="side rv"><div class="no">01 — SNS TOTAL SUPPORT</div><h2>3つのSNSを<br><span class="ul">定額で丸ごと</span>運用</h2>
    <p>TikTok・Instagram・YouTubeを、ひとつの定額で運用します。企画から撮影、投稿まで、すべてNIKAが担当します。</p><div class="sns3"><img src="assets/pic/logo-youtube.png" alt="YouTube"><img src="assets/pic/logo-tiktok.png" alt="TikTok"><img src="assets/pic/logo-instagram.png" alt="Instagram"></div><div class="shot">{movie("m3", "YouTube横動画の実例")}</div></div>
  {feat([("企画・台本", "毎月の企画と台本は、NIKAが作成します。何を撮ればいいか迷うことはありません。", "kikaku"),
         ("撮影", "台本に沿って、NIKAが撮影に伺います。撮影費は定額に込みです。", "satsuei"),
         ("編集", "AIを取り入れた編集で、テンポよく最後まで見られる動画に仕上げます。", "henshu"),
         ("投稿・運用", "投稿作業からアカウントの管理まで、まとめて担当します。", "toiawase"),
         ("月1回の振り返り", "数字を見ながら、次の月の企画を一緒に決めます。", "furikaeri")])}
</div></section>

<section class="sec warm" id="price"><div class="wrap">
  <div class="ttl center rv"><div class="eyebrow">PRICE</div><h2>初月<span class="ul">5万円</span>から<br class="sp">はじめられます</h2></div>
  <div class="trial rv">
    <div class="l"><span>初月お試しプラン</span><p><b>5</b>万円<small>（税抜）</small></p></div>
    <ul><li>ショート動画<b>8本</b>の編集</li><li>3つのSNSに合計<b>24投稿</b></li><li>お手持ちの動画でスタート</li></ul>
    <p class="n"><span>※1社1回限り。</span><span>1ヶ月だけのご利用もOK。</span><span>初期構築費は継続時のみ</span></p>
  </div>
  <div class="next rv">2ヶ月目からは撮影までおまかせ</div>
  <div class="fee rv">
    <div class="top"><span>毎月の定額料金</span><p>月<b>15</b>万円〜<small>（税抜）</small></p></div>
    <p class="sel">2つのプランから選べます</p>
    <div class="two">
      <div class="pl"><h3>YouTube主軸</h3>
        <div class="mk"><p>横動画<b>4<em>本</em></b></p><i>＋</i><p>切り抜き<b>8<em>本</em></b></p></div>
        <p class="cap">SNSごとの投稿数</p>
        <ul><li><img src="assets/pic/logo-youtube.png" alt="YouTube"><b>12</b></li><li><img src="assets/pic/logo-tiktok.png" alt="TikTok"><b>8</b></li><li><img src="assets/pic/logo-instagram.png" alt="Instagram"><b>8</b></li></ul>
        <div class="sum">毎月<b>28</b>投稿</div></div>
      <div class="pl"><h3>Instagram・TikTok</h3>
        <div class="mk"><p>ショート動画<b>8<em>本</em></b></p></div>
        <p class="cap">SNSごとの投稿数</p>
        <ul><li><img src="assets/pic/logo-youtube.png" alt="YouTube"><b>8</b></li><li><img src="assets/pic/logo-tiktok.png" alt="TikTok"><b>8</b></li><li><img src="assets/pic/logo-instagram.png" alt="Instagram"><b>8</b></li></ul>
        <div class="sum">毎月<b>24</b>投稿</div></div>
    </div>
    <dl><div><dt>料金に込み</dt><dd>企画・台本・撮影・編集・投稿</dd></div><div class="ex"><dt>別途</dt><dd>交通費・初期構築費<span>（最初の1回だけ）</span></dd></div></dl>
  </div>
  <h3 class="subh rv">オプション</h3>
  <div class="opts two">
    <div class="opt rv d1"><h4>AIO・LLMO対策</h4><div class="p"><em>月</em>1<em>万円</em></div><p>AI検索で紹介されやすくする対策<br>Googleマップの投稿（月2回）<br>口コミ返信・よくある質問の更新</p></div>
    <div class="opt rv d2"><h4>LINE構築</h4><div class="p"><em>初期</em>10<em>万円＋月</em>1<em>万円</em></div><p>公式アカウントの構築と運用</p></div>
  </div>
  <h3 class="subh rv">ご契約条件</h3>
  <dl class="terms rv">
    <div><dt>契約期間</dt><dd>最低契約期間はなし。1ヶ月ごとの自動更新です。</dd></div>
    <div><dt>解約</dt><dd>解約したい月の前月5日までにお申し出ください。</dd></div>
    <div><dt>お支払い</dt><dd>制作の有無にかかわらず、毎月定額です。</dd></div>
  </dl>
</div></section>

<section class="sec" id="youtube"><div class="wrap svc-block">
  <div class="side rv"><div class="no">02 — YOUTUBE PRODUCE</div><h2>売上につながる<br>YouTubeを<span class="ul">本格的に</span></h2>
    <p>チャンネルの設計から、企画・撮影・編集・分析まで一貫して担当します。BtoBの集客チャンネルでは、動画50本でYouTube経由の累計売上4,000万円につながりました。</p>
    <p style="margin-top:16px;font-weight:700;color:var(--ink)">料金：内容に合わせてお見積りします</p>{pic("ch-clinic", "支援したYouTubeチャンネル")}</div>
  {feat([("チャンネル設計", "誰に何を届けるかを決め、勝てるテーマを選びます。", "kensaku"),
         ("企画・台本", "見込み客の悩みと検索のされ方から、見られる企画をつくります。", "kikaku"),
         ("撮影・編集", "撮影に伺い、最後まで見られる動画に仕上げます。", "satsuei"),
         ("分析・改善", "再生数や視聴維持率を見て、毎月の企画を改善します。", "furikaeri")])}
</div></section>

<section class="sec warm" id="aio"><div class="wrap svc-block">
  <div class="side rv"><div class="no">03 — AIO / LLMO</div><h2>AIに聞かれたとき<br><span class="ul">貴社が答え</span>になる</h2>
    <p>「おすすめの〇〇は？」とAIに聞く人が増えています。ChatGPTやGoogleのAI検索で貴社の名前が紹介されるよう、ネット上の情報を整えます。</p>
    <p style="margin-top:16px;font-weight:700;color:var(--ink)">料金：SNS総合運用のオプションとして月1万円（税抜）</p><div class="vis2 chat big"><p class="q">おすすめの会社を教えて</p><p class="a"><img src="assets/mark.png" alt="">貴社の名前を<b>AIが紹介</b></p></div></div>
  {feat([("AI検索対策", "AIが貴社を正しく理解し、紹介しやすい情報に整えます。", "kensaku"),
         ("Googleマップの投稿", "月2回、Googleマップに最新の情報を投稿します。", "kikaku"),
         ("口コミ返信・よくある質問の更新", "口コミへの返信と、よくある質問の更新を続けます。", "furikaeri")])}
</div></section>

<section class="sec" id="video"><div class="wrap svc-block">
  <div class="side rv"><div class="no">04 — VIDEO &amp; LINE</div><h2>集めたお客様を<br><span class="ul">問い合わせ</span>につなげる</h2>
    <p>広告動画や採用動画の制作、LINE公式アカウントの構築まで。SNSで生まれた興味を、問い合わせや応募につなげる仕組みをつくります。</p>{pic("toiawase", "問い合わせが届いた様子")}</div>
  {feat([("広告動画の制作", "SNS広告で使う動画を制作します。料金はお見積りです。", "henshu"),
         ("採用動画の制作", "会社の雰囲気と働く人の声が伝わる採用動画を制作します。料金はお見積りです。", "satsuei"),
         ("LINE公式アカウントの構築", "アカウントの構築から配信の運用まで。初期10万円＋運用 月1万円（税抜）。", "soudan")])}
</div></section>

<section class="sec warm" id="flow"><div class="wrap">
  <div class="ttl center rv"><div class="eyebrow">FLOW</div><h2>運用開始までの<span class="ul">流れ</span></h2></div>
  <ol class="steps2 f4 rv">{flow_steps()}</ol>
</div></section>
{CTA}
</main>""" + FOOTER


def faq_items():
    qa = [("解約はできますか？", "はい。最低契約期間はなく、1ヶ月ごとに解約できます。解約したい月の前月5日までにお申し出ください。"),
          ("どんな業種でも相談できますか？", "はい。医療・広告・美容など、業種を問わず支援しています。"),
          ("SNSの知識がなくても大丈夫ですか？", "大丈夫です。お願いするのは、動画への出演と内容の確認だけです。")]
    return "".join(f'<details><summary><span class="q">Q</span>{q}<span class="pm"></span></summary><div class="a">{a}</div></details>' for q, a in qa)


# ------------------------------------------------------------------ WORKS
def works():
    def st(items):
        return '<div class="st3">' + "".join(f"<div><small>{k}</small><b>{v}</b></div>" for k, v in items) + "</div>"
    return head("実績｜株式会社NIKA", "BtoB集客チャンネルでYouTube経由の累計売上4,000万円、医療クリニックの横動画34万回再生、美容系TikTok 1本436万回再生。") + header("works.html") + page_hero(
        "WORKS", "実績", "業種も媒体もさまざまな企業様のSNS・YouTubeを支援してきました。その一部をご紹介します。", "", movie("hero", "YouTube横動画の実例")) + f"""
<main>
<section class="s2"><div class="wrap">
  <article class="case2 w rv">
    <div class="pics"><div class="pcs">{pic("ch-ad", "Web広告会社様のYouTubeチャンネル")}</div><div class="mini two"><img src="assets/movie/ad1.jpg" alt="YouTubeサムネイル"><img src="assets/movie/ad3.jpg" alt="YouTubeサムネイル"></div></div>
    <div class="info"><span class="cat">BtoB｜Web広告会社様</span><h3>YouTube経由の売上<br>累計<b>4,000万円</b></h3><p>集客用チャンネルの企画から<br>運用までを担当</p>
      {st([("動画本数", '50<em>本</em>'), ("媒体", "YouTube")])}</div>
  </article>
  <article class="case2 w flip rv">
    <div class="pics"><div class="pcs">{pic("ch-clinic", "医療クリニック様のYouTubeチャンネル")}</div><div class="mini">{pic("th1", "YouTubeサムネイル")}{pic("th2", "YouTubeサムネイル")}{pic("th3", "YouTubeサムネイル")}</div></div>
    <div class="info"><span class="cat">医療クリニック様</span><h3>1本の横動画が<br><b>34万回</b>再生</h3><p>集患とブランディングの<br>両面に好影響</p>
      {st([("登録者（1年で）", '2,000<em>人突破</em>'), ("媒体", "YouTube")])}</div>
  </article>
  <article class="case2 w rv">
    <div class="pics"><div class="tkv"><img src="assets/pic/logo-tiktok.png" alt="TikTok"><small>1本の動画の再生数</small><b>436<em>万回</em></b></div></div>
    <div class="info"><span class="cat">美容系TikTok</span><h3>フォロワー<br><b>4.7万人</b></h3><p>美容系アカウントの<br>TikTok運用を担当</p>
      {st([("累計いいね", '13.9<em>万</em>'), ("媒体", "TikTok")])}</div>
  </article>
</div></section>
{reel()}
<div class="gap"></div>
{CTA}
</main>""" + FOOTER


# ------------------------------------------------------------------ COMPANY
def company():
    anchors = '<div class="anchor-nav fade-in"><a href="#message">代表メッセージ</a><a href="#origin">社名の由来</a><a href="#values">大切にしていること</a><a href="#outline">会社概要</a></div>'
    return head("会社案内｜株式会社NIKA", "株式会社NIKAの代表メッセージ、社名の由来、会社概要。") + header("company.html") + page_hero(
        "COMPANY", "会社案内", "良いものを持つ会社が、正しく選ばれる世の中へ。NIKAの想いと、会社の概要をご紹介します。", anchors, pic("kikaku", "企画会議の様子")) + """
<main>
<section class="sec" id="message"><div class="wrap ceo">
  <figure class="ph mask"><img src="assets/ceo.jpg" alt="代表 田中 勇士"></figure>
  <div class="rv d2">
    <div class="ttl" style="margin-bottom:28px"><div class="eyebrow">MESSAGE</div></div>
    <h2>良いものを持つ会社が<br><span class="ul">正しく選ばれる</span>世の中へ</h2>
    <div class="txt">
      <p>はじめまして。株式会社NIKA代表の田中勇士です。</p>
      <p>これまで20社以上のSNS・YouTube制作に携わり、動画をきっかけに売上や問い合わせが生まれる瞬間を何度も見てきました。一方で、良い商品やサービスを持ちながら、発信する余裕がないために選ばれていない会社が、本当に多くあります。</p>
      <p>担当者がいない。続かない。外注は高い。その壁を、AIを取り入れた新しい制作の仕組みと、代表の私が直接担当する体制で取り払う。少額・定額で、SNSを経営の当たり前にする。それがNIKAの挑戦です。</p>
      <p>貴社の魅力を、いちばん近くで、いちばん熱く届けます。</p>
    </div>
    <div class="sign"><small>代表</small><b>田中 勇士</b><span>YUSHI TANAKA</span></div>
  </div>
</div></section>

<section class="sec warm" id="origin"><div class="wrap origin">
  <div class="logo-vis rv"><img src="assets/mark.png" alt="NIKAのロゴ"></div>
  <div class="rv d2">
    <div class="ttl" style="margin-bottom:24px"><div class="eyebrow">ORIGIN</div></div>
    <h2 class="grad">NIKA</h2>
    <h3>太陽のように明るく<br><span class="ul">関わる人を笑顔に</span></h3>
    <p>社名のNIKAには、太陽のように周りを明るく照らし、関わる人を笑顔にして、自由にする存在でありたいという想いを込めました。</p>
    <p>ロゴの稲妻は、貴社の発信に走らせる衝撃とスピードの象徴です。</p>
  </div>
</div></section>

<section class="sec" id="values"><div class="wrap">
  <div class="ttl rv"><div class="eyebrow">VALUES</div><h2><span class="ul">大切にしていること</span></h2></div>
  <div class="values">
    <div class="value rv"><img src="assets/pic/soudan.jpg" alt="" loading="lazy"><div class="en-t grad">HONEST</div><h3>正直に伝える</h3><p>相性が合わない場合も、できないことも、最初に正直にお伝えします。</p></div>
    <div class="value rv d1"><img src="assets/pic/tanaka.jpg" alt="" loading="lazy"><div class="en-t grad">DIRECT</div><h3>直接向き合う</h3><p>代表が自ら担当し、貴社の声を直接聞いて、すぐに形にします。</p></div>
    <div class="value rv d2"><img src="assets/pic/henshu.jpg" alt="" loading="lazy"><div class="en-t grad">SMART</div><h3>賢く続ける</h3><p>AIを取り入れた制作で、少ない予算でも長く続けられる発信をつくります。</p></div>
  </div>
</div></section>

<section class="sec warm" id="outline"><div class="wrap">
  <div class="ttl center rv"><div class="eyebrow">OUTLINE</div><h2><span class="ul">会社概要</span></h2></div>
  <dl class="outline rv">
    <div><dt>会社名</dt><dd>株式会社NIKA（NIKA Inc.）</dd></div>
    <div><dt>代表</dt><dd>田中 勇士</dd></div>
    <div><dt>事業内容</dt><dd>SNS総合運用（TikTok・Instagram・YouTube）<br>YouTube運用代行<br>AIO・LLMO対策<br>動画制作・LINE公式アカウント構築</dd></div>
    <div><dt>お問い合わせ</dt><dd><a href="contact.html" style="color:var(--o2);font-weight:700">お問い合わせフォーム</a>よりご連絡ください</dd></div>
  </dl>
</div></section>
""" + CTA + "\n</main>" + FOOTER


# ------------------------------------------------------------------ CONTACT
def contact():
    svcs = ["SNS総合運用", "YouTube運用代行", "AIO・LLMO対策", "動画制作・LINE構築", "まだ決まっていない"]
    checks = "".join(f'<label><input type="checkbox" name="service" value="{s}">{s}</label>' for s in svcs)
    return head("お問い合わせ｜株式会社NIKA", "30分の無料診断のお申し込み・お問い合わせはこちらから。") + header("contact.html") + page_hero(
        "CONTACT", "お問い合わせ", "30分の無料診断のお申し込み、サービスについてのご質問は、こちらのフォームからお送りください。", "", pic("soudan", "オンライン相談の様子")) + f"""
<main>
<section class="sec warm"><div class="wrap ct">
  <div class="side rv">
    <h2><span class="ul">30分の無料診断</span>で<br>貴社とSNSの相性を<br>お伝えします</h2>
    <p>いまの集客の状況をうかがい、どのSNSで、どんな発信をすれば成果につながるかをお伝えします。</p>
    <div class="points">
      <div><b>01</b>事前準備はいりません</div>
      <div><b>02</b>オンラインで30分</div>
      <div><b>03</b>合わない場合も正直にお伝えします</div>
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
