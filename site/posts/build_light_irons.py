import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["lirn"] = "radial-gradient(120% 120% at 80% 0%,#4a4f7a 0%,#23264a 55%,#101226 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-21"

# ---- pages opened on 2026-12-21 (owner rule 2026-11-24: every price / release date has its own source + check date)
U = dict(
 te="https://www.touredge.com/collections/irons-1",
 tp="https://www.touredge.com/products/exotics-lite-irons",
 tw="https://www.golfdiscount.com/products/tour-edge-womens-exotics-lite-irons-2027",
 xx="https://www.2ndswing.com/golf-clubs/iron-sets/xxio-14-iron-set",
 xw="https://www.2ndswing.com/golf-clubs/iron-sets/xxio-14-ladies-iron-set/xxio-14-w-sts",
 pg="https://www.golfdiscount.com/products/ping-g440-hl-irons",
 qh="https://www.2ndswing.com/golf-clubs/iron-sets/taylormade-qi-max-hl-iron-set/qi-max-hl-sts",
 cf="https://odyssey.callawaygolf.com/product/irons-2026-quantum-max-fast",
 cw="https://www.callawaygolf.com/golf-clubs/irons/irons-2026-quantum-max-fast-womens.html",
)
LAB = dict(te="Tour Edge", tp="Tour Edge", tw="Golf Discount", xx="2nd Swing", xw="2nd Swing", pg="Golf Discount", qh="2nd Swing", cf="Callaway", cw="Callaway")
OFF = {"te", "tp", "cf", "cw"}
def S(k, ko): return B.src(LAB[k] + (" 공식" if ko and k in OFF else ""), U[k], ko, D)
R = dict(
 gm=("Golf Monthly", "https://www.golfmonthly.com/reviews/irons/tour-edge-exotics-lite-iron-review"),
 fc=("First Call Golf", "https://www.firstcallgolf.com/industry-news/release/2026-12-15/tour-edge-introduces-three-new-performance-irons-to-the-exotics-series"),
 ms=("MyGolfSpy", "https://mygolfspy.com/news-opinion/tour-edge-exotics-2027-one-iron-family-three-very-different-jobs/"),
 nc=("National Club Golfer", "https://www.nationalclubgolfer.com/us/reviews/irons/xxio-14-irons-review/"),
 pi=("Plugged In Golf", "https://pluggedingolf.com/xxio-14-irons-review/"),
 gd=("Golf Digest", "https://www.golfdigest.com/hot-list/irons/taylormade-qi-max-hl"),
 tm=("TaylorMade", "https://www.taylormadegolf.com/clubhouse/1234957-qi-max-iron-press-release.html?lang=en_US"),
 wx=("GolfWRX", "https://golfwrx.com/771828/callaway-launches-new-quantum-irons/"),
 tg=("Today's Golfer", "https://www.todays-golfer.com/equipment/best/iron-shafts-us"),
 am=("MyGolfSpy", "https://mygolfspy.com/askmygolfspy-graphite-vs-steel-shafts/"),
)
def C(k, ko): return B.src(R[k][0], R[k][1], ko, D)
PRICE = {
 "te": ("7개 세트 $799.99부터 · 낱개 $114.99", "from $799.99 for 7 clubs; $114.99 each"),
 "xx": ("$1,680.00부터 (기본 구성 5~PW·AW)", "from $1,680.00 (stock set 5-PW, AW)"),
 "pg": ("$942.00 (6~PW·UW, 그래파이트)", "$942.00 (6-PW, UW; graphite)"),
 "qh": ("개당 $157.15부터 (기본 구성 5~PW)", "from $157.15 per club (stock set 5-PW)"),
 "cf": ("할인가 $1,149.98 (정가 $1,249.99, 그래파이트)", "$1,149.98 sale (reg. $1,249.99; graphite)"),
}
def P(k, ko=True): return PRICE[k][0 if ko else 1] + S(k, ko)
def SHIP(ko): return ("예약 주문 중, 1월 15일 발송 예정" if ko else "pre-order now, ships January 15") + S("tp", ko)

