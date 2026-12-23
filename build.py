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
<link rel="stylesheet" href="assets/style.css">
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
  <div class="cta rv">
    <img class="mark" src="assets/mark.png" alt="">
    <div class="eyebrow">CONTACT</div>
    <h2>まずは30分の<br class="sp">無料診断から</h2>
    <p>御社とSNSの相性を、30分で診断します。<br>相性が合わない場合も、正直にお伝えします。</p>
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
        <a href="service.html#price"><small>PRICE</small>料金プラン</a>
        <a href="contact.html"><small>CONTACT</small>お問い合わせ</a>
      </nav>
    </div>
    <p class="copy">© NIKA Inc. All Rights Reserved.</p>
  </div>
</footer>
<script src="assets/main.js"></script>
</body>
</html>
"""


def page_hero(en, jp, lead, extra=""):
    return f"""
<section class="phero"><div class="wrap">
  <div class="crumb fade-in"><a href="index.html">TOP</a>　/　{en}</div>
  <div class="en-big fade-in">{en}</div>
  <h1 class="fade-in">{jp}</h1>
  <p class="fade-in">{lead}</p>{extra}
</div></section>"""


# ------------------------------------------------------------------ TOP
def phones():
    # スマホの中で公開中のYouTubeショートを再生する（音なし・くり返し）。動画を変える時はIDと poster を差し替える
    items = [("3Encz-hIaYE", "poster-hatamori.jpg", "医療クリニック様", "横動画の再生数", "34", "万回"),
             ("N2yWZiEtLHM", "poster-adgate.jpg", "Web広告会社様", "YouTube経由の累計売上", "3,000", "万円")]
    out = ""
    for i, (vid, poster, who, label, num, unit) in enumerate(items):
        out += f"""
  <figure class="dev d{i+1}">
    <div class="phone"><div class="scr"><img src="assets/{poster}" alt="{who}のYouTubeショート動画">
      <iframe data-yt="{vid}" title="{who}のYouTubeショート動画" allow="autoplay; encrypted-media" referrerpolicy="strict-origin-when-cross-origin" tabindex="-1"></iframe></div></div>
    <figcaption><span>{who}</span><small>{label}</small><b>{num}<em>{unit}</em></b></figcaption>
  </figure>"""
    return f'<div class="stage fade-in" style="animation-delay:.5s">{out}\n</div>'


def index():
    mq_words = ["TIKTOK", "INSTAGRAM", "YOUTUBE", "AIO / LLMO", "LINE", "VIDEO"]
    mq = "".join(f'<span class="{"f" if i % 2 == 0 else ""}">{w}</span>' for i, w in enumerate(mq_words))
    return head("株式会社NIKA｜定額制のSNS総合支援",
                "株式会社NIKAは、TikTok・Instagram・YouTubeの運用を月5万円からの定額でまるごと引き受けます。企画・台本・編集・投稿まですべて込み。") + header("index.html") + f"""
<main>
<section class="hero">
  <div class="wrap">
    <div>
      <div class="eyebrow fade-in">SUBSCRIPTION SNS SUPPORT</div>
      <h1><span class="row"><span>SNSを<span class="ul grad-t">定額</span>で</span></span><span class="row"><span><span class="ul">丸ごと</span>任せる</span></span></h1>
      <p class="lead fade-in" style="animation-delay:.5s">TikTok・Instagram・YouTubeの<br class="sp">企画から投稿まで<br>すべてNIKAが引き受けます</p>
      <div class="price fade-in" style="animation-delay:.65s">
        <div class="k">月額</div>
        <div class="v en">5<small>万円〜</small></div>
        <div class="incl">企画・台本・編集・投稿<br>すべて込みの定額制</div>
      </div>
      <div class="ctas fade-in" style="animation-delay:.8s">
        <div class="cta-box"><span class="cta-note">事前準備なし・30分</span>
          <a href="contact.html" class="btn">無料診断を申し込む<span class="arw"></span></a></div>
        <a href="service.html#price" class="btn line">料金プランを見る<span class="arw"></span></a>
      </div>
    </div>
    {phones()}
  </div>
  <div class="scroll-cue">SCROLL</div>
</section>

<div class="marquee"><div class="track">{mq}{mq}</div></div>

