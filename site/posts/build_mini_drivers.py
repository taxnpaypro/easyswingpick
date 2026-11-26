import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["mini"] = "radial-gradient(120% 120% at 80% 0%,#2a3f63 0%,#142238 55%,#0a1220 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)  # narrow tables fit phones without side-scroll

# ---- price / spec pages actually opened on 2026-11-26 (owner rule: every price has its own source + check date)
U = dict(
 tm="https://www.taylormadegolf.com/R7-Quad-Mini-Driver/DW-TC416.html?lang=en_US",
 ti="https://www.globalgolf.com/golf-clubs/1092074-titleist-gts300-mini-driver/",
 tipr="https://mediacenter.titleist.com/en-US/267629-titleist-introduces-new-gts300-mini-driver/",
 cw="https://www.callawaygolf.com/golf-clubs/drivers/drivers-2026-quantum-mini.html",
 co="https://www.pgatoursuperstore.com/king-tec-mini-driver/2000000058204.html",
 te="https://www.touredge.com/products/exotics-mini-driver",
 px="https://www.pxg.com/products/secret-weapon-mini-driver-2027",
)
def S(k, ko):
    lab = {"tm": "TaylorMade", "ti": "GlobalGolf", "cw": "Callaway", "co": "PGA TOUR Superstore", "te": "Tour Edge", "px": "PXG"}[k]
    if ko and k in ("tm", "cw", "te", "px"): lab += " 공식"
    return B.src(lab, U[k], ko)

PRICE = {
 "tm": ("$399.99 할인가(정가 $479.99)", "$399.99 sale (reg. $479.99)"),
 "ti": ("$549.99", "$549.99"),
 "cw": ("$549.99", "$549.99"),
 "co": ("$479.99", "$479.99"),
 "te": ("$399.99", "$399.99"),
 "px": ("$499.00부터", "from $499.00"),
}
def P(k, ko=True): return PRICE[k][0 if ko else 1] + S(k, ko)

def spec_table(ko):
    H = ["모델", "로프트", "헤드", "기본 길이", "MyGolfSpy 점수", "티샷 캐리", "페어웨이 캐리", "미국 가격"] if ko else \
        ["Model", "Lofts", "Head", "Stock length", "MyGolfSpy score", "Tee carry", "Turf carry", "US price"]
    yd = "yd"
    rows = [
     ["<b>TaylorMade R7 Quad</b>", "11.5° · 13.5° · 15.5°(RH)" if ko else "11.5°, 13.5°, 15.5° (RH)", "305cc", '43.75"', "8.9 (1위)" if ko else "8.9 (#1)", "238.97" + yd, "224.72" + yd, P("tm", ko)],
     ["<b>Titleist GTS300</b>", "13°", "305cc", '43.5"', "8.8 (2위)" if ko else "8.8 (#2)", "235.96" + yd, "224.17" + yd, P("ti", ko)],
     ["<b>Callaway Quantum Mini</b>", "11.5° · 13.5°" if ko else "11.5°, 13.5°", "340cc", '44"', "8.7 (3위)" if ko else "8.7 (#3)", "238.03" + yd, "222.67" + yd, P("cw", ko)],
     ["<b>Cobra KING TEC Mini (TEC-MD)</b>", "13.5°", "303cc", '43.75"', "8.5", "232.61" + yd, "220.53" + yd, P("co", ko)],
     ["<b>Tour Edge Exotics Mini</b>", "11.5° · 13.5°" if ko else "11.5°, 13.5°", "280cc", '43.75"', "—", "232.56" + yd, "218.61" + yd, P("te", ko)],
     ["<b>PXG Secret Weapon</b>", "13°", "300cc", '43.25"', "—", "234.35" + yd, "223.09" + yd, P("px", ko)],
    ]
    note = ("※ 점수·캐리: MyGolfSpy Best Mini Drivers of 2026(테스터 18명, 클럽 스피드 90mph 이상). '—'는 해당 글에 종합 점수가 공개되지 않은 모델입니다. "
            "로프트·헤드·길이는 각 제조사 페이지 기준이며, Titleist 길이는 Titleist 보도자료, Cobra 사양은 PGA TOUR Superstore 페이지 기준입니다. "
            "PXG 가격·사양은 현재 판매 중인 2027년형 페이지 기준이라, MyGolfSpy가 테스트한 모델과 다를 수 있습니다.") if ko else \
           ("Scores and carry: MyGolfSpy Best Mini Drivers of 2026 (18 testers, 90+ mph club speed). '—' means no overall score was published for that model. "
            "Lofts, head size and length are from each maker's page; Titleist length is from its press release and Cobra specs from PGA TOUR Superstore. "
            "PXG price and specs are from its current 2027 model page, which may differ from the model MyGolfSpy tested.")
    return B.table(H, rows) + SM.format(note)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("미니 드라이버란:")+"헤드 280~340cc, 길이 43~44인치 안팎의 '짧고 작은 드라이버'. 3번 우드와 드라이버 사이를 메웁니다.",
 b("테스트 결과:")+"MyGolfSpy 2026 테스트 1위 TaylorMade R7 Quad, 2위 Titleist GTS300, 3위 Callaway Quantum Mini. 페어웨이에서 가장 정확한 모델은 Cobra KING TEC.",
 b("시니어에게:")+"드라이버보다 멀리 가는 클럽이 아니라 '더 일정한 티샷'용입니다. 잔디 위에서 자주 칠 생각이면 13° 이상 로프트를 고르거나 5·7번 우드가 나을 수 있습니다."]) + \
