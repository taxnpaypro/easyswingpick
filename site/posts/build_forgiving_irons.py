import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["firons"] = "radial-gradient(120% 120% at 80% 0%,#2c5a4a 0%,#143329 55%,#081a14 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-03"

# ---- price pages actually opened on 2026-12-03 (owner rule 2026-11-24: every price has its own source + check date)
U = dict(
 km="https://www.golfgalaxy.com/p/cobra-2026-king-max-irons-25cobmgolfkngm26stqkt/25cobmgolfkngm26stqkt",
 hl="https://www.2ndswing.com/golf-clubs/iron-sets/tour-edge-2026-hot-launch-max-d-iron-set/2026-hl-max-d-iw-sts",
 zh="https://www.2ndswing.com/golf-clubs/iron-sets/srixon-zxir-hl-iron-set",
 zr="https://www.golfgalaxy.com/p/srixon-2025-zxir-irons-25srimgolfzxrstl5phxk/25srimgolfzxrstl5phxk",
 tk="https://takomogolf.com/products/iron-101-mkii",
)
LAB = {"km": "Golf Galaxy", "hl": "2nd Swing", "zh": "2nd Swing", "zr": "Golf Galaxy", "tk": "Takomo"}
def S(k, ko): return B.src(LAB[k] + (" 공식" if ko and k == "tk" else ""), U[k], ko, D)
PRICE = {
 "km": ("$999.00~$1,099.00 (5~9번·PW·GW 7개, 스틸/그래파이트)", "$999.00–$1,099.00 (5-9, PW, GW; steel or graphite)"),
 "hl": ("개당 $89.99부터 (기본 구성 5~PW·AW)", "from $89.99 per club (stock set 5-PW, AW)"),
 "zh": ("개당 $157.15부터 (기본 구성 4~PW, 예약 주문 표시)", "from $157.15 per club (stock set 4-PW; marked pre-order)"),
 "zr": ("$1,099.98~$1,199.99 (5~9번·PW·AW 7개)", "$1,099.98–$1,199.99 (5-9, PW, AW)"),
 "tk": ("$579.00 (5번~GW 7개, 직판)", "$579.00 (5-iron to GW, 7 clubs; sold direct)"),
}
NOP = ("미국 달러 가격 미확인", "US-dollar price not verified")
def P(k, ko=True): return (PRICE[k][0 if ko else 1] + S(k, ko)) if k else NOP[0 if ko else 1]

def data_table(ko):
    H = ["아이언", "분류", "관용성 점수", "샷 면적 (제곱야드)", "캐리 편차 (야드)"] if ko else \
        ["Iron", "Category", "Forgiveness score", "Shot area (sq yd)", "Carry Δ (yd)"]
    gi, sgi = ("게임 임프루브먼트", "슈퍼 게임 임프루브먼트") if ko else ("Game-improvement", "Super game-improvement")
    rows = [
     ["<b>COBRA KING MAX</b>", sgi, "<b>9.3</b>", "859", "7.91"],
     ["<b>Tour Edge Hot Launch Max D</b>", sgi, "9.1", "817", "7.22"],
     ["<b>Srixon ZXiR HL</b>", sgi, "9.0", "<b>795</b>", "8.32"],
     ["<b>Srixon ZXiR</b>", gi, "9.2", "1,035", "7.88"],
     ["<b>Takomo Iron 101 MKII</b>", gi, "9.1", "923", "7.83"],
     ["<b>Haywood SV.2</b>", gi, "9.1", "816", "7.46"],
    ]
    note = ("※ 출처: MyGolfSpy \"If You Miss The Center, Start Here: Most Forgiving Irons of 2026\". 분류별 관용성 상위 3개 모델입니다. "
            "샷 면적은 공이 떨어진 범위의 넓이(작을수록 탄착군이 모임), 캐리 편차는 샷마다 캐리 거리가 얼마나 달라졌는지(작을수록 거리가 일정)입니다. "
            "분류가 다르면 테스트 그룹도 달라서, 다른 분류끼리 점수를 바로 비교하지는 마세요.") if ko else \
           ("Source: MyGolfSpy, \"If You Miss The Center, Start Here: Most Forgiving Irons of 2026.\" The top three in each category for forgiveness. "
            "Shot area is the size of the landing pattern (smaller = tighter); carry Δ is how much carry varied shot to shot (smaller = more consistent). "
            "Categories were tested as separate groups, so don't compare scores across categories directly.")
    PH = ["아이언", "미국 가격 (출처·확인일)"] if ko else ["Iron", "US price (source, check date)"]
    pr = [[f"<b>{n}</b>", P(k, ko)] for n, k in [("COBRA KING MAX", "km"), ("Tour Edge Hot Launch Max D", "hl"), ("Srixon ZXiR HL", "zh"),
          ("Srixon ZXiR", "zr"), ("Takomo Iron 101 MKII", "tk"), ("Haywood SV.2", None)]]
    pn = ("※ 판매처마다 가격을 '세트'로 적기도, '1개당'으로 적기도 합니다. 개당 가격은 세트 개수만큼 곱해서 비교하세요. Haywood 공식몰은 확인 당시 캐나다 달러로만 표시돼 미국 가격을 적지 않았습니다.") if ko else \
         ("Some stores list a set price and others a per-club price; multiply per-club prices by the number of clubs to compare. Haywood's store showed only Canadian dollars when we checked, so no US price is listed.")
    return B.table(H, rows) + SM.format(note) + TN(PH, pr) + SM.format(pn)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("관용성 1위(슈퍼 GI):")+"COBRA KING MAX 9.3 — 오프셋이 크고 로프트가 높아 슬라이스가 있는 분에게 맞춘 모델입니다.",
 b("가장 모이는 탄착군:")+"Srixon ZXiR HL — 샷 면적 795제곱야드로 6개 중 가장 작았습니다.",
 b("공이 잘 안 뜬다면:")+"Tour Edge Hot Launch Max D — 4·5·6번이 하이브리드형 '아이언우드'이고, 확인한 가격도 가장 낮은 축입니다."]) + \
