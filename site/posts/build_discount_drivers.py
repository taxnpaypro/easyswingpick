import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["ddrv"] = "radial-gradient(120% 120% at 80% 0%,#2a4a6a 0%,#13283d 55%,#081420 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-17"

# ---- MyGolfSpy articles read on 2026-12-17
MG = dict(
 exp="https://mygolfspy.com/news-opinion/do-expensive-drivers-perform-better-what-42-drivers-tell-us-now-that-prices-have-dropped/",
 disc="https://mygolfspy.com/buyers-guide/which-discounted-golf-drivers-are-worth-it-what-our-2026-test-data-says/",
 low="https://mygolfspy.com/news-opinion/the-three-lowest-priced-drivers-in-the-2026-test-what-the-data-says-about-real-value/",
 fast="https://mygolfspy.com/news-opinion/if-every-driver-is-fast-now-what-are-you-paying-600-for/",
)
def M(ko=True, k="exp"): return B.src("MyGolfSpy", MG[k], ko, D)

# ---- price pages actually opened on 2026-12-17 (owner rule 2026-11-24: every price has its own source + check date)
U = dict(
 qd="https://www.golfgalaxy.com/p/taylormade-qi4d-driver-25taymgolfq4ddvrrxzpe/25taymgolfq4ddvrrxzpe",
 qm="https://www.callawaygolf.com/product/drivers-2026-quantum-max",
 pg="https://www.2ndswing.com/golf-clubs/drivers/ping-g440-max-driver/g440-max-dvr",
 zx="https://www.pgatoursuperstore.com/zxi-max-driver/2000000050439.html",
 te="https://touredge.com/products/exotics-max-driver",
 mg="https://www.macgregorgolf.com/drivers/macgregor-golf-tourney-max-driver",
)
LAB = {"qd": "Golf Galaxy", "qm": "Callaway", "pg": "2nd Swing", "zx": "PGA TOUR Superstore", "te": "Tour Edge", "mg": "MacGregor"}
OFF = {"qm", "te", "mg"}
def S(k, ko): return B.src(LAB[k] + (" 공식" if ko and k in OFF else ""), U[k], ko, D)
PRICE = {
 "qd": ("$649.99 (신품, 할인 표시 없음)", "$649.99 (new, no sale shown)"),
 "qm": ("$449.99 (정가 $649.99에서 할인 표시)", "$449.99 (marked down from $649.99)"),
 "pg": ("$447.00부터 (신품 주문 페이지)", "from $447.00 (new-club order page)"),
 "zx": ("$399.98 ($549.99에서 인하 표시)", "$399.98 (reduced from $549.99)"),
 "te": ("세일가 $399.99 (정가 $499.99, 확인 당시 품절)", "sale $399.99 (regular $499.99; sold out when checked)"),
 "mg": ("$249.99 (주문 제작, 조립 10~15 영업일)", "$249.99 (built to order, 10–15 working days)"),
}
NOP = ("확인한 판매처 가격 없음", "No retailer price verified")
def P(k, ko=True): return (PRICE[k][0 if ko else 1] + S(k, ko)) if k else NOP[0 if ko else 1]

MODELS = [  # name, price key, MGS overall / distance / forgiveness / accuracy (MyGolfSpy 2026 scorecard)
 ("TaylorMade Qi4D", "qd", "9.2", "9.3", "9.1", "9.2"),
 ("Callaway Quantum Max", "qm", "9.1", "<b>9.5</b>", "8.5", "9.2"),
 ("Tour Edge Exotics Max", "te", "8.9", "8.7", "9.2", "9.1"),
 ("PING G440 MAX", "pg", "8.8", "8.6", "8.6", "9.1"),
 ("Srixon ZXi Max", "zx", "8.5", "7.9", "<b>9.4</b>", "8.6"),
 ("Wilson DYNAPWR Max", None, "8.5", "8.6", "8.8", "8.2"),
 ("MacGregor Tourney Max", "mg", "8.4", "7.8", "8.7", "8.9"),
]
SLOW = {  # slow-swing (under 90 mph) notes from MyGolfSpy's discounted-driver article
 "PING G440 MAX": ("느린 스윙 8.9 · 모든 스피드에서 상위 10위", "8.9 under 90 mph; top 10 at every speed"),
 "Srixon ZXi Max": ("느린 스윙 구간 정확도 1위", "most accurate in the slow-speed results"),
 "Wilson DYNAPWR Max": ("느린 스윙 8.9", "8.9 under 90 mph"),
 "Tour Edge Exotics Max": ("90~105mph(중간 스피드)용으로 소개", "pitched at 90–105 mph swings"),
}