"<p>요즘 골프 용품에서 가장 빠르게 커지는 분야가 <b>미니 드라이버</b>입니다. 최근에는 PING도 신제품 G450 시리즈와 함께 13° 단일 로프트의 <b>G450 MiniMax</b>를 USGA 적합 목록에 올렸습니다. MyGolfSpy는 PING이 소매용 미니 드라이버가 없던 마지막 주요 브랜드였다고 짚었습니다. 이제 TaylorMade, Titleist, Callaway, Cobra, Tour Edge, PXG, PING까지 거의 모든 브랜드가 미니 드라이버를 내놓은 셈입니다.</p>" + \
"<p>그런데 미니 드라이버가 시니어 골퍼에게도 좋은 선택일까요? 드라이버가 자꾸 휘거나, 드라이버와 3번 우드 거리가 별 차이 없다면 고민해 볼 만합니다. 이 글에서는 MyGolfSpy의 2026 미니 드라이버 테스트(6개 모델)와 '티 vs 페어웨이' 데이터, GOLF.com·National Club Golfer(NCG)·GolfWRX의 평가를 모아 <b>누구에게 맞고 누구에게 안 맞는지</b>, 그리고 모델별 장단점과 확인한 미국 가격을 정리했습니다.</p>" + \
"<h2>1. 미니 드라이버, 무엇이 다른가</h2>" + \
"<p>일반 드라이버는 헤드가 460cc, 길이가 45인치 이상인 경우가 많습니다. 이번에 비교한 미니 드라이버는 헤드가 <b>280~340cc</b>, 기본 길이가 <b>43.25~44인치</b>입니다(각 제조사 페이지 기준). 헤드가 작고 샤프트가 짧으니 스윙이 다루기 쉬워지는 대신, 드라이버만큼의 관용성과 최대 거리는 기대하기 어렵습니다.</p>" + \
"<p>MyGolfSpy가 1년 동안의 테스트를 돌아보며 내린 결론이 핵심입니다. 미니 드라이버는 <b>거리에서 일반 드라이버를 이기지 못했지만</b>, 일반 드라이버 길이를 힘들어하는 골퍼에게 <b>발사 조건을 다루기 쉽고 반복성이 좋다</b>는 데 가치가 있었다고 합니다. 많은 티샷에서는 속도보다 믿을 수 있는지가 더 중요했다는 평가입니다.</p>" + \
B.check([
 "<b>드라이버와 3번 우드 티샷 거리가 비슷하다면:</b> TaylorMade 피터 Eero는 바로 이런 골퍼에게 미니 드라이버가 도움이 된다고 했습니다(제조사 기사의 의견).",
 "<b>드라이버가 길어서 일정하게 맞지 않는다면:</b> MyGolfSpy가 말한 미니 드라이버의 가치가 바로 이 부분입니다.",
 "<b>드라이버를 아예 빼는 건 신중하게:</b> GOLF.com의 Jake Morrow는 미니 드라이버로 드라이버를 대신하지 말라고 조언합니다."]) + \