"<p>나이가 들면서 7번 아이언 거리가 줄고, 공이 예전만큼 뜨지 않으며, 페이스 중앙을 벗어난 샷이 늘었다면 <b>아이언의 '관용성'</b>을 먼저 봐야 합니다. 관용성이 높은 아이언은 빗맞아도 거리와 방향을 덜 잃습니다. 시니어 골퍼에게는 최대 비거리보다 <b>매번 비슷한 거리로 그린 근처에 보내는 능력</b>이 스코어에 더 큰 영향을 줍니다.</p>" + \
"<p>MyGolfSpy는 2026년 아이언 테스트 데이터를 다시 정리해 <b>'가장 관용성 높은 아이언'</b>을 분류별로 발표했습니다. 이 글에서는 그중 시니어·초중급 골퍼에게 해당하는 <b>게임 임프루브먼트(GI)</b>와 <b>슈퍼 게임 임프루브먼트(SGI)</b> 두 분류의 상위 6개 모델을 비교하고, 모델별 장단점과 오늘 직접 확인한 미국 가격(출처·확인일 표시)을 정리했습니다.</p>" + \
"<h2>1. 관용성은 어떻게 측정했나</h2>" + \
"<p>MyGolfSpy는 관용성을 <b>\"여러 번 스윙했을 때 캐리 거리, 볼 스피드, 스핀, 탄착 분산을 얼마나 일정하게 유지하는가\"</b>로 정의합니다. 2026년에는 아이언을 4개 분류(플레이어스, 플레이어스 디스턴스, 게임 임프루브먼트, 슈퍼 게임 임프루브먼트)로 나눠 테스트했습니다.</p>" + \
B.check([
 "<b>측정 장비:</b> 실내에서 Foresight GC Quad 론치 모니터와 Titleist Pro V1 공으로 측정했습니다.",
 "<b>샷 면적:</b> 공이 떨어진 범위의 넓이입니다. 숫자가 작을수록 공이 한곳에 모입니다.",
 "<b>캐리 편차:</b> 샷마다 캐리 거리가 얼마나 달랐는지입니다. 작을수록 '7번으로 치면 늘 비슷한 거리'에 가깝습니다.",
 "<b>숫자는 테스터 평균:</b> 내 스윙에서 똑같이 나온다는 뜻은 아닙니다. 모델 간 차이를 보는 참고 자료로 쓰세요."]) + \