MODELS = [  # name, spec-page key, price key, 7i loft, 7i length, lightest stock shaft (ko/en), swing weight
 ("Tour Edge Exotics Lite", "tp", "te", "29°", '37.25"', ("Ventus White 5A 44.5g", "Ventus White 5A, 44.5 g"), "D0"),
 ("XXIO 14", "xx", "xx", "28°", '37.5"', ("MP1400 약 48g", "MP1400, about 48 g"), "C9"),
 ("PING G440 HL", "pg", "pg", "29°", '37"', ("ALTA Quick 45 41g", "ALTA Quick 45, 41 g"), "C8"),
 ("TaylorMade Qi Max HL", "qh", "qh", "<b>31°</b>", '37.25"', ("KBS REAX HL 50 (A·R·S)", "KBS REAX HL 50 (A, R, S)"), "C7"),
 ("Callaway Quantum Max Fast", "cf", "cf", "28°", '37.5"', ("Vanquish 40 (Light)", "Vanquish 40 (Light flex)"), "—"),
]

def tables(ko):
    H = ["아이언", "7번 로프트", "가장 가벼운 기본 샤프트", "스윙 웨이트"] if ko else ["Iron", "7-iron loft", "Lightest stock shaft", "Swing weight"]
    rows = [[f"<b>{n}</b>", lo, sh[0 if ko else 1], sw] for n, sk, pk, lo, le, sh, sw in MODELS]
    note = ("※ 제원 출처는 아래에 모델별로 적었습니다. Exotics Lite 스윙웨이트는 제조사 보도자료(First Call Golf), XXIO 샤프트 무게는 National Club Golfer 리뷰 기준입니다. "
            "Qi Max HL의 50, Quantum Max Fast의 40은 샤프트 이름에 붙은 숫자이고, 정확한 무게(g)는 확인하지 못했습니다. "
            "G440 HL의 C8은 2nd Swing과 Golf USA에 적힌 HL 구성 값입니다(Golf Discount 표에는 D0). '—'는 확인한 페이지에 값이 없다는 뜻입니다.") if ko else \
           ("Spec sources are listed by model below. The Exotics Lite swing weight comes from the maker's release (First Call Golf) and the XXIO shaft weight from National Club Golfer's review. "
            "The 50 in the Qi Max HL shaft and the 40 in the Quantum Max Fast shaft are model names; we couldn't confirm the exact gram weights. "
            "The G440 HL's C8 is the HL-build figure listed by 2nd Swing and Golf USA (Golf Discount's table shows D0). '—' means the page we read doesn't list it.")
    PH = ["아이언", "미국 가격 (출처·확인일)"] if ko else ["Iron", "US price (source, check date)"]
    pr = [[f"<b>{n}</b>", P(pk, ko)] for n, sk, pk, *_ in MODELS]
    pn = ("※ 세트 구성이 다릅니다. G440 HL은 6개, Exotics Lite와 XXIO 14는 7개 기준이고, Callaway 페이지에서는 가격에 해당하는 개수를 확인하지 못했습니다. 총액만 보지 말고 개수를 함께 비교하세요.") if ko else \
         ("Set sizes differ: the G440 HL price is for six clubs, the Exotics Lite and XXIO 14 prices are for seven, and Callaway's page didn't make its club count clear. Compare the number of clubs, not just the total.")
    SRC = "".join(f"<br>{n}" + S(sk, ko) for n, sk, *_ in MODELS)
    return TN(H, rows) + SM.format(note + SRC) + TN(PH, pr) + SM.format(pn)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("새로 나온 경량 아이언:") + "Tour Edge Exotics Lite가 새로 공개됐습니다. 같은 시리즈 Max 2.0보다 클럽 한 자루가 28g 가볍습니다.",
 b("샤프트가 가장 가벼운 쪽:") + "그램이 확인된 모델 중에서는 PING G440 HL의 41g이 가장 가볍습니다.",
 b("공이 안 뜨는 분:") + "7번 로프트가 31°로 가장 큰 TaylorMade Qi Max HL부터 보세요."]) + \
