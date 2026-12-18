"""휴대폰 목업 HTML 조각 (모두 가상 화면)."""

def frame(inner, overlay="", tab="주식"):
    tabs = "".join(f'<span class="{"on" if x==tab else ""}">{x}</span>' for x in ["홈","관심","주식","주문내역","MY"])
    return f'''<div class="phone"><div class="notch"></div><div class="scr">
<div class="sbar"><span>9:41</span><span>5G ▮▮▮</span></div>
{inner}
<div class="nav">{tabs}</div>
</div>{overlay}</div>'''

def _mk(markers):
    if not markers:
        return lambda *a, **k: ""
    return lambda n, top, left, cls="": f'<div class="mk {cls}" style="top:{top}mm;left:{left}mm">{n}</div>'

def fix(markers=False, mk=None):
    m = _mk(markers)
    inner = '''<div class="ah"><span class="bk">‹</span>손절가 정정</div>
<div class="sbody">
  <div class="stk"><b>가나전자</b> · 10주 보유 · 매수가 10,000원</div>
  <svg viewBox="0 0 200 70" style="width:100%;height:13mm;display:block;margin-bottom:1mm" font-family="Noto Sans CJK KR">
    <rect x="0" y="0" width="200" height="70" fill="#f7f9f8" rx="4"/>
    <polyline points="4,10 20,14 36,11 52,22 68,27 84,25 100,34 116,38 132,43 146,41 160,47 172,46" fill="none" stroke="#1b2421" stroke-width="1.6"/>
    <circle cx="172" cy="46" r="2.4" fill="#1b2421"/>
    <line x1="4" y1="40" x2="150" y2="40" stroke="#1f8a5b" stroke-width="1.6"/>
    <text x="152" y="42.5" font-size="7" fill="#1f8a5b" font-weight="700">처음 9,200</text>
    <line x1="4" y1="52" x2="150" y2="52" stroke="#9aa5a0" stroke-width="1.2" stroke-dasharray="3 2"/>
    <text x="152" y="54.5" font-size="7" fill="#7b8580">현재 9,000</text>
    <line x1="4" y1="63" x2="150" y2="63" stroke="#c2452d" stroke-width="1.4" stroke-dasharray="3 2"/>
    <text x="152" y="65.5" font-size="7" fill="#c2452d" font-weight="700">변경 8,800</text>
  </svg>
  <table class="tbl">
    <tr><th>기준</th><th class="r">손절가</th><th class="r">이 가격에 팔리면</th></tr>
    <tr class="first"><td>처음 다짐<span class="badge">03.04</span></td><td class="r">9,200원</td><td class="r">−8,000원</td></tr>
    <tr><td>현재</td><td class="r">9,000원</td><td class="r">−10,000원</td></tr>
    <tr><td><b>변경 예정</b></td><td class="r"><b>8,800원</b></td><td class="r loss">−12,000원</td></tr>
  </table>
  <div class="alert">이번 변경은 200원이지만, 설정가 기준<br>손실액은 처음보다 4,000원 커집니다</div>
  <div class="aibox"><span class="aitag">AI</span><span>처음 다짐(03.04) 이후 <b>공시 1건</b><br>실적 발표 일정 · <u>원문 보기</u> <span style="color:#6b7f9e">· 10:20 기준</span></span></div>
  <div class="memoq">처음 다짐 메모 · <b>"실적이 꺾이면 정리"</b></div>
  <div class="btns"><div>취소</div><div class="pri">변경하기</div></div>
  <div class="fine">설정 수량이 설정가에 팔린다고 가정한 값이며, 실제와 다를 수 있습니다.</div>
</div>'''
    pos = mk or {1: (43.5, -2.5), 2: (43.5, 56.5), 3: (66.5, -2.5), 4: (78.5, -2.5), 5: (96.5, -2.5)}
    ov = "".join(m(n, t, l) for n, (t, l) in pos.items())
    return frame(inner, ov)

def before():
    inner = '''<div class="ah"><span class="bk">‹</span>정정 주문</div>
<div class="sbody">
  <div class="stk"><b>가나전자</b> · 손절 감시주문</div>
  <div class="field dis"><span class="k">현재 설정가</span><span class="v">9,000원</span></div>
  <div class="field"><span class="k">정정 가격</span><span class="v">8,800원</span></div>
  <div class="field dis"><span class="k">수량</span><span class="v">10주</span></div>
  <div class="field dis"><span class="k">주문 유형</span><span class="v" style="font-size:7pt">손절(감시)</span></div>
  <div class="btns"><div class="pri" style="background:#6b7570">정정</div></div>
  <div class="fine" style="margin-top:4mm;color:#b0b8b4">처음 정한 9,200원과 바꾼 횟수는<br>주문 내역에서 따로 찾아야 합니다.</div>
</div>'''
    return frame(inner)