"<h2>2. GI와 SGI, 나는 어느 쪽일까?</h2>" + \
"<p><b>게임 임프루브먼트(GI)</b>는 일반 아이언보다 헤드가 조금 크고 관용성이 높은, 가장 많은 골퍼가 쓰는 분류입니다. <b>슈퍼 게임 임프루브먼트(SGI)</b>는 헤드가 더 크고, 무게중심이 더 낮으며, 오프셋(샤프트보다 페이스가 뒤에 있는 정도)이 큰 편이라 공을 띄우기 쉽고 슬라이스를 줄이는 데 유리합니다.</p>" + \
TN(["이런 분이라면", "먼저 볼 분류"], [
 ["공이 잘 안 뜨고, 롱아이언이 어렵다", "SGI"],
 ["슬라이스가 자주 난다", "SGI (오프셋 큰 모델)"],
 ["탄도는 괜찮은데 빗맞은 샷 거리 손해가 크다", "GI"],
 ["헤드가 너무 크면 부담스럽다", "GI"]]) + \
"<p>MyGolfSpy는 Srixon ZXiR을 '어느 정도 스윙 스피드가 있는 중·고 핸디캡 골퍼'용으로, Tour Edge Hot Launch Max D를 '공을 띄우기 어려운 골퍼'용으로 소개했습니다. 스윙이 느린 시니어라면 SGI부터 시타해 보는 것이 자연스러운 순서입니다.</p>" + \
"<h2>3. 관용성 상위 6개 비교표 (데이터·확인한 가격)</h2>" + \
"<p>아래 가격은 오늘(2026-12-03) 판매점·제조사 페이지에서 직접 확인한 값이며, 각 가격 옆에 출처와 확인일을 적었습니다. 연말 할인 기간이라 가격이 자주 바뀌니 구매 전 다시 확인하세요.</p>" + \
data_table(True) + \
"<h2>4. 모델별 장단점</h2>" + \
"<h3>슈퍼 게임 임프루브먼트 (공을 쉽게 띄우는 쪽)</h3>" + \
card("COBRA", "KING MAX Irons", P("km", True), "MyGolfSpy SGI 관용성 1위(9.3). GOLF.com은 '더 많은 오프셋과 더 높은 로프트'로 최대 관용성이 필요하고 슬라이스와 싸우는 골퍼용이라고 설명합니다.",
     ["관용성 9.3으로 6개 중 최고 점수", "MyGolfSpy: '빗맞아도 탄도를 일정하게 유지했다'", "GOLF.com: 3D 프린팅 메달리온으로 무게중심을 2mm 낮춤"],
     ["캐리 편차 7.91야드로 같은 분류 Tour Edge(7.22)보다 큼", "확인한 가격 중 높은 편"],
     "슬라이스가 있고 공이 낮게 뜨는 분") + \
card("Tour Edge", "Hot Launch Max D Irons", P("hl", True), "MyGolfSpy가 꼽은 2026 SGI 아이언 최고 모델. 관용성 9.1, 정확도 9.7, 종합 9.3입니다.",
     ["캐리 편차 7.22야드로 SGI 3개 중 가장 일정", "4·5·6번이 하이브리드형 '아이언우드' (MyGolfSpy)", "Tour Edge 발표 기준 7번 로프트 32°로 높게 뜨는 설계"],
     ["헤드 모양이 커서 일반 아이언 느낌을 원하면 어색할 수 있음", "판매처 표기가 '개당' 가격이라 세트 총액은 직접 계산해야 함"],
     "공을 띄우기 어려운 분, 예산을 아끼려는 분") + \
card("Srixon", "ZXiR HL Irons", P("zh", True), "SGI 관용성 9.0. MyGolfSpy에 따르면 샷 면적이 이 분류에서 가장 작았습니다(795제곱야드).",
     ["탄착군이 가장 좁게 모임", "ZXiR보다 가볍고 높게 뜨는 'HL' 버전", "2nd Swing 기본 그래파이트 샤프트에 A(시니어)·L 강도 선택지"],
     ["MyGolfSpy: 다른 두 모델보다 캐리·볼 스피드 편차가 큼(캐리 편차 8.32야드)", "확인 시점에 '예약 주문' 표시"],
     "방향이 거리보다 중요하고, 가벼운 세트를 원하는 분") + \