"<p>후반 홀로 갈수록 아이언이 무겁게 느껴지고, 7번 아이언이 예전만큼 뜨지 않는다면 <b>클럽 무게</b>를 점검할 때입니다. 마침 12월 15일 Tour Edge가 2027년형 Exotics 아이언 3종을 공개하면서, 그중 하나를 느리거나 중간 정도인 스윙용 경량 모델 <b>Exotics Lite</b>로 내놓았습니다." + C("fc", True) + "</p>" + \
"<p>이 글에서는 Exotics Lite를 이미 팔리고 있는 경량 아이언 4종(XXIO 14, PING G440 HL, TaylorMade Qi Max HL, Callaway Quantum Max Fast)과 비교합니다. 가격과 발송 일정은 2026-12-21에 연 페이지 기준이며, 옆에 출처와 확인일을 달았습니다. EasySwingPick이 직접 쳐 본 시험 결과가 아니라, 공개된 제원과 리뷰를 정리한 글입니다.</p>" + \
"<h2>1. 가벼운 아이언, 정말 도움이 될까?</h2>" + \
"<p>제조사는 대부분 \"가벼우면 헤드스피드가 빨라진다\"고 말합니다. 하지만 이번에 읽은 자료 중 <b>시니어만 모아 무게별로 비교한 시험은 없었습니다</b>. 그래서 확인된 내용만 적습니다.</p>" + \
B.check([
 "<b>너무 무거우면 몸이 압니다.</b> Today's Golfer에 나온 피터 Jason MacNiven은 샤프트가 너무 무거우면 클럽을 움직이는 것부터 힘들게 느껴진다고 설명하고, 가벼운 것·중간·무거운 것을 모두 쳐 보라고 권합니다." + C("tg", True),
 "<b>손목·팔꿈치가 불편하다면 그래파이트.</b> 같은 기사는 그래파이트가 스틸보다 진동을 잘 줄여 부상이나 관절 통증이 있는 골퍼에게 맞을 수 있다고 합니다. 통증이 계속되면 장비보다 진료가 먼저입니다." + C("tg", True),
 "<b>60g 미만도 특별한 선택이 아닙니다.</b> MyGolfSpy는 60g보다 가벼운 아이언 샤프트로 도움을 받을 골퍼가 많다고 답했습니다." + C("am", True),
 "<b>모두에게 맞지는 않습니다.</b> 지금 무게에서 타이밍이 좋다면 바꿀 이유가 없습니다. 가벼운 채가 손에 느껴지지 않아 스윙이 급해지는지 시타로 확인하세요."]) + \
"<h2>2. 경량 아이언 5종 비교표</h2>" + tables(True) + \
"<p><b>표에서 볼 것은 두 가지입니다.</b> 첫째, 샤프트 무게입니다. Exotics Lite의 기본 스틸 샤프트는 85g이라, 가볍게 쓰려면 44.5g 그래파이트(A 강도)를 골라야 합니다." + S("tp", True) + " 둘째, 로프트입니다. 7번이 28°인 모델은 거리에 유리하지만, 스윙이 느리면 공이 충분히 뜨지 않을 수 있습니다.</p>" + \
"<h2>3. 모델별 장단점</h2>" + \
card("Tour Edge", "Exotics Lite", P("te", True), "헤드·샤프트·그립을 모두 줄여 Max 2.0보다 약 7%(28g) 가볍습니다. 속이 빈 헤드에 솔이 넓습니다." + C("fc", True) + C("gm", True),
     ["Golf Monthly: 가벼워서 휘두르기 쉽고 탄도가 매우 높음", "토·힐에 맞아도 헤드가 잘 비틀리지 않는다는 평가", "그래파이트에 시니어(A) 강도 선택 가능"],
     ["아직 매장에 없음: " + SHIP(True), "하이브리드 같은 두툼한 모양은 취향을 탐", "남성용은 오른손 전용", "기본 스틸(85g)로 사면 경량의 장점이 줄어듦"],
     "잘 뜨고 쉬운 아이언을 원하고, 발송까지 기다릴 수 있는 분") + \
