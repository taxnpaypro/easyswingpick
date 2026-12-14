import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["exo2"] = "radial-gradient(120% 120% at 80% 0%,#2a4a6a 0%,#132a40 55%,#08151f 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-14"

# ---- price / release-timing pages actually opened on 2026-12-14 (owner rule 2026-11-24)
U = dict(
 m2d="https://www.pgatoursuperstore.com/2027-exotics-max-2.0-driver/2000000066677.html",
 m2f="https://www.pgatoursuperstore.com/2027-exotics-max-2.0-fairway/2000000066680.html",
 l2f="https://www.pgatoursuperstore.com/2027-exotics-ls-2.0-fairway/2000000066681.html",
 m2h="https://www.pgatoursuperstore.com/2027-exotics-max-2.0-hybrid/2000000066683.html",
 pr="https://thegolfwire.com/tour-edge-exotics-2-0-metalwoods/",
 old="https://www.carlsgolfland.com/tour-edge-exotics-max-driver",
 te="https://www.touredge.com/products/exotics-max-driver",
)
LAB = {"m2d": "PGA TOUR Superstore", "m2f": "PGA TOUR Superstore", "l2f": "PGA TOUR Superstore", "m2h": "PGA TOUR Superstore",
       "pr": "Tour Edge 보도자료", "old": "Carl's Golfland", "te": "Tour Edge 공식"}
LAB_EN = {"pr": "Tour Edge press release", "te": "Tour Edge official"}
def S(k, ko=True): return B.src(LAB[k] if ko else LAB_EN.get(k, LAB[k]), U[k], ko, D)
PRICE = {
 "m2d": ("$499.99 (예약 주문)", "$499.99 (pre-order)"),
 "l2d": ("$499.99", "$499.99"),
 "m2f": ("$249.99 (예약 주문)", "$249.99 (pre-order)"),
 "l2f": ("$399.99 (예약 주문)", "$399.99 (pre-order)"),
 "m2h": ("$229.99 (예약 주문)", "$229.99 (pre-order)"),
 "old": ("$399.99 (정가 $499.99에서 할인, 재고 있음 표시)", "$399.99 (down from $499.99, shown in stock)"),
 "te":  ("$399.99 (할인가, 확인 당시 품절·오른손 10.5° 12월 17일까지 백오더 표시)", "$399.99 sale price (sold out when checked; RH 10.5° backordered until December 17)"),
}
SRCK = {"l2d": "pr"}
def P(k, ko=True): return PRICE[k][0 if ko else 1] + S(SRCK.get(k, k), ko)
def WHEN(ko=True):  # release timing, always with its own sources
    return ("2027년 1월 15일 매장 판매 시작" + S("pr", True) + ", 판매점 표기 '01/14/2027 이후 발송'" + S("m2d", True)) if ko else \
           ("in stores from January 15, 2027" + S("pr", False) + "; the retailer listing says 'ships after 01/14/2027'" + S("m2d", False))

def spec_table(ko):
    H = ["항목", "Exotics Max (기존)", "Exotics Max 2.0 (신형)"] if ko else ["", "Exotics Max (current)", "Exotics Max 2.0 (new)"]
    rows = [
     ["헤드 크기" if ko else "Head size", "460cc", "460cc"],
     ["로프트" if ko else "Lofts", "9° · 10.5° · 12°", "9° · 10.5° · 12° (" + ("왼손은 10.5°만" if ko else "LH 10.5° only") + ")"],
     ["관성모멘트(MOI)" if ko else "MOI", "10K " + ("계열" if ko else "class"), ("10,000 g·cm² 이상 유지" if ko else "still above 10,000 g·cm²")],
     ["바닥(솔) 두께" if ko else "Sole thickness", "1.1mm", "0.65mm (SpeedFlex " + ("채널" if ko else "channel") + ")"],
     ["무게중심" if ko else "Center of gravity", "—", ("조금 더 높고 앞쪽으로 (볼 스피드 목적)" if ko else "a few mm higher and more forward (for ball speed)")],
     ["가벼운 샤프트" if ko else "Lightest stock shaft", "Ventus White/Black (A·" + ("시니어" if ko else "senior") + " flex)", "Ventus White/Black 4L · 4A · 4R · 4S"],
     ["가격" if ko else "Price", P("old", ko), P("m2d", ko)],
    ]
    note = ("※ 스펙 출처: MyGolfSpy·Golf Digest·GOLF.com 출시 기사, Tour Edge 보도자료, Carl's Golfland 스펙표. 기존 모델의 무게중심 수치는 확인한 자료에 없어 '—'로 두었습니다.") if ko else \
           ("Spec sources: MyGolfSpy, Golf Digest and GOLF.com launch stories, Tour Edge's press release and Carl's Golfland's spec table. We found no CG figure for the current model, so it's marked '—'.")
    return TN(H, rows) + SM.format(note)

