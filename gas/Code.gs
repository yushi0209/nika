// 株式会社NIKA ホームページのお問い合わせフォーム受付
// フォームの内容を、このスクリプトの持ち主のGmailに送る
function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.website) return out_('ok'); // ロボット対策（見えない欄に入力があれば捨てる）
  if (!p.company || !p.name || !p.email) return out_('missing');

  var to = Session.getEffectiveUser().getEmail();
  var body = [
    'ホームページからお問い合わせが届きました。',
    '',
    '■会社名：' + p.company,
    '■お名前：' + p.name,
    '■メールアドレス：' + p.email,
    '■電話番号：' + (p.tel || '（なし）'),
    '■ご興味のあるサービス：' + (p.services || '（選択なし）'),
    '■ご相談内容：',
    p.message || '（なし）',
    '',
    '受付日時：' + Utilities.formatDate(new Date(), 'Asia/Tokyo', 'yyyy/MM/dd HH:mm')
  ].join('\n');

  MailApp.sendEmail({
    to: to,
    replyTo: p.email,
    subject: '【NIKA HP】お問い合わせ：' + p.company + '　' + p.name + '様',
    body: body,
    name: 'NIKA ホームページ'
  });
  return out_('ok');
}

function doGet() { return out_('NIKA form endpoint'); }

function out_(s) { return ContentService.createTextOutput(s); }