card("XXIO", "XXIO 14", P("xx", True), "느린 스윙 전용으로 유명한 일본 브랜드. 2nd Swing 제원표 기준 7번 아이언 전체 무게가 368g입니다." + S("xx", True),
     ["National Club Golfer: 매우 가볍고 볼스피드가 좋음 (5점 만점에 4.5)", "같은 리뷰어의 스틸 아이언보다 캐리 약 6~8야드 증가", "클럽 전체 무게가 공개돼 지금 쓰는 채와 비교하기 쉬움"],
     ["이 글에서 가장 비쌈", "Plugged In Golf의 시니어 리뷰어: 타감은 훌륭하지만 성능만 보면 웃돈 값은 '아마 아니다'", "같은 리뷰에서 탄도·스핀이 다소 낮아 런이 많았음"],
     "가벼움과 부드러운 타감에 투자할 수 있는 분") + \
card("PING", "G440 HL", P("pg", True), "일반 G440에 경량 샤프트와 그립을 끼운 하이론치(HL) 구성입니다. 샤프트 41g, 그립 40g입니다." + S("pg", True),
     ["무게가 확인된 샤프트 중 가장 가벼움", "2nd Swing 제원상 왼손용도 있음", "검증된 G440 헤드를 그대로 사용"],
     ["표시 가격은 6개 구성 (5번 아이언 없음)", "판매처마다 샤프트 강도 표기가 '시니어'와 '소프트 레귤러'로 달라 확인 필요"],
     "PING을 믿고 쓰는 분, 왼손 골퍼, 5번 아이언 대신 하이브리드를 쓰는 분") + \
card("TaylorMade", "Qi Max HL", P("qh", True), "Qi Max보다 로프트를 3° 눕히고 헤드·샤프트·그립을 가볍게 한 모델입니다." + C("tm", True),
     ["Golf Digest 2026 Hot List 골드", "7번 31°로 이 표에서 로프트가 가장 큼", "그래파이트 강도 L·A·R·S, 왼손용도 있음"],
     ["Golf Digest 테스터: 탄도는 매우 높지만 거리는 평균 수준", "예상보다 무겁게 느꼈다는 테스터도 있음", "빗맞으면 거리 차이가 난다는 의견"],
     "거리보다 높은 탄도와 그린에 세우는 것이 중요한 분") + \
card("Callaway", "Quantum Max Fast", P("cf", True), "Quantum 아이언 중 가볍고 띄우기 쉽게 만든 버전입니다." + C("wx", True),
     ["공식몰에서 할인 표시 중", "로프트를 30°로 눕힌 HL 커스텀 옵션", "여성용 모델이 따로 있음"],
     ["기본 7번이 28°로 강한 로프트", "공식 페이지는 오른손용으로 표시", "읽은 자료에 독립적인 시험 결과가 없음"],
     "Callaway를 좋아하고, 가벼운 그래파이트를 할인가에 원하는 분") + \
"<h2>4. 이런 분께 이 모델</h2>" + \
TN(["고민", "먼저 볼 모델", "이유"], [
 ["공이 낮게 깔린다", "Qi Max HL", "7번 로프트 31°"],
 ["아이언이 무겁다", "G440 HL · XXIO 14", "41g 샤프트 · 7번 전체 368g"],
 ["뒤땅·빗맞음이 많다", "Exotics Lite", "넓은 솔, 비틀림이 적은 헤드"],
 ["타감이 중요하다", "XXIO 14", "리뷰에서 타감 호평"],
 ["왼손잡이", "G440 HL · Qi Max HL", "왼손 모델 확인됨"]]) + \