def family_table(ko):
    H = ["모델", "로프트", "누구용", "미국 가격 (출처·확인일)"] if ko else ["Model", "Lofts", "Built for", "US price (source, check date)"]
    rows = [
     ["<b>Max 2.0 " + ("드라이버" if ko else "driver") + "</b>", "9°, 10.5°, 12°", "관용성·일관성" if ko else "forgiveness, consistency", P("m2d", ko)],
     ["<b>LS 2.0 " + ("드라이버" if ko else "driver") + "</b>", "9°, 10.5°", "스핀이 많은 빠른 스윙" if ko else "faster swings with too much spin", P("l2d", ko)],
     ["<b>Max 2.0 " + ("페어웨이우드" if ko else "fairway") + "</b>", "15°, 16.5°, 18°, 21°, 24°", "쉽게 띄우기" if ko else "easy launch", P("m2f", ko)],
     ["<b>LS 2.0 " + ("페어웨이우드" if ko else "fairway") + "</b>", "13°, 15°, 18°, 21°", "낮은 스핀·상급자" if ko else "lower spin, better players", P("l2f", ko)],
     ["<b>Max 2.0 " + ("하이브리드" if ko else "hybrid") + "</b>", "17°, 19°, 22°, 25°", "롱아이언 대체" if ko else "long-iron replacement", P("m2h", ko)],
    ]
    note = ("※ 로프트는 Tour Edge 보도자료 기준(오른손). LS 2.0 드라이버는 확인한 판매점 페이지가 없어 보도자료의 출시가를 적었습니다.") if ko else \
           ("Lofts are from Tour Edge's press release (right-handed). We didn't find a retailer page for the LS 2.0 driver, so its launch price is from the press release.")
    return TN(H, rows) + SM.format(note)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("신형:")+"Tour Edge Exotics 2.0(2027년형) 드라이버·우드·하이브리드가 12월 8일 예약 주문을 시작했습니다.",
 b("무엇이 바뀌었나:")+"바닥에 SpeedFlex 채널을 넣어 솔을 1.1mm→0.65mm로 얇게, Max 2.0은 10K 관용성을 유지하면서 볼 스피드를 노렸습니다.",
 b("시니어 결론:")+"드라이버 하나만 바꾼다면 할인된 기존 Exotics Max도 충분히 좋은 선택. 높은 로프트 우드·하이브리드까지 바꾼다면 2.0 라인을 기다릴 만합니다."]) + \