def data_table(ko):
    H = ["드라이버", "종합", "거리", "관용성", "정확도", "느린 스윙 참고"] if ko else ["Driver", "Overall", "Distance", "Forgiveness", "Accuracy", "Slow-swing note"]
    rows = [[f"<b>{n}</b>", o, d, f, a, SLOW.get(n, ("—", "—"))[0 if ko else 1]] for n, k, o, d, f, a in MODELS]
    note = ("※ 점수 출처: MyGolfSpy 2026 드라이버 테스트(42개 모델, 20,580샷) 점수표. 느린 스윙 참고는 MyGolfSpy의 할인 드라이버 분석 기사에서 가져왔고, 기사에 해당 내용이 없는 모델은 '—'로 두었습니다.") if ko else \
           ("Scores: MyGolfSpy's 2026 driver test scorecard (42 drivers, 20,580 shots). Slow-swing notes come from MyGolfSpy's discounted-driver analysis; '—' means that article didn't cover the model.")
    PH = ["드라이버", "미국 가격 (출처·확인일)"] if ko else ["Driver", "US price (source, check date)"]
    pr = [[f"<b>{n}</b>", P(k, ko)] for n, k, *_ in MODELS]
    pn = ("※ Wilson DYNAPWR Max는 오늘 열어 본 판매점 페이지에서 날짜가 확실한 가격을 확인하지 못해 가격을 적지 않았습니다. 2nd Swing은 '부터' 가격이라 샤프트·로프트 선택에 따라 달라질 수 있습니다.") if ko else \
         ("We couldn't confirm a dated retailer price for the Wilson DYNAPWR Max today, so none is listed. 2nd Swing shows a 'from' price that can change with shaft and loft choices.")
    return B.table(H, rows) + SM.format(note) + TN(PH, pr) + SM.format(pn)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("비싼 드라이버가 조금 낫긴 하다:")+"출시가가 높은 그룹 평균 8.73점, 낮은 그룹 8.41점. 하지만 그 차이는 크지 않습니다.",
 b("지금은 할인 모델이 상위권:")+"8.8점 이상 13개 중 10개가 이제 할인된 가격에 팔립니다. 할인 표시가 없는 건 Qi4D·Qi4D LS·LA GOLF뿐입니다.",
 b("느린 스윙 시니어라면:")+"PING G440 MAX(모든 스피드 상위 10위)와 Srixon ZXi Max(느린 스윙 정확도 1위)를 먼저 보세요."]) + \
"<p>연말 할인 시즌을 지나면서 2026년 드라이버 가격이 크게 내려갔습니다. 그러면 질문이 생깁니다. <b>정가 그대로인 최신 드라이버와, 할인된 같은 해 모델 사이에 성능 차이가 정말 있을까?</b> MyGolfSpy는 2026년 드라이버 테스트(42개 모델, 테스터 35명, 20,580샷) 데이터를 11월 가격과 다시 맞춰 보는 분석을 내놓았습니다." + M(True) + "</p>" + \
"<p>이 글에서는 그 데이터를 바탕으로 <b>비싼 드라이버와 할인 드라이버의 실제 점수 차이</b>, 시니어·느린 스윙 골퍼에게 맞는 모델, 그리고 오늘 판매점·제조사 페이지에서 직접 확인한 미국 가격(가격마다 출처·확인일 표시)을 정리했습니다.</p>" + \
"<h2>1. 데이터가 말하는 것: 가격과 점수의 관계</h2>" + \
B.check([
 "<b>출시가 기준 두 그룹:</b> 42개를 출시가 $600 이상 21개와 그 미만 21개로 나눴더니 평균 종합점수가 8.73 대 8.41이었습니다." + M(True),
 "<b>차이는 작다:</b> MyGolfSpy는 \"출시가가 $100 올라갈 때마다 점수는 약 0.1점 정도만 올랐다\"고 정리했습니다." + M(True),
 "<b>상위권 대부분이 할인 중:</b> 종합 8.8점 이상 13개 중 10개가 지금은 $500 미만입니다. 예외는 TaylorMade Qi4D, Qi4D LS, LA GOLF Driver 세 개입니다." + M(True),
 "<b>평균 가격 하락:</b> 42개 평균 출시가 $574가 기사 기준 시점에 $461로 내려갔고, 42개 중 26개가 출시 때보다 싸졌습니다." + M(True),
 "<b>항목별 1위도 할인 모델:</b> 거리 점수 1위는 Callaway Quantum Max(9.5), 관용성 1위는 Srixon ZXi Max(9.4)입니다." + M(True)]) + \