<section class="sec"><div class="wrap statement">
  <div class="rv">
    <div class="ttl" style="margin-bottom:0"><div class="eyebrow">ABOUT</div></div>
    <h2>発信できる会社が<br><span class="ul">選ばれる時代</span>へ</h2>
  </div>
  <div class="body rv d2">
    <p>商品やサービスが良くても、知られなければ選ばれません。いまお客様は、買う前・相談する前に、SNSで会社の顔と中身を確かめています。</p>
    <p>それでも多くの中小企業は、<strong>担当者がいない・続かない・外注は高い</strong>という壁で止まっています。</p>
    <p>NIKAは、その壁をなくすために生まれた会社です。<strong>企画から投稿までを定額でまるごと引き受け</strong>、御社がやることはスマホで撮るだけ。発信を、経営の当たり前にします。</p>
  </div>
</div></section>

<section class="sec warm" style="padding-top:120px;padding-bottom:120px"><div class="wrap">
  <div class="ttl split rv"><div><div class="eyebrow">RESULTS</div><h2>数字で見る<br class="sp"><span class="ul">NIKAの実績</span></h2></div>
    <a href="works.html" class="btn line sm">実績をくわしく見る<span class="arw"></span></a></div>
  <div class="nums rv">
    <div class="num"><small>YouTube経由の累計売上<br>（BtoB集客チャンネル）</small><div class="v"><span data-to="3000">0</span><em>万円</em></div><p>動画50本で達成</p></div>
    <div class="num"><small>TikTok<br>1本の動画の再生数</small><div class="v"><span data-to="436">0</span><em>万回</em></div><p>美容系アカウント</p></div>
    <div class="num"><small>YouTube<br>横動画の再生数</small><div class="v"><span data-to="34">0</span><em>万回</em></div><p>医療クリニック</p></div>
    <div class="num"><small>SNS・YouTube制作を<br>担当した企業</small><div class="v"><span data-to="20">0</span><em>社以上</em></div><p>業種を問わず支援</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="ttl rv"><div class="eyebrow">SERVICE</div><h2>発信に必要なことを<br><span class="ul">ひとつの窓口</span>で</h2></div>
  <div class="svc">
    <a href="service.html#sns" class="main rv">
      <div>
        <div class="no">01</div><div class="en-t">SNS TOTAL SUPPORT</div>
        <h3>SNS総合運用</h3>
        <p>TikTok・Instagram・YouTubeの3つを、月額定額でまるごと運用。毎月の企画・台本づくりから、編集、投稿、振り返りまで担当します。</p>
      </div>
      <div class="plans">
        <div><small>LIGHT</small><b>5<em>万円</em></b><span>毎月11本</span></div>
        <div><small>STANDARD</small><b>10<em>万円</em></b><span>毎月18本</span></div>
        <div><small>PREMIUM</small><b>15<em>万円</em></b><span>毎月20本</span></div>
      </div>
      <span class="go"></span>
    </a>
    <a href="service.html#youtube" class="rv d1"><div class="no">02</div><div class="en-t">YOUTUBE PRODUCE</div><h3>YouTube運用代行</h3>
      <p>チャンネル設計から企画・撮影・編集・分析まで。売上につながるYouTubeを本格的に立ち上げます。</p>
      <div class="tags"><span>チャンネル設計</span><span>撮影・編集</span><span>分析・改善</span></div><span class="go"></span></a>
    <a href="service.html#aio" class="rv d2"><div class="no">03</div><div class="en-t">AIO / LLMO</div><h3>AIO・LLMO対策</h3>
      <p>ChatGPTやGoogleのAI検索で、御社の名前が紹介される状態をつくります。</p>
      <div class="tags"><span>AI検索対策</span><span>Googleマップ</span><span>口コミ返信</span></div><span class="go"></span></a>
    <a href="service.html#video" class="rv d3"><div class="no">04</div><div class="en-t">VIDEO &amp; LINE</div><h3>動画制作・LINE構築</h3>
      <p>広告動画・採用動画の制作から、LINE公式アカウントの構築・運用まで対応します。</p>
      <div class="tags"><span>広告動画</span><span>採用動画</span><span>LINE公式</span></div><span class="go"></span></a>
  </div>