"<p>Tour Edge는 2026년 드라이버 테스트에서 가장 눈에 띈 브랜드 중 하나였습니다. MyGolfSpy는 기존 Exotics Max 드라이버가 <b>중간 스윙스피드 구간 1위, 전체 3위</b>였다고 정리했고, 가격도 대형 브랜드보다 낮았습니다. 그 후속작 <b>Exotics 2.0</b>이 12월 8일 공개되면서 연말에 드라이버를 바꾸려던 분들에게 고민이 하나 생겼습니다. <b>지금 할인된 기존 모델을 살까, 1월에 나오는 신형을 기다릴까?</b>" + S("pr", True) + "</p>" + \
"<p>이 글에서는 Golf Digest, GOLF.com, MyGolfSpy, Golf Monthly의 출시 기사와 리뷰, 그리고 오늘(2026-12-14) 직접 확인한 판매점 가격을 바탕으로 신형과 기존 모델을 비교했습니다. 모든 가격과 출시 시기 옆에는 출처와 확인일을 적었습니다.</p>" + \
"<h2>1. 언제, 얼마에 나오나</h2>" + \
f"<p>Tour Edge는 12월 8일부터 공식몰에서 예약 주문을 받고, {WHEN(True)}입니다. 드라이버 두 종류(Max 2.0, LS 2.0)의 가격은 같고, 페어웨이우드는 Max와 LS의 가격 차이가 큽니다.</p>" + \
family_table(True) + \
"<h2>2. 기존 Exotics Max와 무엇이 다른가 (드라이버)</h2>" + \
"<p>Golf Digest는 이번 변화의 핵심을 <b>바닥(솔)에 새로 넣은 SpeedFlex 채널</b>로 봤습니다. 솔 두께를 0.65mm까지 줄여 지난 모델보다 약 40% 얇게 만들었고, 이 덕분에 페이스가 더 잘 휘어 볼 스피드를 높인다는 설명입니다. Max 2.0은 페이스 인서트 면적도 커졌습니다.</p>" + \
spec_table(True) + \
B.check([
 "<b>관용성은 유지:</b> MyGolfSpy와 Golf Monthly 모두 Max 2.0이 10K급 관성모멘트를 그대로 유지했다고 전합니다.",
 "<b>무게중심 이동:</b> Max 2.0은 무게중심을 몇 mm 위·앞쪽으로 옮겨 볼 스피드를 노렸습니다. 일반적으로 이런 변화는 스핀을 줄이는 방향이라, 공이 잘 안 뜨는 분은 12° 로프트를 우선 고려하세요.",
 "<b>제조사 주장 수치:</b> Tour Edge는 스윙스피드 90mph에서 볼 스피드 +1.2mph, 캐리 +1.1야드를 주장합니다. MyGolfSpy에 따르면 비교 대상이 '경쟁사 10K 드라이버'로 적혀 있어, 기존 모델 대비 수치인지는 분명하지 않습니다. 독립 테스트 결과는 아직 없습니다.",
 "<b>조절 기능:</b> 뒤쪽 18g 무게추로 드로우·뉴트럴·페이드를 고를 수 있습니다(약 ±10야드, MyGolfSpy)."]) + \
"<h2>3. 첫 리뷰는 어땠나</h2>" + \
"<p>출시 당일 실제로 쳐 본 리뷰는 Golf Monthly가 유일했습니다. 이 리뷰는 Max 2.0을 '이번 출시 시즌의 의외의 복병'이라고 평가했고, 장점으로 <b>뛰어난 관용성, 예상보다 강한 볼 스피드, 절제된 고급스러운 외관</b>을, 단점으로 <b>임팩트 소리가 다소 크다</b>는 점을 꼽았습니다. 또 가장 업라이트한 설정에서 라이각이 66°까지 세워져 공이 왼쪽으로 출발하며 드로우가 걸리는 경향이 있었다고 적었습니다. 슬라이스가 고민인 시니어에게는 오히려 장점이 될 수 있지만, 훅이 나는 분은 피팅 때 라이각 설정을 꼭 확인하세요.</p>" + \
"<p>다만 Golf Monthly도 볼 스피드·스핀 같은 구체적인 숫자는 공개하지 않았습니다. 1월 매장 출시" + S("pr", True) + " 후 MyGolfSpy 같은 곳의 데이터 테스트가 나오면 기존 모델과의 실제 차이가 더 분명해질 것입니다.</p>" + \
"<h2>4. 모델별 장단점</h2>" + \
card("Tour Edge", "Exotics Max Driver (기존)", P("old", True), "MyGolfSpy 2026 테스트 중간 스윙스피드 1위·전체 3위. 지금은 할인가로 살 수 있습니다.",
     ["테스트로 검증된 관용성과 거리", "확인한 가격이 신형보다 $100 낮음" + S("old", True) + S("m2d", True), "12° 로프트와 A(시니어) 샤프트 선택지"],
     ["MyGolfSpy: 거리는 '평균보다 조금 나은 정도'", "Tour Edge 공식몰은 확인 당시 품절, 판매처마다 재고 차이"],
     "드라이버 하나만 바꾸고 예산을 아끼려는 분") + \