"<p>요약하면, 비싼 드라이버가 평균적으로 조금 낫긴 하지만 <b>그 차이보다 '내 스윙에 맞느냐'가 훨씬 큽니다</b>. MyGolfSpy도 \"스윙 스피드에 따라 가장 좋은 드라이버가 달라진다\"고 강조합니다. 8월 분석에서는 \"$600 드라이버가 $300 드라이버보다 자동으로 더 좋은 것은 아니다\"라고도 썼습니다." + M(True, "fast") + "</p>" + \
"<h2>2. 7개 드라이버 비교표 (점수·확인한 가격)</h2>" + \
"<p>정가 모델 1개(Qi4D)와 할인 중인 상위권·가성비 모델 6개를 골랐습니다. 아래 가격은 오늘(2026-12-17) 직접 연 페이지 기준이며, 각 가격 옆에 출처와 확인일을 적었습니다.</p>" + \
data_table(True) + \
"<h2>3. 모델별 장단점</h2>" + \
"<h3>정가 기준 모델</h3>" + \
card("TaylorMade", "Qi4D Driver", P("qd", True), "2026 테스트 종합 1위(9.2). 거리 9.3·관용성 9.1·정확도 9.2로 약점이 없습니다.",
     ["모든 항목 9점 이상", "Golf Galaxy에서 Senior 강도 샤프트 선택 가능", "로프트 9°·10.5° 선택"],
     ["종합 점수는 할인 중인 Quantum Max보다 0.1점 높을 뿐", "확인한 가격 중 가장 비쌈"],
     "가격보다 '종합 1위'라는 확신이 중요한 분") + \
"<h3>할인 중인 상위권 모델</h3>" + \
card("Callaway", "Quantum Max Driver", P("qm", True), "종합 9.1로 Qi4D와 0.1점 차이, 거리 점수 9.5는 42개 중 1위입니다.",
     ["MyGolfSpy 정확도 9.2", "Dick's 페이지 기준 Senior 강도 선택지", "공식몰 확인 당시 재고 있음"],
     ["관용성 8.5로 이 표에서 낮은 편", "슬라이스가 심하면 드로우형(Max D) 등 다른 버전도 비교 필요"],
     "거리를 되찾고 싶은데 정가는 부담스러운 분") + \
card("PING", "G440 MAX Driver", P("pg", True), "MyGolfSpy에 따르면 할인 드라이버 중 유일하게 느린·중간·빠른 스윙 모두에서 상위 10위 안에 들었습니다(느린 스윙 8.9점).",
     ["MyGolfSpy: '내 스윙 스피드를 잘 모르는 골퍼에게 가장 잘 맞는 선택'", "정확도 9.1", "2nd Swing 기본 샤프트에 SR(시니어) 강도 표시"],
     ["거리 8.6으로 최상위는 아님", "커스텀 주문은 2~3주 이상 걸린다고 2nd Swing 표시"],
     "스윙 스피드를 모르거나, 무난하게 실패 없는 선택을 원하는 시니어") + \