</div></section>

<section class="sec warm"><div class="wrap">
  <div class="ttl rv"><div class="eyebrow">WHY NIKA</div><h2>少額でも<br class="sp"><span class="ul">成果にこだわれる</span>理由</h2></div>
  <div class="reasons">
    <div class="reason rv"><div class="no grad">01</div><h3>AIで<br><span class="ul">制作の手間を削る</span></h3>
      <p>動画編集にAIを取り入れ、制作にかかる時間を大きく短縮しました。浮いたコストはそのまま料金に還元し、毎月続けられる価格を実現しています。</p></div>
    <div class="reason rv"><div class="no grad">02</div><h3>代表が<br><span class="ul">直接担当</span>する</h3>
      <p>営業と制作の間に人を挟みません。代表の田中が企画から振り返りまで直接担当するため、中間マージンがなく、話も早く進みます。</p></div>
    <div class="reason rv"><div class="no grad">03</div><h3>撮影は<br><span class="ul">御社のスマホ</span>で</h3>
      <p>撮影クルーを毎回呼ぶ必要はありません。撮り方は初回にお伝えし、あとは毎月の台本どおりにスマホで撮るだけ。撮影費をかけずに、御社らしさが伝わる動画になります。</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="ttl split rv"><div><div class="eyebrow">WORKS</div><h2><span class="ul">支援実績</span></h2></div>
    <a href="works.html" class="btn line sm">実績をくわしく見る<span class="arw"></span></a></div>
  <div class="works">{works_cards()}</div>
</div></section>

<section class="sec warm"><div class="wrap msg">
  <figure class="ph mask"><img src="assets/ceo.jpg" alt="代表 田中 勇士">
    <figcaption><small>代表</small><b>田中 勇士</b><span>YUSHI TANAKA</span></figcaption></figure>
  <div class="rv d2">
    <div class="ttl" style="margin-bottom:28px"><div class="eyebrow">MESSAGE</div></div>
    <blockquote>太陽のように<br><span class="ul">御社の発信を照らす</span></blockquote>
    <div class="txt">
      <p>社名のNIKAには、太陽のように周りを明るく照らし、関わる人を笑顔にする存在でありたいという想いを込めました。</p>
      <p>良いものを持っているのに、知られていない。そんな会社の魅力を、SNSでまっすぐ届ける。それが私たちの仕事です。</p>
    </div>
    <a href="company.html" class="btn line" style="margin-top:40px">会社案内を見る<span class="arw"></span></a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="ttl rv"><div class="eyebrow">FLOW</div><h2>ご相談から<span class="ul">投稿まで</span></h2></div>
  <div class="flow">{flow_steps()}</div>