"<h2>2. 티에서 칠 때 vs 잔디에서 칠 때 (MyGolfSpy 데이터)</h2>" + \
"<p>미니 드라이버를 살 때 가장 먼저 정할 것은 <b>주로 티에 올려 칠지, 페어웨이에서도 칠지</b>입니다. MyGolfSpy는 2026년에 테스트한 6개 모델을 두 조건에서 모두 쳐서 평균을 비교했습니다.</p>" + \
TN(["항목 (6개 모델 평균)", "잔디(페어웨이)", "티"], [
 ["클럽 스피드", "100.8mph", "102.3mph"],
 ["볼 스피드", "143.5mph", "146.1mph"],
 ["발사각", "10.7°", "13.3°"],
 ["스핀", "3,345rpm", "3,167rpm"],
 ["최고 높이", "26.9yd", "34.1yd"],
 ["캐리", "226.2yd", "237.4yd"],
 ["직진 샷 비율", "55.8%", "51.8%"]]) + \
SM.format("※ 출처: MyGolfSpy, \"Mini Driver Off the Tee vs. Off the Fairway: What The Data Shows\".") + \
"<p>티에 올리면 캐리가 평균 약 11야드 늘었는데, MyGolfSpy는 볼 스피드 차이(2.6mph)보다 <b>발사 조건 차이</b>가 대부분이라고 설명합니다. 반대로 6개 모델 모두 티에서 칠 때 좌우로 더 흩어졌습니다. 또 잔디에서는 스핀이 가장 많은 두 모델이 종합 성적 1·2위였고, 티에서는 스핀이 가장 적은 모델이 1위였습니다. MyGolfSpy의 조언은 이렇습니다. <b>주로 티샷용이면 거리 숫자를, 페어웨이에서 칠 거라면 정확도와 약간의 스핀을</b> 보라는 것입니다.</p>" + \
"<p>시니어 골퍼라면 한 가지를 더 생각해야 합니다. 이 테스트의 평균 클럽 스피드는 100mph 안팎이었는데도 잔디에서 친 발사각은 10.7°에 그쳤습니다. 헤드스피드가 이보다 느리다면 잔디 위 공을 미니 드라이버로 띄우기는 더 어려울 수 있습니다. 이 경우 페어웨이용으로는 <a href='/blog/senior-fairway-woods-2026'>5번·7번 우드</a>가 더 현실적인 선택일 수 있습니다.</p>" + \
"<h2>3. 2026 미니 드라이버 비교표</h2>" + \
"<p>MyGolfSpy는 거리 40%, 정확도 35%, 관용성 25%로 점수를 매겼고, 티샷 80%·페어웨이 20% 비중으로 계산했습니다. 아래 가격은 각 제조사·판매점 페이지에서 직접 확인한 값이며, 옆에 출처와 확인일을 적었습니다.</p>" + \
spec_table(True) + \
"<p>참고로 GolfWRX 포럼 회원 투표(2026 Members' Choice)에서는 TaylorMade R7 Quad가 29%로 1위, Callaway Quantum이 25%, Titleist GTS300이 23%였습니다. NCG(2026년 6월)는 R7 Quad를 'Top Pick', Cobra KING TEC을 '가장 관용성 높은 모델', Quantum Mini를 '티샷 최고' 모델로 꼽았습니다.</p>" + \
"<h2>4. 모델별 장단점</h2>" + \
card("TaylorMade", "R7 Quad Mini Driver", P("tm"), "MyGolfSpy 2026 종합 1위(8.9). 티·잔디 두 조건 모두에서 가장 멀리 나갔습니다.",
     ["MyGolfSpy 거리 점수 9.2, 티샷 캐리 1위", "로프트 3가지(11.5·13.5·15.5°)와 무게추 4개로 조절 폭이 넓음", "NCG 'Top Pick', GolfWRX 회원 투표 1위"],
     ["MyGolfSpy: 관용성이 약점(8.2), 샷 흩어짐이 가장 작은 편은 아님", "GOLF.com: 많은 골퍼에게는 '너무 멀리' 가서 3번 우드 역할과 겹칠 수 있음"],
     "드라이버 대신 티샷용으로 쓸 거리형 미니를 찾는 분. 잔디에서도 쓰려면 13.5° 이상") + \
