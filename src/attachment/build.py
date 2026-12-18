import re, os
import phones
base = open('attachment_v9.html', encoding='utf-8').read()
style = re.search(r'<style>(.*?)</style>', base, re.S).group(1)
s = base.index('<!-- ───────── 01 제안 배경'); e = base.index('</section>', s) + len('</section>')
page1 = base[s:e]
page1 = page1.replace('<span><b>01</b> / 12</span>', '<span><b>01</b> / 12</span>')
page1 = page1.replace('<span>* 토스인사이트(2026)</span>', '<span>* 토스인사이트(2026) [4]</span>')
assert page1.count('지키면 결과가 다르다')==1
page1 = page1.replace('지키면 결과가 다르다', '지킨 사람은 손실 경험이 적었다')

page1=page1.replace('<section class="page">','<section class="page p01">',1)
_ban='<div class="banner">손절 라인은'
assert page1.count(_ban)==1
page1=page1.replace(_ban,'<div class="why"><b>왜 지금</b><span>상반기 급등장 뒤 투자자예탁금 <em>139.7조 원(6월) → 85.2조 원(11월)</em><span class="ref">[11]</span></span><span class="w2">첫 하락장을 겪는 새 손님이 손실을 키우고 떠나기 쉬운 때입니다.</span></div>\n  '+_ban)
CHART01 = '''<svg viewBox="0 0 300 150" font-family="Noto Sans CJK KR">
          <line x1="14" y1="122" x2="290" y2="122" stroke="#c9d1cd" stroke-width="1"/>
          <rect x="36" y="71.8" width="58" height="50.2" fill="#1f8a5b"/>
          <text x="65" y="64" font-size="13" font-weight="900" text-anchor="middle" fill="#1f8a5b">23.9%</text>
          <text x="65" y="136" font-size="9" text-anchor="middle" fill="#333">원칙대로 손절</text>
          <rect x="121" y="33.4" width="58" height="88.6" fill="#c2452d" opacity=".9"/>
          <text x="150" y="25.6" font-size="15" font-weight="900" text-anchor="middle" fill="#c2452d">42.2%</text>
          <text x="150" y="136" font-size="9" font-weight="700" text-anchor="middle" fill="#c2452d">계속 보유 (버티기)</text>
          <rect x="206" y="70.8" width="58" height="51.2" fill="#e0a08f"/>
          <text x="235" y="63" font-size="13" font-weight="900" text-anchor="middle" fill="#b8614c">24.4%</text>
          <text x="235" y="136" font-size="9" text-anchor="middle" fill="#333">추가 매수</text>
        </svg>'''
import re as _re
_s=page1.index('<svg viewBox="0 0 300 150"'); _e=page1.index('</svg>',_s)+6
page1=page1[:_s]+CHART01+page1[_e:]
for _a,_b in [('<b>01</b>원칙대로 손절한 투자자','<b>01</b>손실 종목에 대한 대응'),
  ('(최근 1년 응답 비율, 국내 개인투자자 1,000명)','(응답 비율, 국내 개인투자자 1,000명)'),
  ('<h3>01 지킨 사람은 손실 경험이 적었다</h3>','<h3>01 가장 흔한 대응은 버티기</h3>'),
  ('미리 정한 원칙대로 손절하는 투자자는 손실 경험이<br><b>26.5%</b>로, 계속 보유하는 투자자(41.7%)보다 낮았습니다.<br>하지만 이렇게 답한 투자자는 <b>23.9%</b>뿐이었습니다.',
   '손실 종목을 <b>계속 보유</b>한다는 응답이 가장 많았습니다.<br>원칙대로 손절하는 투자자는 최근 1년 손실 경험이<br><b>26.5%</b>로, 계속 보유하는 투자자(41.7%)보다 낮았습니다.'),
  ('기준 그대로 종료 <tspan','고치지 않고 끝남 <tspan'),
  ('손실은 작게, 이익은 크게 (왜도 +0.3)','손실은 작게, 이익은 크게'),
  ('이익은 작게, 손실은 크게 (왜도 −3.29)','이익은 작게, 손실은 크게')]:
    assert page1.count(_a)==1,_a; page1=page1.replace(_a,_b)

extra = open('extra.css', encoding='utf-8').read()
body = ''
for part in ['part_a.html', 'part_b.html', 'part_c.html']:
    if os.path.exists(part):
        body += open(part, encoding='utf-8').read() + '\n'
rep = {
 '{{PAGE1}}': page1.replace(' / 12</span>', ' / 13</span>'),
 '{{PHONE_FIX}}': phones.fix(), '{{PHONE_FIX_M}}': phones.fix(markers=True),
 '{{PHONE_BEFORE}}': phones.before(),
 '{{PHONE_START_M}}': phones.start(markers=True), '{{PHONE_NEAR_M}}': phones.near(markers=True),
 '{{PHONE_PROMISE_M}}': phones.promise(markers=True),
 '{{PHONE_REVIEW}}': phones.review(), '{{PHONE_MONTH}}': phones.month(),
 '{{PHONE_NEXT_M}}': phones.nextline(markers=True),
}
for k, v in rep.items(): body = body.replace(k, v)
body = re.sub(r'<div class="foot"><span>.*?</span><span>(.*?)</span></div>', r'<div class="foot"><span></span><span>\1</span></div>', body)
body = re.sub(r'\s*<span class="map">.*?</span>', '', body)
body = body.replace(' / 12</span>', ' / 13</span>')
page1 = page1
html = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<title>처음 다짐 | 하나증권 청년금융아이디어 공모전 첨부자료</title>
<style>{style}
{extra}</style></head><body>
{body}
</body></html>'''
open('attachment_v12.html', 'w', encoding='utf-8').write(html)
print('ok', html.count('<section'))