card("Tour Edge", "Exotics Max 2.0 Driver", P("m2d", True), "기존 Max의 10K 관용성을 유지하면서 얇은 솔과 큰 페이스로 볼 스피드를 노린 후속작.",
     ["Golf Monthly: '뛰어난 관용성', '예상보다 강한 볼 스피드'", "업라이트 설정에서 드로우 경향 → 슬라이스 완화에 도움", "Ventus White/Black 4A·4L 등 가벼운 샤프트"],
     ["독립 데이터 테스트가 아직 없음", "Golf Monthly: 임팩트 소리가 큰 편", "1월 중순 이후 발송(예약 주문)" + S("m2d", True)],
     "새 모델을 원하고, 슬라이스가 있는 분") + \
card("Tour Edge", "Exotics Max 2.0 Fairway", P("m2f", True), "얕은 페이스, 넓은 바닥, 더 깊고 낮은 무게중심으로 띄우기 쉽게 만든 페어웨이우드. 24°까지 있습니다.",
     ["16.5°·21°·24° 등 높은 로프트 선택지", "가벼운 White/Black 4A·4L 샤프트", "드라이버의 절반 가격"],
     ["호젤 로프트 조절 불가(Golf Digest)", "출시 직후라 독립 테스트 없음"],
     "3번 우드가 안 뜨는 분, 7·9번 우드를 찾는 분") + \
card("Tour Edge", "Exotics Max 2.0 Hybrid", P("m2h", True), "텅스텐 바닥 무게, 큰 헤드, 깊은 무게중심의 하이브리드. 22°·25°가 롱아이언 대체용입니다.",
     ["25°까지 높은 로프트", "4A·4L 경량 샤프트 선택지", "이번 라인에서 가장 낮은 가격"],
     ["확인한 자료에 독립 테스트 결과 없음", "판매점마다 발송 예정일 표기가 다름"],
     "5·6번 아이언이 어려운 분") + \
"<h2>5. 지금 살까, 기다릴까? (시니어 기준)</h2>" + \
TN(["상황", "추천", "이유"], [
 ["드라이버만 바꾼다, 예산이 중요", "기존 Exotics Max", "테스트 검증 + 확인한 가격 $100 낮음" + S("old", True) + S("m2d", True)],
 ["슬라이스가 심하다", "Max 2.0 (12°, 업라이트 설정)", "업라이트 설정에서 드로우 경향(Golf Monthly)"],
 ["3번 우드·롱아이언도 같이 바꾼다", "Max 2.0 우드 + 하이브리드", "24° 우드·25° 하이브리드로 높은 로프트 구성"],
 ["스윙스피드가 빠르고 스핀이 많다", "LS 2.0", "저스핀·작은 헤드 모양 선호 골퍼용(GOLF.com)"],
 ["확실한 데이터를 보고 사고 싶다", "1~2월 테스트 결과 대기", "아직 독립 테스트 없음"]]) + \
B.check([
 "<b>로프트부터:</b> 스윙스피드가 90mph 이하라면 10.5°보다 12°가 더 맞는 경우가 많습니다. 드라이버 계산기로 먼저 확인해 보세요.",
 "<b>샤프트 무게:</b> Max 2.0은 40g대 Ventus White/Black(4A=시니어 강도)을 기본 선택지로 둡니다. 무거운 샤프트로 주문하면 신형 효과가 줄어듭니다.",
 "<b>예약 주문 조건:</b> 판매점 중에는 주문 때 전액 결제를 요구하는 곳이 있습니다. 반품 조건을 확인하세요.",
 "<b>함께 읽기:</b> <a href='/blog/slow-swing-drivers-2026'>스윙스피드 90마일 이하 드라이버</a>, <a href='/blog/senior-7-wood-9-wood'>시니어 7번·9번 우드 가이드</a>, <a href='/blog/senior-hybrids-2026'>시니어 하이브리드 비교</a>."]) + \