card("Titleist", "GTS300 Mini Driver", P("ti", True), "MyGolfSpy 2026 종합 2위(8.8). 티와 잔디 성능 차이가 가장 작은 '양쪽 다 되는' 미니입니다.",
     ["정확도 8.8·관용성 8.5로 고른 성적", "MyGolfSpy: 티와 잔디 사이 결과가 가장 일정", "Titleist: 305cc 헤드로 이전 GT280보다 크고 안정적"],
     ["MyGolfSpy: 순수 드라이버 대체용으로는 R7·Quantum이 더 낫다", "로프트 13° 한 가지, 가격도 높은 편"],
     "티샷과 페어웨이를 반반 쓰려는 분") + \
card("Callaway", "Quantum Mini Driver", P("cw"), "MyGolfSpy 2026 3위(8.7). 티샷 캐리 2위권이면서 R7보다 미스 폭이 좁았습니다.",
     ["거리 9.2·정확도 8.8, 'NCG 티샷 최고'", "MyGolfSpy: 드라이버를 직접 대신할 수 있는 두 모델 중 하나", "헤드 340cc로 비교 모델 중 가장 커서 티샷이 편안함"],
     ["MyGolfSpy: 잔디에서 치면 성적이 하위권으로 떨어짐", "NCG: '땅에서 치기 어렵다'"],
     "거의 티샷용으로만 쓸 분, 큰 헤드가 편한 분") + \
card("Cobra", "KING TEC Mini (TEC-MD)", P("co"), "MyGolfSpy 2026 '관용성 최고'·'페어웨이 최고'. 잔디에서 가장 정확했습니다.",
     ["관용성 9.1(테스트 최고), 잔디에서 평균 반 야드만 벗어남", "FutureFit33 호젤로 로프트·라이 ±2° 조절", "GOLF.com: 가장 많은 골퍼에게 맞는 미니"],
     ["MyGolfSpy: 거리는 경쟁 모델보다 짧음(거리 8.0)", "기본 로프트 13.5° 한 가지"],
     "페어웨이에서도 자주 칠 분, 정확성이 거리보다 중요한 분") + \
card("Tour Edge", "Exotics Mini Driver", P("te"), "MyGolfSpy 테스트에서 가장 짧았지만 가장 플레이하기 쉬웠고 흩어짐이 가장 작았습니다.",
     ["MyGolfSpy: '실제로 쓸 수 있는 3번 우드 대체 클럽'", "40g대 경량 샤프트(Ventus 40) 선택 가능", "비교 모델 중 가장 낮은 축의 가격"],
     ["테스트에서 거리는 가장 짧음", "280cc로 가장 작은 헤드, 오른손용만"],
     "3번 우드가 어려운 분, 가벼운 샤프트가 필요한 분, 예산을 아끼려는 분") + \
card("PXG", "Secret Weapon Mini Driver", P("px"), "NCG가 '가장 다재다능한 모델'로 꼽았지만, MyGolfSpy 데이터에서는 잔디에서 흩어짐이 가장 컸습니다.",
     ["무게추 4개(7.5g×2, 2.5g×2)와 조절 호젤", "NCG: 관용성·컨트롤·거리의 균형"],
     ["MyGolfSpy: 두 조건 모두 스트로크 게인드 최하위, '무작정 사지 말고 피팅부터'", "현재 판매 모델은 2027년형이라 테스트 모델과 다를 수 있음"],
     "피팅을 받고 살 분") + \
"<div class='note'><b>PING G450 MiniMax는?</b> MyGolfSpy에 따르면 13° 한 가지 로프트로 USGA 적합 목록에 올랐고, PING은 아직 가격과 출시 시기를 발표하지 않았습니다. 우리도 가격이나 출시 시기는 적지 않았습니다. 발표되면 이 글을 업데이트하겠습니다.</div>" + \
"<h2>5. 시니어 골퍼를 위한 선택 가이드</h2>" + \
TN(["이런 분이라면", "추천", "이유"], [
 ["드라이버가 자꾸 휘고, 티샷만 일정하면 된다", "Callaway Quantum Mini, TaylorMade R7 Quad(13.5°)", "티샷 거리·정확도 상위권"],
 ["티샷과 페어웨이 둘 다 쓰고 싶다", "Titleist GTS300, Cobra KING TEC", "티·잔디 성적 차이가 작거나 잔디에서 가장 정확"],
 ["3번 우드가 안 맞는다", "Tour Edge Exotics Mini", "가장 플레이하기 쉬운 3번 우드 대체 클럽(MyGolfSpy)"],
 ["잔디 위에서 공이 잘 안 뜬다", "미니 대신 5·7번 우드", "미니는 잔디에서 발사각이 낮음"],
 ["예산이 중요하다", "Tour Edge Exotics Mini, R7 Quad 할인가", "확인한 가격 기준 비교 모델 중 가장 낮음"]]) + \