</div></section>
{CTA}
</main>""" + FOOTER


def works_cards():
    return """
    <article class="work rv"><div class="vis v1"><span class="chip">YOUTUBE</span>
      <div class="big"><small>YouTube経由の累計売上</small>3,000<em>万円</em></div></div>
      <div class="body"><div class="cat">BtoB｜広告運用ジャンル</div>
        <h3>集客チャンネルで<br>累計売上3,000万円</h3>
        <ul><li>動画本数<b>50<em>本</em></b></li><li>YouTube経由の累計売上<b>3,000<em>万円</em></b></li></ul></div></article>
    <article class="work rv d1"><div class="vis v2"><span class="chip">YOUTUBE</span>
      <div class="big"><small>横動画の再生数</small>34<em>万回</em></div></div>
      <div class="body"><div class="cat">医療クリニック</div>
        <h3>横動画が34万回再生<br>集患とブランディングに好影響</h3>
        <ul><li>横動画の再生数<b>34<em>万回</em></b></li></ul></div></article>
    <article class="work rv d2"><div class="vis v3"><span class="chip">TIKTOK</span>
      <div class="big"><small>1本の動画の再生数</small>436<em>万回</em></div></div>
      <div class="body"><div class="cat">美容系TikTok</div>
        <h3>フォロワー4.7万人<br>1本で436万回再生を記録</h3>
        <ul><li>フォロワー<b>4.7<em>万人</em></b></li><li>累計いいね<b>13.9<em>万</em></b></li></ul></div></article>"""


def flow_steps():
    steps = [("無料診断", "30分のオンライン面談で、御社とSNSの相性を診断します。"),
             ("ご提案・ご契約", "目的と予算に合わせて、プランと運用の方針をご提案します。"),
             ("初期構築", "アカウントの設計と投稿のひな形づくり。初回の撮影は私たちが対応します。"),
             ("企画・撮影", "毎月の企画と台本はNIKAが作成。御社は台本どおりにスマホで撮るだけです。"),
             ("編集・投稿", "編集して投稿。月1回の振り返りで、次の一手を決めます。")]
    return '<span class="bar"></span>' + "".join(
        f'<div class="step"><div class="dot">0{i+1}</div><div><h3>{t}</h3><p>{d}</p></div></div>'
        for i, (t, d) in enumerate(steps))


# ------------------------------------------------------------------ SERVICE
def feat(items):
    return '<div class="feat">' + "".join(
        f'<div class="rv"><i>0{i+1}</i><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(items)) + "</div>"


def plan(cls, en, jp, price, total, rows, tag=""):
    lis = "".join(f"<li>{k}<b>{v}</b></li>" for k, v in rows)
    t = f'<span class="tag">{tag}</span>' if tag else ""
    return f"""<div class="plan {cls} rv">{t}<div class="name">{en}</div><div class="jp">{jp}</div>
      <div class="pr"><small>月額</small><b>{price}</b><em>万円</em><span>（税抜）</span></div>
      <div class="total"><span>毎月の投稿数</span><b>{total}<em>本</em></b></div>
      <ul>{lis}</ul><div class="inc">企画・台本・編集・投稿 すべて込み</div></div>"""


def service():
    anchors = '<div class="anchor-nav fade-in">' + "".join(
        f'<a href="#{a}">{t}</a>' for a, t in [("sns", "SNS総合運用"), ("price", "料金プラン"), ("youtube", "YouTube運用代行"),
                                              ("aio", "AIO・LLMO対策"), ("video", "動画制作・LINE構築"), ("faq", "よくあるご質問")]) + "</div>"
    R = lambda a, b, c, d: [("TikTok（ショート動画）", f"{a}本"), ("Instagram（画像投稿）", f"{b}本"),
                            ("YouTube（横動画）", f"{c}本"), ("YouTube（切り抜き動画）", f"{d}本")]
    return head("サービス｜株式会社NIKA", "SNS総合運用（月5万円〜の定額制）、YouTube運用代行、AIO・LLMO対策、動画制作・LINE構築。") + header("service.html") + page_hero(
        "SERVICE", "サービス",
        "定額のSNS総合運用を中心に、YouTube、AI検索対策、動画制作、LINE構築まで。集客に必要な発信を、ひとつの窓口でまとめて引き受けます。", anchors) + f"""
<main>
<section class="sec" id="sns"><div class="wrap svc-block">
  <div class="side rv"><div class="no">01 — SNS TOTAL SUPPORT</div><h2>3つのSNSを<br><span class="ul">定額で丸ごと</span>運用</h2>
    <p>TikTok・Instagram・YouTubeを、ひとつの定額プランで運用します。媒体ごとに外注先を分ける必要はありません。御社がやることは、台本どおりにスマホで撮ることだけです。</p></div>
  {feat([("企画・台本", "毎月の企画と台本は、NIKAが作成します。何を撮ればいいか迷うことはありません。"),
         ("編集", "AIを取り入れた編集で、テンポよく最後まで見られる動画に仕上げます。"),
         ("投稿・運用", "投稿作業からアカウントの管理まで、まとめて担当します。"),
         ("月1回の振り返り", "数字を見ながら、次の月の企画を一緒に決めます。")])}
</div></section>