card("Tour Edge", "Exotics Max Driver", P("te", True), "출시가 $600 미만 모델 중 유일하게 8.8점 이상(8.9)을 받은 드라이버입니다." + M(True),
     ["관용성 9.2·정확도 9.1", "공식몰 기준 A-Flex(시니어) 샤프트 선택 가능", "MyGolfSpy 2026 올해의 회사로 Tour Edge 선정"],
     ["확인 당시 공식몰 전 옵션 품절", "MyGolfSpy는 중간 스피드(90~105mph)용으로 소개, 거리가 약점"],
     "관용성을 원하고, 재고가 있는 판매처를 찾을 수 있는 분") + \
"<h3>느린 스윙·가성비 모델</h3>" + \
card("Srixon", "ZXi Max Driver", P("zx", True), "관용성 9.4로 42개 중 1위. 느린 스윙 구간에서 가장 정확한 드라이버였습니다.",
     ["MyGolfSpy: '90mph 미만이고 페어웨이를 더 지키고 싶다면 이 드라이버'", "드로우 바이어스 테스트에서 페어웨이 88.5%", "A 강도 샤프트 선택지"],
     ["거리 7.9로 이 표에서 낮은 편", "MyGolfSpy: 느린 스윙에서 거리는 중간 수준"],
     "슬라이스·OB가 가장 큰 고민인 분") + \
card("Wilson", "DYNAPWR Max Driver", P(None, True), "MyGolfSpy 할인 드라이버 분석에서 느린 스윙 8.9점을 받았습니다.",
     ["느린 스윙 점수가 G440 MAX와 같은 8.9", "관용성 8.8"],
     ["MyGolfSpy: 빠른 스윙에서는 정확도 7.7로 떨어짐", "오늘 날짜가 확실한 판매처 가격을 확인하지 못함"],
     "가격을 직접 비교해 볼 의향이 있는 느린 스윙 골퍼") + \
card("MacGregor", "Tourney Max Driver", P("mg", True), "이 표에서 가장 싼 드라이버. 종합 8.4, 정확도 8.9입니다.",
     ["MyGolfSpy: '가격 대비 관용성 수치가 강하다'", "공식몰에서 Senior/Ladies 강도와 길이(43~46인치) 선택", "헤드 무게 202g, 로프트 9°·10.5°"],
     ["거리 7.8로 이 표에서 가장 낮음", "12° 로프트 없음, 주문 제작이라 배송까지 시간이 걸림"],
     "예산이 가장 중요하고 거리보다 방향을 원하는 분") + \
"<h2>4. 시니어 골퍼를 위한 선택 가이드</h2>" + \
TN(["이런 분이라면", "먼저 볼 모델", "이유"], [
 ["스윙 스피드를 모른다", "PING G440 MAX", "모든 스피드 구간 상위 10위"],
 ["슬라이스·OB가 걱정", "Srixon ZXi Max", "관용성 1위, 느린 스윙 정확도 1위"],
 ["줄어든 거리가 아쉽다", "Callaway Quantum Max", "거리 점수 1위"],
 ["예산이 가장 중요", "MacGregor Tourney Max", "확인한 가격 중 가장 낮음"],
 ["무조건 종합 1위", "TaylorMade Qi4D", "종합 9.2, 단 정가"]]) + \
B.check([
 "<b>스윙 스피드부터:</b> 드라이버 거리가 200야드 안팎이라면 느린 스윙 구간일 가능성이 큽니다. <a href='/blog/slow-swing-drivers-2026'>스윙스피드 90마일 이하 드라이버 가이드</a>에서 구간별 결과를 함께 보세요.",
 "<b>샤프트 강도 확인:</b> 위 모델 대부분이 시니어(A·SR·Senior) 강도를 고를 수 있습니다. 할인 매물은 남은 재고가 스티프(S) 위주일 수 있으니 강도를 꼭 확인하세요.",
 "<b>로프트는 넉넉하게:</b> 느린 스윙은 공을 띄우는 것이 거리입니다. 10.5° 이상을 기본으로 생각하세요.",
 "<b>할인 = 지난 모델:</b> 할인 모델은 성능이 떨어져서가 아니라 판매 주기 때문에 가격이 내려갑니다. 데이터로 보면 상위권 성능은 그대로입니다.",
 "<b>중고도 비교:</b> 2026 모델은 중고 매물도 늘고 있습니다. 같은 모델이라면 상태 등급과 샤프트를 확인하고 비교해 보세요."]) + \