"<h3>게임 임프루브먼트 (일반 아이언에 가까운 쪽)</h3>" + \
card("Srixon", "ZXiR Irons", P("zr", True), "GI 관용성 1위(9.2). MyGolfSpy '2026 가장 똑똑한 아이언 구매' 3위이며, GI 테스트 20여 개 중 종합 4위였습니다.",
     ["MyGolfSpy: 스핀이 일정한 것이 관용성의 핵심", "거리·정확도도 상위 7위 안", "Srixon 2세대 ZXi 라인(ZXi7·ZXi5·ZXi5+·ZXiU)에서도 GI용은 ZXiR·ZXiR HL이 맡는다고 GolfWRX가 설명"],
     ["샷 면적 1,035제곱야드로 6개 중 가장 넓음", "확인한 가격 중 가장 비싼 축"],
     "어느 정도 스윙 스피드가 있고, 일반 아이언 모양을 선호하는 분") + \
card("Takomo", "Iron 101 MKII", P("tk", True), "GI 관용성 공동 2위(9.1). 공식몰에서만 파는 직판(DTC) 브랜드라 가격이 낮습니다.",
     ["확인한 세트 가격 중 가장 낮음", "MyGolfSpy: 캐스트 중공(hollow-body) 구조", "4번을 빼고 갭 웨지를 넣은 구성"],
     ["매장에서 시타하기 어려움(직판)", "그래파이트 샤프트는 커스텀 옵션"],
     "가격 대비 관용성을 원하고 온라인 구매가 편한 분") + \
card("Haywood", "SV.2 Irons", P(None, True), "GI 관용성 공동 2위(9.1). 샷 면적 816제곱야드, 캐리 편차 7.46야드로 GI 3개 중 가장 작았습니다.",
     ["MyGolfSpy: '샷 패턴만 보면 가장 반복성이 좋은 GI 아이언'", "공식몰 기준 7번 로프트 29.5°", "주문 제작 후 3주 내 발송"],
     ["MyGolfSpy: 거리는 평균 이하", "공식 반품 정책: 기성 세트 30일·재입고 수수료 10%, 커스텀은 반품 불가"],
     "거리보다 일정한 샷을 원하는 분") + \
"<h2>5. 시니어 골퍼를 위한 선택 가이드</h2>" + \
TN(["이런 분이라면", "추천", "이유"], [
 ["슬라이스 + 낮은 탄도", "COBRA KING MAX", "오프셋·높은 로프트, SGI 관용성 1위"],
 ["공이 거의 안 뜬다", "Tour Edge Hot Launch Max D", "4~6번이 아이언우드, 캐리 편차 가장 작음(SGI)"],
 ["방향이 가장 중요", "Srixon ZXiR HL", "샷 면적 가장 작음"],
 ["일반 아이언 모양 선호", "Srixon ZXiR", "GI 관용성 1위"],
 ["예산이 중요하다", "Takomo 101 MKII, Tour Edge Hot Launch Max D", "확인한 가격 기준 낮은 축"]]) + \
B.check([
 "<b>샤프트부터:</b> 스윙이 느리면 가벼운 그래파이트 샤프트가 공을 띄우는 데 도움이 됩니다. 헤드만 바꾸고 무거운 스틸을 그대로 쓰면 효과가 줄어듭니다.",
 "<b>롱아이언은 빼기:</b> 5·6번이 어렵다면 하이브리드로 바꾸는 것도 방법입니다. <a href='/blog/senior-hybrids-2026'>시니어 하이브리드 비교</a>와 <a href='/blog/senior-7-wood-9-wood'>7번·9번 우드 가이드</a>를 참고하세요.",
 "<b>로프트 확인:</b> 같은 '7번'이라도 모델마다 로프트가 다릅니다(예: Haywood SV.2 29.5°, Tour Edge Max D 32°). 거리 숫자만 비교하지 마세요.",
 "<b>시타는 7번으로:</b> 여러 번 쳐서 가장 짧게 나간 샷과 가장 길게 나간 샷의 차이를 비교해 보세요. 그 차이가 작은 아이언이 내게 관용성 높은 아이언입니다."]) + \