def start(markers=False, mk=None):
    m = _mk(markers)
    inner = '''<div class="ah"><span class="bk">‹</span>다짐 정하기</div>
<div class="sbody">
  <div class="stk"><b>가나전자</b> · 10주 매수 체결 · 10,000원</div>
  <div class="okbox" style="background:#f4f6f5;color:#1b2421">이 종목의 손절·익절 라인을<br>지금 정해 둘까요?<small>내 기본 다짐(손절 −8% · 익절 +15%)으로 채웠어요</small></div>
  <div class="field"><span class="k">손절가</span><span class="v">9,200원<small>−8%</small></span></div>
  <div class="field"><span class="k">익절가</span><span class="v">11,500원<small>+15%</small></span></div>
  <div class="field"><span class="k">다짐 메모 <small style="color:#9aa5a0">(선택)</small></span><span class="v" style="font-size:7pt">"실적이 꺾이면 정리"</span></div>
  <div class="field"><span class="k">자동 매도 <small style="color:#9aa5a0">(선택)</small></span><span class="tg off"><i></i>같은 가격에 걸기</span></div>
  <div class="field"><span class="k">약속 모드 <small style="color:#9aa5a0">(선택)</small></span><span class="tg off dim"><i></i>자동 매도 시</span></div>
  <div class="btns"><div>나중에</div><div class="pri">다짐하기</div></div>
  <div class="skip">다시 묻지 않기</div>
  
</div>'''
    pos = mk or {1: (28.5, -2.5), 2: (63.5, -2.5), 3: (73.5, -2.5), 4: (82.8, -2.5)}
    ov = "".join(m(n, t, l) for n, (t, l) in pos.items())
    return frame(inner, ov)

def near(markers=False, mk=None):
    m = _mk(markers)
    inner = '''<div class="noti"><div class="nh"><span>처음 다짐</span><span>지금</span></div>
<b>가나전자가 처음 다짐한 손절선 9,200원까지 2.1% 남았어요</b>
<div class="nm">다짐 메모 · "실적이 꺾이면 정리"</div></div>
<div class="ah"><span class="bk">‹</span>보유 종목</div>
<div class="sbody">
  <div class="hold on"><div class="hr"><b>가나전자</b><span>9,395원 <em class="loss">−6.1%</em></span></div>
    <div class="dbar"><i style="width:79%"></i></div>
    <div class="dl"><span>처음 다짐 손절 9,200원</span><span><b>2.1% 남음</b></span></div></div>
  <div class="hold past"><div class="hr"><b>마루식품</b><span>8,640원 <em class="loss">−13.6%</em></span></div>
    <div class="dl"><span>처음 다짐 손절 9,000원</span><span><b>지났어요 · 보유 중</b></span></div>
    <div class="pick"><span>매도 화면</span><span>다시 정하기</span><span>보유 이유 남기기</span></div></div>
  <div class="hold"><div class="hr"><b>다나바이오</b><span>20,600원 <em style="color:#1f8a5b">+3.0%</em></span></div>
    <div class="dl"><span>처음 다짐 손절 18,400원</span><span>10.7% 남음</span></div></div>
  <div class="hold"><div class="hr"><b>라온ETF</b><span>12,050원 <em style="color:#1f8a5b">+0.4%</em></span></div>
    <div class="dl"><span>라인 없음 · 정기 매수</span><span>알림 꺼짐</span></div></div>
  
</div>'''
    pos = mk or {1: (8, -2.5), 2: (45, -2.5), 3: (58, -2.5)}
    ov = "".join(m(n, t, l) for n, (t, l) in pos.items())
    return frame(inner, ov)

def promise(markers=False, mk=None):
    m = _mk(markers)
    inner = '''<div class="ah"><span class="bk">‹</span>손절가 정정</div>
<div class="sbody">
  <div class="stk"><b>가나전자</b> · 10주 보유 · 매수가 10,000원</div>
  <table class="tbl">
    <tr><th>기준</th><th class="r">손절가</th><th class="r">이 가격에 팔리면</th></tr>
    <tr class="first"><td>처음 다짐<span class="badge">03.04</span></td><td class="r">9,200원</td><td class="r">−8,000원</td></tr>
    <tr><td><b>변경 예정</b></td><td class="r"><b>9,000원</b></td><td class="r loss">−10,000원</td></tr>
  </table>
  <div class="aibox"><span class="aitag">AI</span><span>처음 다짐 이후 <b>확인된 공시·뉴스 없음</b></span></div>
  <div class="pbx"><b>약속 모드가 켜져 있어요</b>손절선을 넓히는 변경은 <b>다음 거래일<br>8시</b>에 적용돼요. 그 전에 9,200원에<br>닿으면 처음 다짐대로 매도됩니다.</div>
  <div class="btns"><div>취소</div><div class="pri">확인하고 예약</div></div>
  <div class="now"><span>바로 되는 것</span>지금 팔기 · 손절선 좁히기</div>
  <div class="fine">약속 모드는 자동 매도를 걸 때 손님이 켜요. 끄기와 감시주문 삭제도 정한 시간 뒤에 적용돼요.</div>
</div>'''
    pos = mk or {1: (56.5, -2.5), 2: (79.5, -2.5), 3: (86.5, -2.5)}
    ov = "".join(m(n, t, l) for n, (t, l) in pos.items())
    return frame(inner, ov)