B.check([
 "<b>로프트는 넉넉하게:</b> TaylorMade 피터는 주로 티샷용이면 11.5°, 땅에서도 쳐야 하면 13.5°를 권했습니다. 헤드스피드가 느린 시니어라면 높은 로프트부터 시타해 보세요.",
 "<b>샤프트 길이와 무게:</b> GOLF.com의 Jake Morrow는 미니를 5번 우드 정도 길이로 짧게 만들어 쓴다고 합니다. 기본 길이(43.25~44인치)가 길게 느껴지면 피팅에서 조정하세요.",
 "<b>MyGolfSpy 테스터는 90mph 이상:</b> 테스트 결과는 비교적 빠른 스윙 기준입니다. 느린 스윙에서는 순위가 달라질 수 있으니 시타가 중요합니다.",
 "<b>내 드라이버부터 점검:</b> 드라이버 계산기에 거리와 미스 방향을 넣으면 로프트·샤프트 추천이 나옵니다. 드라이버만 바꿔도 해결되는 경우가 있습니다. 가벼운 드라이버가 궁금하면 <a href='/blog/lightweight-drivers'>경량 드라이버 6종 비교</a>도 보세요."]) + \
"<h3>이 글에서 다룬 모델 가격 보기</h3>" + B.picks([
 ("테스트 1위", "TaylorMade R7 Quad Mini Driver", "가장 멀리. 로프트 3가지."),
 ("양쪽 다", "Titleist GTS300 Mini Driver", "티·잔디 성능이 가장 일정."),
 ("티샷 전용", "Callaway Quantum Mini Driver", "340cc 큰 헤드, 티샷 상위권."),
 ("페어웨이도", "Cobra KING TEC Mini Driver", "관용성·잔디 정확도 1위.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 중고 미니 드라이버도 많이 나와 있으니 가격 비교를 권합니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("What it is:")+"a short, small driver (280–340cc, about 43–44 inches) that fills the gap between your driver and 3-wood.",
 b("Test results:")+"MyGolfSpy's 2026 winner is the TaylorMade R7 Quad, then the Titleist GTS300 and Callaway Quantum Mini. The Cobra KING TEC was the most accurate off the turf.",
 b("For seniors:")+"a mini isn't longer than your driver; it's for more consistent tee shots. If you'll hit it off the ground often, pick 13°+ loft or consider a 5- or 7-wood instead."]) + \
"<p>Mini drivers are one of the fastest-growing categories in golf right now. Most recently PING joined in, putting a 13° <b>G450 MiniMax</b> on the USGA conforming list alongside its new G450 drivers. MyGolfSpy noted that PING was the last major brand without a retail mini driver. That means TaylorMade, Titleist, Callaway, Cobra, Tour Edge, PXG and now PING all have one.</p>" + \
"<p>But is a mini driver a good idea for a senior golfer? It's worth a look if your driver keeps curving offline, or if your driver and 3-wood go about the same distance off the tee. Below we pull together MyGolfSpy's 2026 mini driver test (six models) and its tee-vs-fairway data, plus reviews from GOLF.com, National Club Golfer (NCG) and GolfWRX, to show <b>who a mini suits and who it doesn't</b>, with pros, cons and US prices we checked ourselves.</p>" + \
"<h2>1. What makes a mini driver different</h2>" + \
"<p>A standard driver usually has a 460cc head and a shaft of 45 inches or more. The minis in this guide have <b>280–340cc</b> heads and stock lengths of <b>43.25–44 inches</b> (per each maker's page). The smaller head and shorter shaft make the club easier to control, but you give up some of a driver's forgiveness and top-end distance.</p>" + \
"<p>MyGolfSpy's look back at a year of testing sums it up. Mini drivers <b>did not beat full-size drivers for distance</b>. Their value was in <b>launch control and repeatability</b> for golfers who struggle with standard driver length, and on many tee shots reliability mattered more than speed.</p>" + \
B.check([
 "<b>Your driver and 3-wood go about the same distance off the tee?</b> TaylorMade fitter Eero says that's exactly the player a mini helps (a manufacturer article, so a brand view).",
 "<b>Driver length makes you inconsistent?</b> That's where MyGolfSpy found the mini's real value.",
 "<b>Be careful about dropping the driver:</b> GOLF.com's Jake Morrow advises against replacing your driver with a mini."]) + \
"<h2>2. Off the tee vs off the turf (MyGolfSpy data)</h2>" + \
"<p>The first decision is whether you'll <b>mostly tee it up or also hit it off the fairway</b>. MyGolfSpy hit all six 2026 models both ways and compared the averages.</p>" + \
TN(["Six-model average", "Off the turf", "Off a tee"], [
 ["Club speed", "100.8 mph", "102.3 mph"],
 ["Ball speed", "143.5 mph", "146.1 mph"],
 ["Launch angle", "10.7°", "13.3°"],
 ["Spin", "3,345 rpm", "3,167 rpm"],
 ["Peak height", "26.9 yd", "34.1 yd"],
 ["Carry", "226.2 yd", "237.4 yd"],
 ["Straight %", "55.8%", "51.8%"]]) + \
SM.format("Source: MyGolfSpy, \"Mini Driver Off the Tee vs. Off the Fairway: What The Data Shows.\"") + \
"<p>Teeing it up added about 11 yards of carry, and MyGolfSpy says almost all of that came from <b>launch conditions</b>, not the 2.6 mph of extra ball speed. On the other hand, every one of the six clubs dispersed more from the tee. Off the turf, the two highest-spinning clubs were the two best overall; off a tee, the lowest-spinning club came out on top. MyGolfSpy's advice: <b>if it's mostly a tee club, lean toward the distance numbers; if you'll hit it off the deck, focus on accuracy and don't fear a little spin.</b></p>" + \
"<p>Seniors should keep one more thing in mind. Even with average club speed around 100 mph in this test, launch off the turf was only 10.7°. If your speed is lower, getting a mini airborne from the fairway may be harder still. For shots off the ground, a <a href='/blog/senior-fairway-woods-2026'>5- or 7-wood</a> may be the more realistic choice.</p>" + \
"<h2>3. 2026 mini drivers compared</h2>" + \
"<p>MyGolfSpy weighted its scores 40% distance, 35% accuracy and 25% forgiveness, with tee shots counting 80% and fairway shots 20%. Each price below was checked on the maker's or retailer's page, with the source and date beside it.</p>" + \
spec_table(False) + \
"<p>For a second opinion: in GolfWRX's 2026 Members' Choice poll, the TaylorMade R7 Quad led with 29%, ahead of the Callaway Quantum (25%) and Titleist GTS300 (23%). NCG (June 2026) named the R7 Quad its Top Pick, the Cobra KING TEC the most forgiving and the Quantum Mini the best off the tee.</p>" + \
"<h2>4. Pros and cons by model</h2>" + \
card("TaylorMade", "R7 Quad Mini Driver", P("tm", False), "MyGolfSpy's 2026 winner (8.9). Longest in both conditions, off the tee and off the turf.",
     ["9.2 distance score and the longest tee carry", "Three lofts (11.5°, 13.5°, 15.5°) and four weight ports", "NCG Top Pick and #1 in the GolfWRX members' poll"],
     ["MyGolfSpy: forgiveness is its weakness (8.2); dispersion isn't the tightest", "GOLF.com: it may go too far for many golfers and overlap a 3-wood"],
     "Golfers who want a distance-first mini mainly as a tee club; choose 13.5°+ to use it off the turf", ko=False) + \
card("Titleist", "GTS300 Mini Driver", P("ti", False), "MyGolfSpy's runner-up (8.8). The most consistent between tee and turf: a true dual-purpose mini.",
     ["Balanced 8.8 accuracy and 8.5 forgiveness", "MyGolfSpy: smallest gap between tee and turf results", "Titleist: 305cc head is bigger and more stable than the GT280"],
     ["MyGolfSpy: two others are better as a pure driver replacement", "One 13° loft, and on the pricier side"],
     "Golfers who'll split time between the tee and the fairway", ko=False) + \
card("Callaway", "Quantum Mini Driver", P("cw", False), "Third in MyGolfSpy's test (8.7). Nearly the longest off the tee, with a tighter miss than the R7.",
     ["9.2 distance and 8.8 accuracy; NCG's best off the tee", "MyGolfSpy: one of two minis that can directly replace a driver", "340cc head, the largest here, looks comfortable at address"],
     ["MyGolfSpy: drops to the lower half of the field off the turf", "NCG: hard to hit off the ground"],
     "Golfers who'll use it almost only off the tee, or like a bigger head", ko=False) + \
card("Cobra", "KING TEC Mini (TEC-MD)", P("co", False), "MyGolfSpy's best for forgiveness and best off the fairway: the most accurate mini off the turf.",
     ["9.1 forgiveness (best in test); about half a yard offline from the turf", "FutureFit33 hosel adjusts loft and lie ±2°", "GOLF.com: the mini that fits the most golfers"],
     ["MyGolfSpy: shorter than the competition (8.0 distance)", "One stock loft, 13.5°"],
     "Golfers who'll hit it off the fairway often, or value accuracy over distance", ko=False) + \
card("Tour Edge", "Exotics Mini Driver", P("te", False), "Shortest in MyGolfSpy's test, but the most playable with the tightest dispersion.",
     ["MyGolfSpy: \"a 3-wood replacement you can put in play\"", "Lightweight 40-gram Ventus shaft option", "Among the lowest prices in this group"],
     ["Shortest in the test", "Smallest head (280cc); right-handed only"],
     "Golfers who struggle with a 3-wood, need a light shaft, or want to save money", ko=False) + \
card("PXG", "Secret Weapon Mini Driver", P("px", False), "NCG called it the most versatile, but in MyGolfSpy's data it had the widest dispersion off the turf.",
     ["Four weights (2 x 7.5g, 2 x 2.5g) and an adjustable hosel", "NCG: a balance of forgiveness, control and distance"],
     ["MyGolfSpy: last in Strokes Gained in both conditions; \"worth a fitting rather than a blind buy\"", "The current model is the 2027 version, which may differ from the one tested"],
     "Golfers who'll get fitted before buying", ko=False) + \
"<div class='note'><b>What about the PING G450 MiniMax?</b> According to MyGolfSpy it reached the USGA conforming list in a single 13° loft, and PING hasn't announced pricing or availability. We haven't listed a price or date for it, and we'll update this guide when PING does.</div>" + \
"<h2>5. A buying guide for senior golfers</h2>" + \
TN(["If you...", "Try", "Why"], [
 ["curve the driver and just want steadier tee shots", "Callaway Quantum Mini, TaylorMade R7 Quad (13.5°)", "Top tee-shot distance and accuracy"],
 ["want to use it from the tee and the fairway", "Titleist GTS300, Cobra KING TEC", "Most consistent across both, or most accurate off the turf"],
 ["can't hit your 3-wood", "Tour Edge Exotics Mini", "The most playable 3-wood replacement (MyGolfSpy)"],
 ["struggle to launch shots off the grass", "A 5- or 7-wood instead", "Minis launch low off the turf"],
 ["are on a budget", "Tour Edge Exotics Mini, R7 Quad on sale", "Lowest checked prices in this group"]]) + \
B.check([
 "<b>Err on the side of loft:</b> a TaylorMade fitter suggests 11.5° for a mostly-tee club and 13.5° if you need to hit it off the ground. Slower-swinging seniors should test the higher loft first.",
 "<b>Length and weight:</b> GOLF.com's Jake Morrow builds his minis at about 5-wood length. If the stock 43.25–44 inches feels long, adjust it in a fitting.",
 "<b>MyGolfSpy testers swing 90+ mph:</b> the rankings reflect faster swings. With a slower swing the order may change, so hit them before you buy.",
 "<b>Check your driver first:</b> enter your distance and usual miss in our driver calculator for loft and shaft picks; sometimes the right driver solves it. Curious about lighter drivers? See our <a href='/blog/lightweight-drivers'>six lightweight drivers compared</a>."]) + \
"<h3>Check prices on models in this guide</h3>" + B.picks([
 ("Test winner", "TaylorMade R7 Quad Mini Driver", "Longest; three lofts."),
 ("Both ways", "Titleist GTS300 Mini Driver", "Most consistent tee to turf."),
 ("Tee only", "Callaway Quantum Mini Driver", "Big 340cc head, top tee results."),
 ("Off the deck", "Cobra KING TEC Mini Driver", "Best forgiveness and turf accuracy.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price. Plenty of used minis are available too, so compare before you buy.</p>"

P_ = dict(file="blog-mini-drivers-seniors-2026.html", bg="mini", calc="driver", en_first=True,
 cat_ko="시니어 · 드라이버", cat_en="Seniors & drivers",
 title_ko="미니 드라이버, 시니어에게 맞을까? 2026 테스트 6종 비교와 고르는 법",
 title_en="Mini drivers for seniors: 2026 test results, prices and who should buy one",
 desc_ko="MyGolfSpy 2026 미니 드라이버 테스트 6종(R7 Quad, GTS300, Quantum Mini, KING TEC, Exotics Mini, Secret Weapon)과 티·페어웨이 데이터, 출처를 단 미국 가격, 시니어 선택법.",
 desc_en="MyGolfSpy's 2026 mini driver test (R7 Quad, GTS300, Quantum Mini, KING TEC, Exotics Mini, Secret Weapon), tee vs turf data, sourced US prices and how seniors should choose.",
 sub_ko="드라이버가 자꾸 휘거나 3번 우드와 거리가 비슷하다면 미니 드라이버를 고민해 볼 때입니다. 6개 모델 테스트와 티·페어웨이 데이터를 정리했습니다.",
 sub_en="Driver keeps curving, or goes no farther than your 3-wood? Six minis tested, tee vs turf data, and when a mini makes sense.",
 cta_ko=("미니보다 드라이버 세팅이 먼저일 수도","거리와 미스 방향만 넣으면 로프트·샤프트를 추천합니다.","드라이버 계산기 열기"),
 cta_en=("Your driver setup may be the real fix","Enter your distance and usual miss for loft and shaft picks.","Open the driver calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("MyGolfSpy — Best Mini Drivers of 2026","https://mygolfspy.com/buyers-guides/mini-drivers/best-mini-drivers-of-2026/"),
  ("MyGolfSpy — Mini Driver Off the Tee vs. Off the Fairway: What The Data Shows","https://mygolfspy.com/buyers-guide/mini-driver-off-the-tee-vs-off-the-fairway-what-the-data-shows/"),
  ("MyGolfSpy — We Tested A Year's Worth Of Gear. Here's What Mattered Most","https://mygolfspy.com/news-opinion/we-tested-a-years-worth-of-gear-heres-what-mattered-most/"),
  ("MyGolfSpy — TaylorMade R7 Quad review","https://mygolfspy.com/reviews/mini-drivers/taylormade-r7-quad-26/"),
  ("MyGolfSpy — Titleist GTS300 review","https://mygolfspy.com/reviews/mini-drivers/titleist-gts300/"),
  ("MyGolfSpy — Callaway Quantum Mini review","https://mygolfspy.com/reviews/mini-drivers/callaway-quantum-mini/"),
  ("MyGolfSpy — COBRA KING TEC-MD review","https://mygolfspy.com/reviews/mini-drivers/cobra-king-tec-md/"),
  ("MyGolfSpy — PING G450 Drivers Hit The USGA List And One Is A Mini","https://mygolfspy.com/news-opinion/ping-g450-drivers-hit-the-usga-list-and-one-of-them-is-a-mini/"),
  ("GOLF.com — How to buy a mini driver (Jake Morrow)","https://golf.com/gear/club-fitting/how-to-buy-mini-driver"),
  ("National Club Golfer — Best Mini Golf Drivers 2026","https://www.nationalclubgolfer.com/us/best-golf-deals/best-mini-golf-drivers"),
  ("GolfWRX — Members' Choice: Best mini driver of 2026","https://www.golfwrx.com/787680/golfwrx-members-choice-best-mini-driver-of-2026/"),
  ("TaylorMade — Should You Play Mini Driver or Three Wood? We Asked the Experts","https://www.taylormadegolf.com/clubhouse/1064903-should-you-play-mini-driver-or-three-wood.html?lang=en_US"),
  ("TaylorMade — R7 Quad Mini Driver (price and specs checked 2026-11-26)",U["tm"]),
  ("GlobalGolf — Titleist GTS300 Mini Driver (price checked 2026-11-26)",U["ti"]),
  ("Titleist — GTS300 Mini Driver press release (specs)",U["tipr"]),
  ("Callaway — Quantum Mini Driver (price and specs checked 2026-11-26)",U["cw"]),
  ("PGA TOUR Superstore — Cobra KING TEC Mini Driver (price and specs checked 2026-11-26)",U["co"]),
  ("Tour Edge — Exotics Mini Driver (price and specs checked 2026-11-26)",U["te"]),
  ("PXG — Secret Weapon Mini Driver (price and specs checked 2026-11-26)",U["px"])])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