"<h3>여성·부모님용으로 찾는다면</h3>" + \
B.check([
 "<b>XXIO 14 여성용:</b> 개당 $240.00부터" + S("xw", True) + ". 7번 전체 무게가 327g으로 남성용보다 41g 가볍습니다.",
 "<b>Exotics Lite 여성용:</b> 5~PW·AW 7개 $899.99" + S("tw", True) + ". 예약 주문 상품입니다.",
 "<b>Callaway Quantum Max Fast 여성용:</b> 할인가 $1,149.98(정가 $1,249.99)" + S("cw", True) + ". 여성(L) 강도 그래파이트가 기본입니다."]) + \
"<h2>5. 사기 전 체크리스트</h2>" + \
B.check([
 "<b>지금 쓰는 7번을 저울에 올려 보세요.</b> 주방 저울이면 됩니다. 현재 무게를 알아야 얼마나 가벼워지는지 판단할 수 있습니다.",
 "<b>전체 무게로 비교하세요.</b> 샤프트만 가볍고 그립이나 헤드가 무거우면 차이가 작습니다. 판매처에 '7번 아이언 완성품 무게'를 물어보세요.",
 "<b>로프트 때문에 생기는 간격을 확인하세요.</b> 새 세트의 PW가 42~44°라면 지금 쓰는 웨지와 간격이 벌어질 수 있습니다.",
 "<b>5번 아이언은 꼭 필요하지 않습니다.</b> 6번부터 사고 긴 쪽은 <a href='/blog/senior-hybrids-2026'>시니어 하이브리드</a>로 채우는 방법도 있습니다.",
 "<b>무게보다 빗맞은 샷이 문제라면</b> <a href='/blog/forgiving-irons-seniors-2026'>관용성 아이언 가이드</a>를 먼저 보세요. 드라이버까지 가볍게 바꾸려면 <a href='/blog/lightweight-drivers'>경량 드라이버 비교</a>가 있습니다."]) + \