"<h3>이 글에서 다룬 클럽 가격 보기</h3>" + B.picks([
 ("가성비·검증됨", "Tour Edge Exotics Max Driver", "할인된 기존 모델."),
 ("신형 드라이버", "Tour Edge Exotics Max 2.0 Driver", "10K 관용성 + 얇은 솔."),
 ("잘 뜨는 우드", "Tour Edge Exotics Max 2.0 Fairway", "24°까지 높은 로프트."),
 ("롱아이언 대체", "Tour Edge Exotics Max 2.0 Hybrid", "25°까지, 가장 낮은 가격.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격과 발송 일정은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("New:")+"Tour Edge's Exotics 2.0 (2027) drivers, fairway woods and hybrid opened for pre-order on December 8.",
 b("What changed:")+"a SpeedFlex sole channel thins the sole from 1.1mm to 0.65mm; the Max 2.0 keeps 10K forgiveness while chasing ball speed.",
 b("For seniors:")+"replacing only the driver? The discounted current Exotics Max is still a strong buy. Redoing woods and hybrids too? The 2.0 line is worth the wait."]) + \
"<p>Tour Edge was one of the surprise brands of the 2026 driver tests. MyGolfSpy notes the current Exotics Max driver <b>finished first for mid swing speeds and third overall</b>, at a lower price than the big names. Its successor, <b>Exotics 2.0</b>, was unveiled on December 8, which leaves anyone shopping for a holiday driver with a real question: <b>buy the discounted current model now, or wait for the new one in January?</b>" + S("pr", False) + "</p>" + \
"<p>This guide compares the two using launch coverage and reviews from Golf Digest, GOLF.com, MyGolfSpy and Golf Monthly, plus retailer prices we checked today (2026-12-14). Every price and release date has its source and check date beside it.</p>" + \
"<h2>1. When it arrives and what it costs</h2>" + \
f"<p>Tour Edge started taking pre-orders on its own site on December 8, with the line {WHEN(False)}. Both drivers (Max 2.0 and LS 2.0) cost the same; the fairway woods differ a lot between Max and LS.</p>" + \
family_table(False) + \
"<h2>2. What's different from the current Exotics Max (driver)</h2>" + \
"<p>Golf Digest calls the new <b>SpeedFlex channel in the sole</b> the biggest change. The sole is thinned to 0.65mm, about 40 percent thinner than last year, so the face can flex more for ball speed. The Max 2.0 also gets a larger face insert.</p>" + \
spec_table(False) + \
B.check([
 "<b>Forgiveness stays:</b> both MyGolfSpy and Golf Monthly say the Max 2.0 keeps its 10K-class MOI.",
 "<b>CG moved:</b> the Max 2.0's center of gravity sits a few millimeters higher and more forward for ball speed. Changes like that usually lower spin, so if you struggle to launch the ball, start with the 12° head.",
 "<b>Maker's numbers:</b> Tour Edge claims +1.2 mph ball speed and +1.1 yards of carry at a 90 mph swing speed. MyGolfSpy notes the comparison is listed against 'a competitive 10K driver', so it may not be versus the old Exotics. No independent test data exists yet.",
 "<b>Adjustability:</b> an 18g rear weight offers draw, neutral and fade settings (about ±10 yards, per MyGolfSpy)."]) + \
"<h2>3. What the first review says</h2>" + \
"<p>Golf Monthly published the only hands-on review on launch day. It called the Max 2.0 a possible 'surprise package of this launch season', listing <b>superb forgiveness, surprisingly strong ball speeds and understated premium looks</b> as pros and a <b>louder impact sound</b> as the main con. It also found the lie angle reaches 66° in the most upright setting, which started shots left with a draw bias. That can help seniors who fight a slice, but if you hook the ball, check the lie setting during your fitting.</p>" + \
"<p>Golf Monthly didn't publish ball speed or spin numbers either. Once the line reaches stores in January" + S("pr", False) + ", data tests from outlets like MyGolfSpy should show how much it really gains over the current model.</p>" + \
"<h2>4. Pros and cons by model</h2>" + \
card("Tour Edge", "Exotics Max Driver (current)", P("old", False), "First for mid swing speeds and third overall in MyGolfSpy's 2026 testing, now available at a discount.",
     ["Test-proven forgiveness and distance", "Checked price is $100 below the new model" + S("old", False) + S("m2d", False), "12° loft and A (senior) shaft options"],
     ["MyGolfSpy: only slightly better than average for distance", "Tour Edge's own store was sold out when we checked; stock varies by retailer"],
     "Golfers replacing just the driver who want to save money", ko=False) + \
card("Tour Edge", "Exotics Max 2.0 Driver", P("m2d", False), "Keeps the Max's 10K forgiveness and adds a thinner sole and larger face for ball speed.",
     ["Golf Monthly: 'superb levels of forgiveness', 'surprisingly strong ball speeds'", "Draw bias in the upright setting can tame a slice", "Light Ventus White/Black shafts in 4A and 4L"],
     ["No independent data test yet", "Golf Monthly: impact sound is on the loud side", "Pre-order; ships from mid-January" + S("m2d", False)],
     "Golfers who want the newest model and fight a slice", ko=False) + \
card("Tour Edge", "Exotics Max 2.0 Fairway", P("m2f", False), "A shallower face, wider sole and deeper, lower CG make it easy to launch, with lofts up to 24°.",
     ["High-loft options: 16.5°, 21°, 24°", "Light White/Black 4A and 4L shafts", "Half the price of the driver"],
     ["Fixed hosel, no loft adjustment (Golf Digest)", "Too new for independent testing"],
     "Golfers who can't launch a 3-wood, or want a 7- or 9-wood", ko=False) + \
card("Tour Edge", "Exotics Max 2.0 Hybrid", P("m2h", False), "Tungsten sole weight, a bigger head and a deep CG; the 22° and 25° replace long irons.",
     ["High lofts up to 25°", "4A and 4L lightweight shaft options", "The lowest price in the line"],
     ["No independent test results in the sources we read", "Retailers list different ship dates"],
     "Golfers who struggle with the 5- and 6-iron", ko=False) + \
"<h2>5. Buy now or wait? (a senior's view)</h2>" + \
TN(["If you...", "Pick", "Why"], [
 ["are replacing only the driver on a budget", "Current Exotics Max", "Test-proven, and the checked price is $100 lower" + S("old", False) + S("m2d", False)],
 ["fight a big slice", "Max 2.0 (12°, upright setting)", "Draw bias in the upright setting (Golf Monthly)"],
 ["are also replacing the 3-wood and long irons", "Max 2.0 woods + hybrid", "A high-loft setup with the 24° wood and 25° hybrid"],
 ["swing fast and spin it too much", "LS 2.0", "Built for high-spin players who like a smaller shape (GOLF.com)"],
 ["want hard data before buying", "Wait for January–February tests", "No independent test yet"]]) + \
B.check([
 "<b>Loft first:</b> at 90 mph or slower, 12° often fits better than 10.5°. Check with the driver calculator first.",
 "<b>Shaft weight:</b> the Max 2.0 offers 40-gram Ventus White/Black shafts (4A = senior flex). Ordering a heavy shaft cancels much of the benefit.",
 "<b>Pre-order terms:</b> some retailers take full payment at checkout. Check the return policy.",
 "<b>Related reading:</b> <a href='/blog/slow-swing-drivers-2026'>drivers for swing speeds under 90 mph</a>, <a href='/blog/senior-7-wood-9-wood'>7-wood and 9-wood for seniors</a> and <a href='/blog/senior-hybrids-2026'>senior hybrids compared</a>."]) + \
"<h3>Check prices on clubs in this guide</h3>" + B.picks([
 ("Proven value", "Tour Edge Exotics Max Driver", "The discounted current model."),
 ("New driver", "Tour Edge Exotics Max 2.0 Driver", "10K forgiveness, thinner sole."),
 ("Easy-launch wood", "Tour Edge Exotics Max 2.0 Fairway", "Lofts up to 24°."),
 ("Long-iron fix", "Tour Edge Exotics Max 2.0 Hybrid", "Up to 25°, lowest price.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices and ship dates vary by store and may have changed since the check date shown next to each one.</p>"

P_ = dict(file="blog-tour-edge-exotics-2-0.html", bg="exo2", calc="driver", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="신제품 · 드라이버", cat_en="New gear & drivers",
 title_ko="Tour Edge Exotics 2.0 (2027) vs 기존 Exotics Max: 할인 모델 살까, 1월 신형 기다릴까?",
 title_en="Tour Edge Exotics 2.0 (2027) vs Exotics Max: buy the discount or wait for January?",
 desc_ko="12월 8일 공개된 Tour Edge Exotics 2.0 드라이버·우드·하이브리드와 기존 Exotics Max 비교: 바뀐 점, 첫 리뷰, 출처를 단 미국 가격, 시니어 선택 가이드.",
 desc_en="Tour Edge's new Exotics 2.0 drivers, woods and hybrid vs the current Exotics Max: what changed, the first review, sourced US prices and a senior buying guide.",
 sub_ko="2026 테스트에서 돋보인 Exotics Max의 후속작이 나왔습니다. 시니어 골퍼 기준으로 지금 살지, 기다릴지 정리했습니다.",
 sub_en="The follow-up to one of 2026's standout drivers is here. Should seniors buy the discounted model now or wait?",
 cta_ko=("내 스윙에 맞는 드라이버 로프트·샤프트는?","드라이버 거리와 미스 방향을 넣으면 로프트·샤프트·모델을 추천합니다.","드라이버 계산기 열기"),
 cta_en=("Which driver loft and shaft fit your swing?","Enter your driver distance and usual miss for loft, shaft and model picks.","Open the driver calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("Golf Digest — Tour Edge Exotics 2.0 drivers, fairway woods, hybrids: What you need to know","https://www.golfdigest.com/story/tour-edge-exotics-2-0-drivers-fairway-woods-hybrids-what-you-need-to-know"),
  ("GOLF.com — Tour Edge Exotics woods put focus back on speed","https://golf.com/gear/drivers/tour-edge-exotics-woods-put-focus-back-on-speed/"),
  ("MyGolfSpy — It's Not Easy Following Up A Smash Hit But Don't Tour Edge That","https://mygolfspy.com/news-opinion/its-not-easy-following-up-a-smash-hit-but-dont-tour-edge-that/"),
  ("Golf Monthly — Tour Edge Exotics Max 2.0 driver review","https://www.golfmonthly.com/reviews/drivers/tour-edge-exotics-max-2-0-driver-review"),
  ("Plugged In Golf — Golf News, December 8, 2026","https://pluggedingolf.com/golf-news-december-8-2026/"),
  ("Tour Edge press release via The Golf Wire — Exotics 2.0 metalwoods (prices, lofts, dates; checked 2026-12-14)",U["pr"]),
  ("PGA TOUR Superstore — 2027 Exotics Max 2.0 Driver (price checked 2026-12-14)",U["m2d"]),
  ("PGA TOUR Superstore — 2027 Exotics Max 2.0 Fairway (price checked 2026-12-14)",U["m2f"]),
  ("PGA TOUR Superstore — 2027 Exotics LS 2.0 Fairway (price checked 2026-12-14)",U["l2f"]),
  ("PGA TOUR Superstore — 2027 Exotics Max 2.0 Hybrid (price checked 2026-12-14)",U["m2h"]),
  ("Carl's Golfland — Tour Edge Exotics Max Driver (price and specs checked 2026-12-14)",U["old"]),
  ("Tour Edge — Exotics Max Driver (price checked 2026-12-14)",U["te"]),
  ("Golf Discount — Tour Edge Exotics Max 2.0 Driver (pre-order terms checked 2026-12-14)","https://www.golfdiscount.com/products/tour-edge-exotics-max-2-0-driver-2027")])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