<section class="sec warm" id="price"><div class="wrap">
  <div class="ttl center rv"><div class="eyebrow">PRICE</div><h2>月5万円で<br class="sp"><span class="ul">毎月11本</span>の投稿</h2>
    <p>企画・台本・編集・投稿まで、すべて込みの定額制です。</p></div>
  <div class="plans3">
    {plan("", "LIGHT", "ライト", 5, 11, R(2, 4, 1, 4))}
    {plan("rec", "STANDARD", "スタンダード", 10, 18, R(4, 8, 2, 4), "おすすめ")}
    {plan("", "PREMIUM", "プレミアム", 15, 20, R(4, 8, 4, 4))}
  </div>
  <p class="pnote">表示はすべて税抜です。</p>
  <div class="duo">
    <div class="card rv"><div class="lbl">INITIAL</div><h3>初期構築費</h3>
      <div class="big">10<em>万円</em><small>ご契約時の1回のみ（税抜）</small></div>
      <ul><li>アカウントの立ち上げ・設計</li><li>投稿のひな形の作成</li><li>第1回目の撮影対応</li></ul></div>
    <div class="card rv d1"><div class="lbl">CUSTOMIZE</div><h3>同じ月額で力を入れるSNSを選べます</h3><p style="font-size:13px;color:var(--mute);margin-top:6px">例：スタンダード（月10万円）の場合</p>
      <table class="mix"><thead><tr><th></th><th>TikTok</th><th>Instagram</th><th>YouTube横</th></tr></thead>
        <tbody><tr><td>料金表どおり</td><td>4本</td><td>8本</td><td>2本</td></tr>
        <tr><td>TikTok重視</td><td class="hi">12本</td><td>0本</td><td>0本</td></tr>
        <tr><td>YouTube重視</td><td>4本</td><td>0本</td><td class="hi">3本</td></tr></tbody></table></div>
  </div>
  <h3 class="subh rv">オプション</h3>
  <div class="opts">
    <div class="opt rv"><h4>撮影</h4><div class="p">2<em>万円 / 回＋交通費</em></div><p>撮影にお伺いします。</p></div>
    <div class="opt rv d1"><h4>AIO・LLMO対策</h4><div class="p">1<em>万円 / 月</em></div><p>AI検索で紹介されやすくする対策、Googleマップの投稿（月2回）、口コミ返信・よくある質問の更新。</p></div>
    <div class="opt rv d2"><h4>LINE構築</h4><div class="p">10<em>万円＋月1万円</em></div><p>LINE公式アカウントの構築と運用。</p></div>
  </div>
  <h3 class="subh rv">ご契約条件</h3>
  <dl class="terms rv">
    <div><dt>契約期間</dt><dd>最低3ヶ月。その後は1ヶ月ごとの自動更新です。</dd></div>
    <div><dt>解約</dt><dd>解約したい月の前月5日までにお申し出ください。</dd></div>
    <div><dt>素材の提出</dt><dd>ご契約時に決めた毎月の提出日までにお願いします。</dd></div>
    <div><dt>提出がなかった月</dt><dd>制作は翌月まで1ヶ月だけ持ち越せます（翌月末までに納品）。翌月末までに提出がない場合は、その月の分は使用済みとなります。</dd></div>
    <div><dt>お支払い</dt><dd>月額は定額です。素材の提出や制作の有無にかかわらず発生します。</dd></div>
  </dl>
</div></section>

<section class="sec" id="youtube"><div class="wrap svc-block">
  <div class="side rv"><div class="no">02 — YOUTUBE PRODUCE</div><h2>売上につながる<br>YouTubeを<span class="ul">本格的に</span></h2>
    <p>チャンネルの設計から、企画・撮影・編集・分析まで一貫して担当します。BtoBの集客チャンネルでは、動画50本でYouTube経由の累計売上3,000万円につながりました。</p>
    <p style="margin-top:16px;font-weight:700;color:var(--ink)">料金：内容に合わせてお見積りします</p></div>
  {feat([("チャンネル設計", "誰に何を届けるかを決め、勝てるテーマを選びます。"),
         ("企画・台本", "見込み客の悩みと検索のされ方から、見られる企画をつくります。"),
         ("撮影・編集", "撮影に伺い、最後まで見られる動画に仕上げます。"),
         ("分析・改善", "再生数や視聴維持率を見て、毎月の企画を改善します。")])}
</div></section>