"<h3>이 글에서 다룬 아이언 가격 보기</h3>" + B.picks([
 ("슬라이스·관용성", "COBRA KING MAX Irons", "SGI 관용성 1위 9.3."),
 ("잘 뜨는 세트", "Tour Edge Hot Launch Max D Irons", "아이언우드 구성, 낮은 가격."),
 ("좁은 탄착군", "Srixon ZXiR HL Irons", "샷 면적 가장 작음."),
 ("GI 1위", "Srixon ZXiR Irons", "GI 관용성 9.2.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 2026 모델은 중고 매물도 많으니 함께 비교해 보세요.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("Most forgiving (super GI):")+"COBRA KING MAX at 9.3 — more offset and higher lofts, built for golfers who fight a slice.",
 b("Tightest pattern:")+"Srixon ZXiR HL — a 795 sq yd shot area, the smallest of the six.",
 b("Can't get it airborne?")+"Tour Edge Hot Launch Max D — hybrid-style ironwoods for the 4, 5 and 6, and one of the lowest checked prices."]) + \
"<p>If your 7-iron has lost yards, the ball doesn't climb like it used to, and more strikes miss the center of the face, <b>forgiveness</b> is the first thing to look for in a new set. A forgiving iron loses less distance and direction on mishits. For senior golfers, <b>hitting a similar distance every time</b> usually matters more to the score than maximum yardage.</p>" + \
"<p>MyGolfSpy went back through its 2026 iron test data and named the <b>most forgiving irons</b> in each category. This guide compares the top six from the two categories most seniors and mid-to-high handicappers should look at, <b>game-improvement (GI)</b> and <b>super game-improvement (SGI)</b>, with pros and cons for each model and US prices we checked today, each with its source and check date.</p>" + \
"<h2>1. How forgiveness was measured</h2>" + \
"<p>MyGolfSpy defines forgiveness as <b>how tightly a club holds carry distance, ball speed, spin and shot dispersion together across swings</b>. In 2026 it tested irons in four categories: player's, player's distance, game-improvement and super game-improvement.</p>" + \
B.check([
 "<b>Equipment:</b> measured indoors with a Foresight GC Quad launch monitor and Titleist Pro V1 balls.",
 "<b>Shot area:</b> the size of the landing pattern. Smaller means the ball finishes in a tighter group.",
 "<b>Carry Δ:</b> how much carry varied shot to shot. Smaller means your 7-iron goes about the same distance every time.",
 "<b>These are tester averages:</b> your own numbers will differ. Use them to compare models, not as a promise."]) + \
"<h2>2. GI or SGI: which one are you?</h2>" + \
"<p><b>Game-improvement (GI)</b> irons have slightly larger heads and more forgiveness than standard irons; it's the category most golfers play. <b>Super game-improvement (SGI)</b> irons go further: bigger heads, a lower center of gravity and usually more offset (the face sits behind the shaft), which makes it easier to launch the ball and helps reduce a slice.</p>" + \
TN(["If you...", "Start with"], [
 ["struggle to get the ball up, and long irons are hard", "SGI"],
 ["slice often", "SGI (high-offset models)"],
 ["launch it fine but lose a lot on mishits", "GI"],
 ["dislike a very large head", "GI"]]) + \
"<p>MyGolfSpy pitched the Srixon ZXiR at mid-to-high handicappers with some speed, and the Tour Edge Hot Launch Max D at golfers who can't get the ball airborne. If your swing has slowed down, testing SGI first is the natural order.</p>" + \
"<h2>3. The top six compared (data and checked prices)</h2>" + \
"<p>Each price below was checked today (2026-12-03) on a retailer or maker page, with the source and date beside it. Holiday sale prices change often, so check again before you buy.</p>" + \
data_table(False) + \
"<h2>4. Pros and cons by model</h2>" + \
"<h3>Super game-improvement (easiest to launch)</h3>" + \
card("COBRA", "KING MAX Irons", P("km", False), "MyGolfSpy's most forgiving SGI iron (9.3). GOLF.com says its larger head, more offset and higher lofts target golfers who need maximum forgiveness and fight a slice.",
     ["9.3 forgiveness, the highest score of the six", "MyGolfSpy: kept trajectory consistent even on off-center hits", "GOLF.com: a 3D-printed medallion lowers the CG by 2mm"],
     ["7.91-yard carry Δ, wider than the Tour Edge (7.22)", "Toward the higher end of checked prices"],
     "Golfers who slice and launch the ball low", ko=False) + \
card("Tour Edge", "Hot Launch Max D Irons", P("hl", False), "MyGolfSpy's top super game-improvement iron of 2026: 9.1 forgiveness, 9.7 accuracy and 9.3 overall.",
     ["7.22-yard carry Δ, the most consistent of the SGI three", "Hybrid-style ironwoods replace the 4, 5 and 6 (MyGolfSpy)", "32° 7-iron per Tour Edge's launch release, built to launch high"],
     ["Large, hybrid-like shapes can feel odd if you want a traditional iron look", "Listed per club, so you have to add up the set total"],
     "Golfers who struggle to get the ball airborne, or want to save money", ko=False) + \
card("Srixon", "ZXiR HL Irons", P("zh", False), "9.0 SGI forgiveness, with the smallest shot area in its category according to MyGolfSpy (795 sq yd).",
     ["The tightest landing pattern of the six", "The lighter, higher-launching 'HL' version of the ZXiR", "2nd Swing lists stock graphite in A (senior) and L flexes"],
     ["MyGolfSpy: wider carry and ball-speed deltas than the other two (8.32-yard carry Δ)", "Marked pre-order when we checked"],
     "Golfers who value direction over distance and want a lighter set", ko=False) + \
"<h3>Game-improvement (closer to a standard iron)</h3>" + \
card("Srixon", "ZXiR Irons", P("zr", False), "The most forgiving GI iron (9.2). It ranked #3 in MyGolfSpy's 'smartest iron buys of 2026' and fourth overall among 20-plus GI irons.",
     ["MyGolfSpy: spin consistency does the heavy lifting", "Top seven in distance and accuracy too", "GolfWRX notes that in Srixon's 2nd-gen ZXi line (ZXi7, ZXi5, ZXi5+, ZXiU) the ZXiR and ZXiR HL still serve game-improvement golfers"],
     ["1,035 sq yd shot area, the widest of the six", "Among the most expensive checked prices"],
     "Golfers with some speed who prefer a traditional iron shape", ko=False) + \
card("Takomo", "Iron 101 MKII", P("tk", False), "Tied second for GI forgiveness (9.1). Takomo sells direct to consumers, which keeps the price low.",
     ["The lowest checked set price", "MyGolfSpy: cast, hollow-body construction", "Drops the 4-iron and adds a gap wedge"],
     ["Hard to try in a store (direct-only)", "Graphite shafts are a custom option"],
     "Value seekers comfortable buying online", ko=False) + \
card("Haywood", "SV.2 Irons", P(None, False), "Tied second for GI forgiveness (9.1), with an 816 sq yd shot area and 7.46-yard carry Δ, the smallest of the GI three.",
     ["MyGolfSpy: the most repeatable GI iron by raw shot pattern", "29.5° 7-iron per Haywood's spec table", "Built to order, ships within 3 weeks"],
     ["MyGolfSpy: distance is below the field average", "Haywood's return policy: stock sets 30 days with a 10% restocking fee; custom builds are final sale"],
     "Golfers who want consistency more than distance", ko=False) + \
"<h2>5. A buying guide for senior golfers</h2>" + \
TN(["If you...", "Try", "Why"], [
 ["slice and launch it low", "COBRA KING MAX", "Offset and higher lofts; most forgiving SGI"],
 ["can barely get it airborne", "Tour Edge Hot Launch Max D", "Ironwoods in the 4–6; most consistent SGI carry"],
 ["care most about direction", "Srixon ZXiR HL", "Smallest shot area"],
 ["prefer a traditional look", "Srixon ZXiR", "Most forgiving GI iron"],
 ["are on a budget", "Takomo 101 MKII, Tour Edge Hot Launch Max D", "Lowest checked prices"]]) + \
B.check([
 "<b>Start with the shaft:</b> for slower swings, a lighter graphite shaft helps launch. New heads on heavy steel shafts lose much of the benefit.",
 "<b>Drop the long irons:</b> if the 5 and 6 are hard to hit, consider hybrids. See our <a href='/blog/senior-hybrids-2026'>senior hybrids comparison</a> and <a href='/blog/senior-7-wood-9-wood'>7-wood and 9-wood guide</a>.",
 "<b>Check the loft:</b> a '7-iron' isn't the same loft across brands (e.g. 29.5° for the Haywood SV.2, 32° for the Tour Edge Max D). Don't compare distance numbers alone.",
 "<b>Test with a 7-iron:</b> hit several shots and compare your shortest and longest carry. The iron with the smallest gap is the forgiving one for you."]) + \
"<h3>Check prices on irons in this guide</h3>" + B.picks([
 ("Slice & forgiveness", "COBRA KING MAX Irons", "Most forgiving SGI, 9.3."),
 ("Easy launch", "Tour Edge Hot Launch Max D Irons", "Ironwood set, lower price."),
 ("Tight pattern", "Srixon ZXiR HL Irons", "Smallest shot area."),
 ("Top GI", "Srixon ZXiR Irons", "9.2 GI forgiveness.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price. Plenty of used 2026 models are available too, so compare before you buy.</p>"

P_ = dict(file="blog-forgiving-irons-seniors-2026.html", bg="firons", calc="iron", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="시니어 · 아이언", cat_en="Seniors & irons",
 title_ko="빗맞아도 덜 손해 보는 아이언: 2026 관용성 테스트 상위 6종 (시니어·초중급)",
 title_en="Most forgiving irons of 2026 for seniors: the top six from the test data",
 desc_ko="MyGolfSpy 2026 아이언 관용성 데이터: COBRA KING MAX, Tour Edge Hot Launch Max D, Srixon ZXiR·ZXiR HL, Takomo 101 MKII, Haywood SV.2 비교와 출처를 단 미국 가격.",
 desc_en="MyGolfSpy's 2026 iron forgiveness data: COBRA KING MAX, Tour Edge Hot Launch Max D, Srixon ZXiR and ZXiR HL, Takomo 101 MKII and Haywood SV.2 compared, with sourced US prices.",
 sub_ko="7번 거리가 들쭉날쭉하고 공이 잘 안 뜬다면, 관용성 데이터로 시니어에게 맞는 아이언을 골랐습니다.",
 sub_en="If your 7-iron distances vary and the ball won't climb, here's what the forgiveness data says, model by model.",
 cta_ko=("내 스윙에 맞는 아이언 찾기","7번 아이언 거리와 미스 방향을 넣으면 헤드 종류·샤프트·모델을 추천합니다.","아이언 계산기 열기"),
 cta_en=("Find the irons that fit your swing","Enter your 7-iron distance and usual miss for head type, shaft and model picks.","Open the iron calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("MyGolfSpy — If You Miss The Center, Start Here: Most Forgiving Irons of 2026","https://mygolfspy.com/news-opinion/best-irons-for-forgiveness-what-the-2026-data-shows/"),
  ("MyGolfSpy — The 5 Smartest Iron Buys Of 2026","https://mygolfspy.com/news-opinion/the-5-smartest-iron-buys-of-2026/"),
  ("MyGolfSpy — If I Were A Beginner, These Are Three Iron Sets I'd Be Looking At In 2026","https://mygolfspy.com/news-opinion/if-i-were-a-beginner-these-are-three-iron-sets-id-be-looking-at-in-2026/"),
  ("MyGolfSpy — These Three New Iron Sets Show Takomo Is Growing Up","https://mygolfspy.com/news-opinion/these-three-new-irons-sets-show-takomo-is-growing-up/"),
  ("MyGolfSpy — Haywood SV.2 review","https://mygolfspy.com/reviews/game-improvement-irons/haywood-sv-2/"),
  ("GOLF.com — Cobra King and King Max irons (2026)","https://golf.com/gear/irons/cobras-king-max-irons-2026-3d-printing"),
  ("GolfWRX — Srixon's 2nd-gen ZXi irons","https://golfwrx.com/786327/srixons-2nd-gen-zxi-irons-incorporate-latest-golf-manufacturing-technology-from-long-time-forging-stalwart/"),
  ("Tour Edge Hot Launch Max irons and wedges launch release (lofts)","https://www.firstcallgolf.com/industry-news/release/2026-02-26/tour-edge-hot-launch-max-irons-and-wedges-designed-to-help-golfers-break-through-to-better-ball-striking-and-short-game-confidence"),
  ("Golf Galaxy — Cobra 2026 KING MAX Irons (price checked 2026-12-03)",U["km"]),
  ("2nd Swing — Tour Edge 2026 Hot Launch Max D Iron Set (price checked 2026-12-03)",U["hl"]),
  ("2nd Swing — Srixon ZXiR HL Iron Set (price checked 2026-12-03)",U["zh"]),
  ("Golf Galaxy — Srixon ZXiR Irons (price checked 2026-12-03)",U["zr"]),
  ("Takomo — Iron 101 MKII (price checked 2026-12-03)",U["tk"]),
  ("Haywood Golf — SV.2 irons (specs) and return policy","https://www.haywoodgolf.com/products/sv-2-game-improvement-irons")])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