"<p><b>기다릴까, 지금 살까?</b> Exotics Lite가 마음에 들면 매장 시타가 가능해진 뒤 결정해도 늦지 않습니다. 올겨울에 바로 바꾸고 싶다면 이미 판매 중인 나머지 4종 가운데서 고르고, 가능하면 시타부터 해 보세요.</p>" + \
"<h3>이 글에서 다룬 아이언 가격 보기</h3>" + B.picks([
 ("가장 높은 로프트", "TaylorMade Qi Max HL Irons", "7번 31°, 높은 탄도."),
 ("가장 가벼운 샤프트", "PING G440 HL Irons", "41g 샤프트, 왼손용 있음."),
 ("프리미엄 경량", "XXIO 14 Irons", "7번 전체 무게 368g."),
 ("할인 중 경량", "Callaway Quantum Max Fast Irons", "Vanquish 40 그래파이트 기본.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 리뷰 수치는 해당 리뷰어의 결과이며 내 스윙에서는 다를 수 있습니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("New lightweight option:") + "Tour Edge just unveiled the Exotics Lite. Each club is 28 g lighter than its sibling, the Max 2.0.",
 b("Lightest shaft:") + "among the models with confirmed gram weights, the PING G440 HL at 41 g.",
 b("Can't get the ball up?") + "Start with the TaylorMade Qi Max HL, which has the most loft here (31° 7-iron)."]) + \
"<p>If your irons feel heavy by the back nine and your 7-iron doesn't climb the way it used to, <b>club weight</b> is worth checking. On December 15, Tour Edge announced three 2027 Exotics irons, and one of them, the <b>Exotics Lite</b>, is a lightweight model built for slower to moderate swing speeds." + C("fc", False) + "</p>" + \
"<p>This guide compares it with four lightweight irons you can already buy: the XXIO 14, PING G440 HL, TaylorMade Qi Max HL and Callaway Quantum Max Fast. Prices and shipping dates come from pages we opened on 2026-12-21, each with its source beside it. We haven't hit these clubs ourselves. This is a summary of published specs and reviews.</p>" + \
"<h2>1. Do lighter irons really help?</h2>" + \
"<p>Most makers say a lighter club means more clubhead speed. In the sources we read, though, <b>we found no test comparing iron weights with a group of senior golfers</b>. Here is what they do support.</p>" + \
B.check([
 "<b>You can feel \"too heavy.\"</b> Fitter Jason MacNiven told Today's Golfer that with too heavy a shaft \"you're likely to feel it's hard work getting the club going.\" His advice is to hit a light, a mid and a heavy shaft and compare." + C("tg", False),
 "<b>Sore wrists or elbows? Look at graphite.</b> The same guide says graphite dampens vibration better than steel, so it may suit golfers with an injury or joint pain. If pain persists, see a doctor before you shop." + C("tg", False),
 "<b>Under 60 grams isn't extreme.</b> MyGolfSpy's experts wrote that \"plenty of golfers can benefit from iron shafts that weigh less than 60 grams.\"" + C("am", False),
 "<b>It isn't for everyone.</b> If your timing is good at your current weight, there's no need to change. When you demo a light iron, check that you can still feel the head and aren't rushing the swing."]) + \
"<h2>2. Five lightweight irons compared</h2>" + tables(False) + \
"<p><b>Two columns matter most.</b> The first is shaft weight. The Exotics Lite's stock steel shaft weighs 85 g, so to get the full benefit you'd choose the 44.5 g graphite in A flex." + S("tp", False) + " The second is loft. A 28° 7-iron helps distance, but at a slower speed the ball may not climb high enough to stop on the green.</p>" + \
"<h2>3. Pros and cons, model by model</h2>" + \
card("Tour Edge", "Exotics Lite", P("te", False), "A lighter head, shaft and grip make it about 7% (28 g) lighter than the Max 2.0. The head is hollow with a wide sole." + C("fc", False) + C("gm", False),
     ["Golf Monthly: easy to swing, with a \"towering peak height\"", "Its reviewer was impressed by how little the head twisted on toe and heel strikes", "Senior (A) flex offered in graphite"],
     ["Not in stores yet: " + SHIP(False), "The chunky, hybrid-like look won't suit everyone", "Men's version is right-handed only", "The 85 g stock steel shaft gives back some of the weight savings"],
     "golfers who want an easy, high launch and don't mind waiting for it to ship", ko=False) + \
card("XXIO", "XXIO 14", P("xx", False), "The Japanese brand known for slower swings. 2nd Swing lists the complete 7-iron at 368 g." + S("xx", False),
     ["National Club Golfer: extremely lightweight, strong ball speed (4.5 out of 5)", "That reviewer gained about 6–8 yards of carry over his own steel irons", "Full club weight is published, so you can compare it with yours"],
     ["The most expensive set here", "Plugged In Golf's senior reviewer loved the feel but said \"probably not\" on whether performance alone justifies the premium", "Same review: launch and spin a little low, with more roll"],
     "golfers happy to pay for light weight and soft feel", ko=False) + \
card("PING", "G440 HL", P("pg", False), "The regular G440 head in a high-launch (HL) build, with a 41 g shaft and a 40 g grip." + S("pg", False),
     ["Lightest shaft of the confirmed weights", "Left-handed version listed at 2nd Swing", "Same head as the standard G440"],
     ["The listed price is for six clubs, with no 5-iron", "Shaft flex is labeled both \"Senior\" and \"Soft Regular\" by the store, so ask before ordering"],
     "PING fans, left-handers, and anyone already using a hybrid instead of a 5-iron", ko=False) + \
card("TaylorMade", "Qi Max HL", P("qh", False), "Lofts are 3° weaker than the Qi Max, with a lighter head, shaft and grip." + C("tm", False),
     ["Gold on Golf Digest's 2026 Hot List", "31° 7-iron, the most loft in this table", "Graphite in L, A, R and S; left-handed version available"],
     ["Golf Digest testers: very high launch, but only average distance", "One tester found it heavier than expected", "Some noted distance loss on mishits"],
     "golfers who care more about height and stopping power than distance", ko=False) + \
card("Callaway", "Quantum Max Fast", P("cf", False), "The lightweight, easy-to-launch version of the Quantum irons." + C("wx", False),
     ["Marked down on Callaway's site", "Custom HL option with a 30° 7-iron", "Separate women's model"],
     ["Strong 28° stock 7-iron", "Listed as right-handed", "We found no independent test results in the sources we read"],
     "Callaway fans who want light graphite at a sale price", ko=False) + \
"<h2>4. Which one suits you?</h2>" + \
TN(["Your problem", "Look first at", "Why"], [
 ["Shots fly too low", "Qi Max HL", "31° 7-iron"],
 ["Irons feel heavy", "G440 HL, XXIO 14", "41 g shaft; 368 g complete 7-iron"],
 ["Fat shots and mishits", "Exotics Lite", "wide sole, stable head"],
 ["Feel matters most", "XXIO 14", "praised for feel in reviews"],
 ["Left-handed", "G440 HL, Qi Max HL", "left-handed versions confirmed"]]) + \
"<h3>Shopping for a woman or a parent?</h3>" + \
B.check([
 "<b>XXIO 14 Ladies:</b> from $240.00 per club" + S("xw", False) + ". The complete 7-iron is listed at 327 g, 41 g lighter than the men's.",
 "<b>Women's Exotics Lite:</b> $899.99 for seven clubs (5-PW, AW)" + S("tw", False) + ". This is a pre-order item.",
 "<b>Women's Quantum Max Fast:</b> $1,149.98 on sale (reg. $1,249.99)" + S("cw", False) + ". Ladies-flex graphite is standard."]) + \
"<h2>5. Before you buy</h2>" + \
B.check([
 "<b>Weigh your current 7-iron.</b> A kitchen scale works. You can't judge \"lighter\" until you know what you're swinging now.",
 "<b>Compare the whole club.</b> A light shaft with a heavy grip or head may not change much. Ask the store for the finished weight of the 7-iron.",
 "<b>Check your wedge gaps.</b> If the new set's pitching wedge is 42–44°, there may be a big gap to the wedges you already own.",
 "<b>You may not need a 5-iron.</b> Start the set at the 6-iron and fill the long end with a <a href='/blog/senior-hybrids-2026'>senior-friendly hybrid</a>.",
 "<b>If mishits are the real problem,</b> read our <a href='/blog/forgiving-irons-seniors-2026'>guide to forgiving irons</a> first. For the top of the bag, see <a href='/blog/lightweight-drivers'>lightweight drivers compared</a>."]) + \
"<p><b>Wait or buy now?</b> If the Exotics Lite appeals to you, there's no harm in waiting until you can hit one in a store. If you want new irons this winter, choose from the other four, which are already on sale, and hit them first if you can.</p>" + \
"<h3>See prices for the irons in this guide</h3>" + B.picks([
 ("Most loft", "TaylorMade Qi Max HL Irons", "31° 7-iron, very high launch."),
 ("Lightest shaft", "PING G440 HL Irons", "41 g shaft; left-handed available."),
 ("Premium lightweight", "XXIO 14 Irons", "368 g complete 7-iron."),
 ("Light and on sale", "Callaway Quantum Max Fast Irons", "Vanquish 40 graphite standard.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may change after the check date shown beside each one. Review numbers are that reviewer's results; yours will differ.</p>"

P_ = dict(file="blog-lightweight-irons-seniors.html", bg="lirn", calc="iron", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="시니어 · 아이언", cat_en="Seniors & irons",
 title_ko="아이언이 무겁게 느껴진다면: 시니어 경량 아이언 5종 비교 (신형 Exotics Lite 포함)",
 title_en="Lightweight irons for seniors: the new Exotics Lite vs XXIO 14, PING G440 HL and more",
 desc_ko="Tour Edge Exotics Lite, XXIO 14, PING G440 HL, TaylorMade Qi Max HL, Callaway Quantum Max Fast의 샤프트 무게·로프트·장단점과 출처를 단 미국 가격 비교.",
 desc_en="Tour Edge Exotics Lite, XXIO 14, PING G440 HL, TaylorMade Qi Max HL and Callaway Quantum Max Fast compared: shaft weights, lofts, pros and cons, and sourced US prices.",
 sub_ko="샤프트 무게와 7번 로프트를 나란히 놓고, 느린 스윙에 맞는 가벼운 아이언을 골랐습니다.",
 sub_en="Shaft weight and 7-iron loft side by side, to help slower swingers find an iron that's easier to lift.",
 cta_ko=("내 스윙에 맞는 아이언 찾기","7번 아이언 거리를 넣으면 헤드 종류, 스틸·그라파이트, 길이까지 추천합니다.","아이언 계산기 열기"),
 cta_en=("Find the irons that fit your swing","Enter your 7-iron distance for head type, steel or graphite, and length.","Open the iron calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("First Call Golf — Tour Edge introduces three new performance irons to the Exotics Series (maker's release, 2026-12-15)", R["fc"][1]),
  ("Golf Monthly — Tour Edge Exotics Lite Iron Review (2026-12-15)", R["gm"][1]),
  ("MyGolfSpy — Tour Edge Exotics 2027: One Iron Family, Three Very Different Jobs (2026-12-15)", R["ms"][1]),
  ("Tour Edge — Irons collection (price checked 2026-12-21)", U["te"]),
  ("Tour Edge — Exotics Lite Irons (specs and ship date checked 2026-12-21)", U["tp"]),
  ("Golf Discount — Women's Exotics Lite Irons (price checked 2026-12-21)", U["tw"]),
  ("2nd Swing — XXIO 14 Iron Set (price and specs checked 2026-12-21)", U["xx"]),
  ("2nd Swing — XXIO 14 Ladies Iron Set (price and specs checked 2026-12-21)", U["xw"]),
  ("National Club Golfer — XXIO 14 Irons Review", R["nc"][1]),
  ("Plugged In Golf — XXIO 14 Irons Review (2026-02-18)", R["pi"][1]),
  ("Golf Discount — PING G440 HL Irons (price and specs checked 2026-12-21)", U["pg"]),
  ("2nd Swing — PING G440 HL Iron Set (left-hand and swing weight)", "https://www.2ndswing.com/golf-clubs/iron-sets/ping-g440-hl-iron-set?new_used_filter=Used"),
  ("Golf USA — PING G440 HL Custom Fit Irons (HL-build swing weight)", "https://golfusa.com/product/ping-g440-hl-custom-fit-irons/"),
  ("2nd Swing — TaylorMade Qi Max HL Iron Set (price and specs checked 2026-12-21)", U["qh"]),
  ("Golf Digest — 2026 Hot List: TaylorMade Qi Max HL", R["gd"][1]),
  ("TaylorMade — Qi Max and Qi Max HL press release (2026-01-08)", R["tm"][1]),
  ("Callaway — Quantum Max Fast Irons (price and specs checked 2026-12-21)", U["cf"]),
  ("Callaway — Women's Quantum Max Fast Irons (price checked 2026-12-21)", U["cw"]),
  ("GolfWRX — Callaway launches new Quantum irons (2026-01-16)", R["wx"][1]),
  ("Today's Golfer — Best Iron Shaft 2026", R["tg"][1]),
  ("MyGolfSpy — #AskMyGolfSpy: Graphite vs. Steel Shafts", R["am"][1])])
if __name__ == "__main__":
    open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
    print("ok")