<section class="sec warm" id="aio"><div class="wrap svc-block">
  <div class="side rv"><div class="no">03 — AIO / LLMO</div><h2>AIに聞かれたとき<br><span class="ul">御社が答え</span>になる</h2>
    <p>「おすすめの〇〇は？」とAIに聞く人が増えています。ChatGPTやGoogleのAI検索で御社の名前が紹介されるよう、ネット上の情報を整えます。</p>
    <p style="margin-top:16px;font-weight:700;color:var(--ink)">料金：SNS総合運用のオプションとして月1万円（税抜）</p></div>
  {feat([("AI検索対策", "AIが御社を正しく理解し、紹介しやすい情報に整えます。"),
         ("Googleマップの投稿", "月2回、Googleマップに最新の情報を投稿します。"),
         ("口コミ返信・よくある質問の更新", "口コミへの返信と、よくある質問の更新を続けます。")])}
</div></section>

<section class="sec" id="video"><div class="wrap svc-block">
  <div class="side rv"><div class="no">04 — VIDEO &amp; LINE</div><h2>集めたお客様を<br><span class="ul">問い合わせ</span>につなげる</h2>
    <p>広告動画や採用動画の制作、LINE公式アカウントの構築まで。SNSで生まれた興味を、問い合わせや応募につなげる仕組みをつくります。</p></div>
  {feat([("広告動画の制作", "SNS広告で使う縦型動画を制作します。料金はお見積りです。"),
         ("採用動画の制作", "会社の雰囲気と働く人の声が伝わる採用動画を制作します。料金はお見積りです。"),
         ("LINE公式アカウントの構築", "アカウントの構築から配信の運用まで。初期10万円＋運用 月1万円（税抜）。")])}
</div></section>

<section class="sec warm" id="faq"><div class="wrap">
  <div class="ttl center rv"><div class="eyebrow">FAQ</div><h2><span class="ul">よくあるご質問</span></h2></div>
  <div class="faq rv">{faq_items()}</div>
</div></section>
{CTA}
</main>""" + FOOTER


def faq_items():
    qa = [("撮影はしてもらえますか？", "初回の撮影は初期構築に含まれています。2回目以降もオプション（1回2万円＋交通費）で伺います。"),
          ("素材を出せない月はどうなりますか？", "その月の分は、翌月まで1ヶ月だけ持ち越せます。"),
          ("解約はできますか？", "最低3ヶ月のあとは、1ヶ月ごとに解約できます。解約したい月の前月5日までにお申し出ください。"),
          ("どんな業種でも相談できますか？", "はい。業種を問わずご相談いただけます。まずは30分の無料診断で、御社とSNSの相性をお伝えします。"),
          ("SNSの知識がなくても大丈夫ですか？", "大丈夫です。企画・台本はNIKAが毎月作成し、撮り方も初回にお伝えします。")]
    return "".join(f'<details><summary><span class="q">Q</span>{q}<span class="pm"></span></summary><div class="a">{a}</div></details>' for q, a in qa)


# ------------------------------------------------------------------ WORKS
def works():
    def kp(items):
        return '<div class="kpis">' + "".join(f"<div><small>{k}</small><b>{v}</b></div>" for k, v in items) + "</div>"
    yt = '<div class="yt-wide"><div class="vid"><div class="play"></div></div><div class="meta"><span></span><span></span><span></span></div></div>'
    tt = '<div class="phone"><div class="scr tt"><div class="glow"></div><div class="play"></div><div class="side"><i></i><i></i><i></i></div><div class="cap"><b>@beauty</b><span></span><span></span></div></div></div>'
    return head("実績｜株式会社NIKA", "BtoB集客チャンネルでYouTube経由の累計売上3,000万円、医療クリニックの横動画34万回再生、美容系TikTok 1本436万回再生。") + header("works.html") + page_hero(
        "WORKS", "実績", "業種も媒体もさまざまな企業様のSNS・YouTubeを支援してきました。その一部をご紹介します。") + f"""