"<h3>이 글에서 다룬 드라이버 가격 보기</h3>" + B.picks([
 ("거리 1위", "Callaway Quantum Max Driver", "종합 9.1, 거리 9.5."),
 ("무난한 시니어 선택", "PING G440 MAX Driver", "모든 스피드 상위 10위."),
 ("관용성 1위", "Srixon ZXi Max Driver", "느린 스윙 정확도 1위."),
 ("가성비 관용성", "Tour Edge Exotics Max Driver", "관용성 9.2.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 점수는 MyGolfSpy 테스터 평균이며, 내 스윙에서의 결과는 다를 수 있습니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("Pricier drivers are slightly better:")+"the higher-launch-price half averaged 8.73, the rest 8.41. The gap is small.",
 b("Discounted drivers now dominate the top:")+"10 of the 13 drivers scoring 8.8 or higher now sell below launch price. Only the Qi4D, Qi4D LS and LA GOLF Driver haven't dropped.",
 b("Slower swing?")+"Start with the PING G440 MAX (top 10 at every speed) and the Srixon ZXi Max (most accurate at slow speeds)."]) + \
"<p>After the holiday sales, 2026 driver prices have come down a lot. That raises a fair question: <b>is a full-price new driver really better than a discounted model from the same year?</b> MyGolfSpy matched its 2026 driver test data (42 drivers, 35 testers, 20,580 shots) against November prices to find out." + M(False) + "</p>" + \
"<p>This guide uses that data to show <b>how big the score gap between expensive and discounted drivers really is</b>, which models suit senior and slower-swinging golfers, and the US prices we checked today on retailer and maker pages, each with its own source and check date.</p>" + \
"<h2>1. What the data says about price and performance</h2>" + \
B.check([
 "<b>Two launch-price groups:</b> split 21/21 at a $600 launch price, the pricier group averaged 8.73 overall and the rest 8.41." + M(False),
 "<b>The gap is small:</b> in MyGolfSpy's words, \"each extra $100 in launch price went with only about a tenth of a point.\"" + M(False),
 "<b>Most top drivers are discounted:</b> of the 13 drivers at 8.8 or higher, 10 now cost under $500. The exceptions are the TaylorMade Qi4D, Qi4D LS and LA GOLF Driver." + M(False),
 "<b>Prices fell across the field:</b> the average launch price of $574 had dropped to $461 when the article was written, and 26 of the 42 were cheaper than at launch." + M(False),
 "<b>Category leaders are discounted too:</b> the Callaway Quantum Max had the top distance score (9.5); the Srixon ZXi Max the top forgiveness score (9.4)." + M(False)]) + \
"<p>In short, pricier drivers do score a little better on average, but <b>fit matters far more than that gap</b>. MyGolfSpy stresses that \"swing speed can change which golf driver is best for your game,\" and in August wrote that \"a $600 driver isn't automatically better than a $300 driver.\"" + M(False, "fast") + "</p>" + \
"<h2>2. Seven drivers compared (scores and checked prices)</h2>" + \
"<p>We picked one full-price model (Qi4D) and six discounted top-scorers and value picks. Prices below are from pages we opened today (2026-12-17), each with its source and check date.</p>" + \
data_table(False) + \
"<h2>3. Pros and cons, model by model</h2>" + \
"<h3>The full-price benchmark</h3>" + \
card("TaylorMade", "Qi4D Driver", P("qd", False), "Top overall score in the 2026 test (9.2): 9.3 distance, 9.1 forgiveness, 9.2 accuracy. No weak spot.",
     ["9.0+ in every category", "Senior flex offered at Golf Galaxy", "9° and 10.5° lofts"],
     ["Only 0.1 ahead of the discounted Quantum Max overall", "Highest price we checked"],
     "golfers who want the overall winner and don't mind paying for it", ko=False) + \
"<h3>Discounted top-scorers</h3>" + \
card("Callaway", "Quantum Max Driver", P("qm", False), "9.1 overall, 0.1 behind the Qi4D, and the test's best distance score (9.5).",
     ["9.2 accuracy per MyGolfSpy", "Senior flex offered on Dick's page", "In stock on Callaway's site when checked"],
     ["8.5 forgiveness, lower than most in this table", "If you slice hard, also compare the draw-biased Max D"],
     "golfers who want lost distance back without paying launch price", ko=False) + \
card("PING", "G440 MAX Driver", P("pg", False), "Per MyGolfSpy, the only discounted driver in the top 10 at slow, mid and high swing speeds (8.9 under 90 mph).",
     ["MyGolfSpy: \"best fit for golfers who aren't sure where they land on swing speed\"", "9.1 accuracy", "SR (senior) flex listed for the stock shaft at 2nd Swing"],
     ["8.6 distance, not the longest", "2nd Swing says custom builds take at least 2–3 weeks"],
     "seniors who don't know their swing speed or want a safe, proven choice", ko=False) + \
card("Tour Edge", "Exotics Max Driver", P("te", False), "The only driver that launched under $600 and still scored 8.8 or higher (8.9)." + M(False),
     ["9.2 forgiveness, 9.1 accuracy", "A-Flex (senior) shaft option on Tour Edge's site", "MyGolfSpy named Tour Edge its 2026 Company of the Year"],
     ["Every option sold out on Tour Edge's site when checked", "MyGolfSpy pitched it at 90–105 mph swings; distance is the weak spot"],
     "golfers who want forgiveness and can find one in stock", ko=False) + \
"<h3>Slow-swing and value picks</h3>" + \
card("Srixon", "ZXi Max Driver", P("zx", False), "9.4 forgiveness, the best of all 42, and the most accurate driver in the slow-speed results.",
     ["MyGolfSpy: \"If you swing under 90 mph and want to find more fairways, this is the driver to look at.\"", "88.5% fairways in draw-bias testing", "A-flex shaft option"],
     ["7.9 distance, among the lowest here", "MyGolfSpy: distance was middle of the pack for slower swingers"],
     "golfers whose biggest problem is a slice or lost balls", ko=False) + \
card("Wilson", "DYNAPWR Max Driver", P(None, False), "Scored 8.9 for slow swings in MyGolfSpy's discounted-driver analysis.",
     ["Same 8.9 slow-swing score as the G440 MAX", "8.8 forgiveness"],
     ["MyGolfSpy: accuracy drops to 7.7 at high speed", "We couldn't confirm a dated retailer price today"],
     "slower swingers willing to shop around for a price", ko=False) + \
card("MacGregor", "Tourney Max Driver", P("mg", False), "The cheapest driver in this table: 8.4 overall, 8.9 accuracy.",
     ["MyGolfSpy: \"strong forgiveness numbers relative to its price\"", "Senior/Ladies flex and 43–46\" lengths on MacGregor's site", "202 g head; 9° and 10.5° lofts"],
     ["7.8 distance, the lowest here", "No 12° loft; built to order, so it takes time to ship"],
     "budget-first golfers who value direction over distance", ko=False) + \
"<h2>4. A buying guide for senior golfers</h2>" + \
TN(["If you...", "Look first at", "Why"], [
 ["don't know your swing speed", "PING G440 MAX", "top 10 at every speed"],
 ["worry about slices and lost balls", "Srixon ZXi Max", "No. 1 forgiveness; most accurate at slow speed"],
 ["miss the distance you used to have", "Callaway Quantum Max", "No. 1 distance score"],
 ["are on a tight budget", "MacGregor Tourney Max", "lowest price we checked"],
 ["want the overall winner, period", "TaylorMade Qi4D", "9.2 overall, at full price"]]) + \
B.check([
 "<b>Know your speed first:</b> if your drives go about 200 yards, you're probably in the slow-swing group. See our <a href='/blog/slow-swing-drivers-2026'>guide to drivers for swing speeds under 90 mph</a> for the speed-by-speed results.",
 "<b>Check the shaft flex:</b> most models above offer a senior (A, SR or Senior) flex. Discounted stock can be mostly stiff, so confirm the flex before you buy.",
 "<b>Don't skimp on loft:</b> for a slower swing, launch is distance. Think 10.5° or more as a starting point.",
 "<b>Discounted = last model, not worse:</b> prices drop because of the sales cycle, not performance. The test data shows top-tier results either way.",
 "<b>Compare used too:</b> more 2026 drivers are showing up used. For the same model, check the condition grade and shaft before comparing prices."]) + \
"<h3>See prices for the drivers in this guide</h3>" + B.picks([
 ("Longest", "Callaway Quantum Max Driver", "9.1 overall, 9.5 distance."),
 ("Safe senior pick", "PING G440 MAX Driver", "Top 10 at every speed."),
 ("Most forgiving", "Srixon ZXi Max Driver", "Most accurate at slow speed."),
 ("Value forgiveness", "Tour Edge Exotics Max Driver", "9.2 forgiveness.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and change over time, including after the check date shown beside each one. Scores are MyGolfSpy tester averages; your own results will differ.</p>"

P_ = dict(file="blog-discounted-drivers-2026.html", bg="ddrv", calc="driver", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="시니어 · 드라이버", cat_en="Seniors & drivers",
 title_ko="비싼 드라이버가 정말 더 좋을까? 2026 테스트 42종으로 본 할인 드라이버 고르는 법",
 title_en="Do expensive drivers perform better? What 42 tested drivers show now that prices dropped",
 desc_ko="MyGolfSpy 2026 드라이버 42종 데이터로 본 정가 vs 할인 드라이버: Qi4D, Quantum Max, G440 MAX, Exotics Max, ZXi Max, DYNAPWR Max, Tourney Max 비교와 출처를 단 미국 가격.",
 desc_en="MyGolfSpy's 42-driver 2026 data on full-price vs discounted drivers: Qi4D, Quantum Max, G440 MAX, Exotics Max, ZXi Max, DYNAPWR Max and Tourney Max compared, with sourced US prices.",
 sub_ko="정가 드라이버와 할인 드라이버의 점수 차이는 생각보다 작습니다. 시니어에게 맞는 할인 모델을 데이터로 골랐습니다.",
 sub_en="The score gap between full-price and discounted drivers is smaller than you'd think. Here are the discounted picks that suit seniors.",
 cta_ko=("내 스윙에 맞는 드라이버 찾기","드라이버 거리와 미스 방향을 넣으면 헤드·로프트·샤프트·모델을 추천합니다.","드라이버 계산기 열기"),
 cta_en=("Find the driver that fits your swing","Enter your driver distance and usual miss for head, loft, shaft and model picks.","Open the driver calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("MyGolfSpy — Do Expensive Drivers Perform Better? What 42 Drivers Tell Us Now That Prices Have Dropped (2026-11-12)", MG["exp"]),
  ("MyGolfSpy — Which Discounted Golf Drivers Are Worth It? What Our 2026 Test Data Says (2026-10-23)", MG["disc"]),
  ("MyGolfSpy — The Three Lowest-Priced Drivers In The 2026 Test (2026-03-19)", MG["low"]),
  ("MyGolfSpy — If Every Driver Is Fast Now, What Are You Paying $600 For? (2026-08-27)", MG["fast"]),
  ("MyGolfSpy — The 10 Biggest Golf Equipment Surprises Of 2026 (2026-12-08)", "https://mygolfspy.com/news-opinion/the-10-biggest-golf-equipment-surprises-of-2026/"),
  ("Golf Galaxy — TaylorMade Qi4D Driver (price checked 2026-12-17)", U["qd"]),
  ("Callaway — Quantum Max Driver (price checked 2026-12-17)", U["qm"]),
  ("2nd Swing — PING G440 MAX Driver (price checked 2026-12-17)", U["pg"]),
  ("PGA TOUR Superstore — Srixon ZXi Max Driver (price checked 2026-12-17)", U["zx"]),
  ("Tour Edge — Exotics Max Driver (price and stock checked 2026-12-17)", U["te"]),
  ("MacGregor Golf — Tourney Max Driver (price and specs checked 2026-12-17)", U["mg"]),
  ("Dick's Sporting Goods — Callaway Quantum Max Driver (flex options)", "https://www.dickssportinggoods.com/p/callaway-quantum-max-driver-25calmgolfqntmmxdvnbi/25calmgolfqntmmxdvnbi")])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