def review():
    inner = '''<div class="ah"><span class="bk">‹</span>다짐 기록</div>
<div class="sbody">
  <div class="stk"><b>가나전자</b> · 손절 계획 · <span style="color:#0f6b55;font-weight:700">체결</span> <span class="done k2">알고 바꿔 마침</span></div>
  <div class="tl">
    <div><b>처음 다짐 · 9,200원</b> <span class="loss" style="font-weight:500">−8%</span><br><span class="d">03.04 · 메모 "실적이 꺾이면 정리"</span></div>
    <div class="ch"><b>정정 · 9,000원</b> −10% <span class="ait px">공시·뉴스 없음</span><br><span class="d">03.11 · 사유 없음</span></div>
    <div class="ch"><b>정정 · 8,800원</b> −12% <span class="ait nw">공시 1건</span><br><span class="d">03.12 · "실적 발표 보고 판단"</span></div>
    <div class="ex"><b>체결 · 8,800원</b><br><span class="d">03.18 · 손실 12,000원</span></div>
  </div>
  <div class="mcard" style="margin-top:1mm"><div class="h">처음 다짐과 비교</div><b>손절 폭 +4%p · 정정 2회</b><br><span style="font-size:6pt;color:#8a5a12">그중 공시·뉴스 없이 넓힌 변경 1회</span></div>
  <div class="feel"><div class="h">거래를 마치며 느낀 점</div>"발표 보고 판단한다더니,<br>결국 기다리기만 했다."<div class="r">저장</div></div>
</div>'''
    return frame(inner, tab="MY")

def month():
    inner = '''<div class="ah"><span class="bk">‹</span>11월 다짐 기록</div>
<div class="sbody">
  <div class="tabs"><span class="on">요약</span><span>흔들린 때</span><span>느낀 점</span></div>
  <div class="mcard"><div class="h">이번 달 다짐 8개</div>
    <div class="trio"><div class="gn"><b>4</b>다짐대로</div><div><b>3</b>알고 바꿈</div><div><b>1</b>진행 중</div></div>
    <div class="up">다짐대로 마친 계획, 지난달보다 <b>+2</b></div>
  </div>
  <div class="mcard"><div class="h">언제 흔들렸나</div>
    <div class="mb"><span>장 시작 30분</span><i style="width:72%"></i><b>3</b></div>
    <div class="mb"><span>장중</span><i style="width:24%"></i><b>1</b></div>
    <div class="mb"><span>장 마감 전</span><i style="width:2%"></i><b>0</b></div>
  </div>
  <div class="pat">손절선을 넓힌 3번 중 2번은<br>확인된 공시·뉴스가 없을 때였어요</div>
  <div class="mcard"><div class="h">라인을 지난 뒤</div><b>평균 3일 더 보유</b> <span style="font-size:5.8pt;color:#7b8580">· 2개 계획</span></div>
  <div class="mcard" style="background:#f4f9f6;margin-bottom:0"><div class="h">12월 다짐 한 줄</div><b style="color:#0f6b55">장 시작 30분은 라인을 건드리지 않기</b></div>
</div>'''
    return frame(inner)

def nextline(markers=False, mk=None):
    m = _mk(markers)
    inner = '''<div class="ah"><span class="bk">‹</span>다짐 정하기</div>
<div class="sbody">
  <div class="stk"><b>다나바이오</b> · 5주 매수 체결 · 20,000원</div>
  <div class="okbox" style="background:#fff5e6;color:#8a5a12">지난 3개 계획에서 손절선을 6번 옮겼고, 5번은 확인된 공시·뉴스가 없을 때였어요.</div>
  <div class="feel2"><span>지난번 느낀 점</span>"발표 보고 판단한다더니, 결국 기다리기만 했다."</div>
  <div class="sug"><div><b>자동 매도와 약속 모드를 켜 볼까요?</b>넓히는 변경을 다음 거래일 8시에 적용해요</div><span>켜기</span></div>
  <div class="field"><span class="k">손절가</span><span class="v">18,400원<small>−8%</small></span></div>
  <div class="field"><span class="k">익절가</span><span class="v">23,000원<small>+15%</small></span></div>
  <div class="field dis"><span class="k">지난 기록 보기</span><span class="v" style="font-size:7pt;color:#0f6b55">다짐 기록 ›</span></div>
  <div class="btns"><div>나중에</div><div class="pri">이 라인으로 다짐하기</div></div>
</div>'''
    pos = mk or {1: (28.5, -2.5), 2: (41, -2.5), 3: (54, -2.5)}
    ov = "".join(m(n, t, l) for n, (t, l) in pos.items())
    return frame(inner, ov)