<main><div class="wrap">
  <article class="case">
    <div class="case-vis rv" style="background:linear-gradient(140deg,#1d1816,#3b2b24)">{yt}
      <div class="kpi"><small>YouTube経由の累計売上</small><b>3,000<em>万円</em></b></div></div>
    <div class="case-body rv d2"><div class="no">CASE 01</div><span class="cat">BtoB｜広告運用ジャンル</span>
      <h2>BtoB向け集客チャンネルで<br><span class="ul">累計売上3,000万円</span></h2>
      <p>広告運用ジャンルのBtoB企業様の集客用YouTubeチャンネルを担当。動画50本で、YouTube経由の累計売上は3,000万円に達しました。</p>
      {kp([("動画本数", '50<em>本</em>'), ("YouTube経由の<br>累計売上", '3,000<em>万円</em>'), ("媒体", '<span style="font-size:22px">YouTube</span>')])}</div>
  </article>
  <article class="case">
    <div class="case-vis rv" style="background:linear-gradient(140deg,#fff3ec,#ffd2bd)">{yt}
      <div class="kpi"><small>横動画の再生数</small><b>34<em>万回</em></b></div></div>
    <div class="case-body rv d2"><div class="no">CASE 02</div><span class="cat">医療クリニック</span>
      <h2>横動画が<span class="ul">34万回再生</span><br>集患とブランディングに好影響</h2>
      <p>医療クリニック様のYouTubeを担当。横動画で34万回再生を記録し、集患とブランディングの両面に良い影響を与えています。</p>
      {kp([("横動画の再生数", '34<em>万回</em>'), ("媒体", '<span style="font-size:22px">YouTube</span>'), ("成果", '<span style="font-size:18px;line-height:1.5;display:block">集患・<br>ブランディング</span>')])}</div>
  </article>
  <article class="case" style="border-bottom:0">
    <div class="case-vis rv" style="background:linear-gradient(140deg,#ff8a63,#ff4a3d)">{tt}
      <div class="kpi"><small>1本の動画の再生数</small><b>436<em>万回</em></b></div></div>
    <div class="case-body rv d2"><div class="no">CASE 03</div><span class="cat">美容系TikTok</span>
      <h2>フォロワー4.7万人<br>1本で<span class="ul">436万回再生</span>を記録</h2>
      <p>美容系アカウントのTikTok運用を担当。フォロワー4.7万人、累計いいね13.9万。1本の動画で436万回再生を記録しました。</p>
      {kp([("フォロワー", '4.7<em>万人</em>'), ("累計いいね", '13.9<em>万</em>'), ("1本の最高再生数", '436<em>万回</em>')])}</div>
  </article>
</div>
{CTA}
</main>""" + FOOTER


# ------------------------------------------------------------------ COMPANY
def company():
    anchors = '<div class="anchor-nav fade-in"><a href="#message">代表メッセージ</a><a href="#origin">社名の由来</a><a href="#values">大切にしていること</a><a href="#outline">会社概要</a></div>'
    return head("会社案内｜株式会社NIKA", "株式会社NIKAの代表メッセージ、社名の由来、会社概要。") + header("company.html") + page_hero(
        "COMPANY", "会社案内", "良いものを持つ会社が、正しく選ばれる世の中へ。NIKAの想いと、会社の概要をご紹介します。", anchors) + """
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
      <p>御社の魅力を、いちばん近くで、いちばん熱く届けます。</p>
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
    <p>ロゴの稲妻は、御社の発信に走らせる衝撃とスピードの象徴です。</p>
  </div>
</div></section>

<section class="sec" id="values"><div class="wrap">
  <div class="ttl rv"><div class="eyebrow">VALUES</div><h2><span class="ul">大切にしていること</span></h2></div>
  <div class="values">
    <div class="value rv"><div class="en-t grad">HONEST</div><h3>正直に伝える</h3><p>相性が合わない場合も、できないことも、最初に正直にお伝えします。</p></div>
    <div class="value rv d1"><div class="en-t grad">DIRECT</div><h3>直接向き合う</h3><p>代表が自ら担当し、御社の声を直接聞いて、すぐに形にします。</p></div>
    <div class="value rv d2"><div class="en-t grad">SMART</div><h3>賢く続ける</h3><p>AIを取り入れた制作で、少ない予算でも長く続けられる発信をつくります。</p></div>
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
        "CONTACT", "お問い合わせ", "30分の無料診断のお申し込み、サービスについてのご質問は、こちらのフォームからお送りください。") + f"""
<main>
<section class="sec warm"><div class="wrap ct">
  <div class="side rv">
    <h2><span class="ul">30分の無料診断</span>で<br>御社とSNSの相性を<br>お伝えします</h2>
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
