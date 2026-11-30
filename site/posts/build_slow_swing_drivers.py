import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["slow"] = "radial-gradient(120% 120% at 80% 0%,#24486a 0%,#12263b 55%,#08121e 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-11-30"

# ---- price pages actually opened on 2026-11-30 (owner rule 2026-11-24: every price has its own source + check date)
U = dict(
 zx="https://www.pgatoursuperstore.com/zxi-max-driver/2000000050439.html",
 px="https://www.pxg.com/products/lightning-drivers",
 gm="https://www.pgatoursuperstore.com/g440-max-driver/2000000047630.html",
 gt="https://www.pgatoursuperstore.com/gt1-driver/2000000050727.html",
 sf="https://www.pgatoursuperstore.com/g440-sft-driver/2000000047697.html",
 te="https://www.2ndswing.com/golf-clubs/drivers/tour-edge-2026-exotics-max-driver",
 qm="https://www.callawaygolf.com/golf-clubs/drivers/drivers-2026-quantum-max.html",
)
LAB = {"zx": "PGA TOUR Superstore", "px": "PXG", "gm": "PGA TOUR Superstore", "gt": "PGA TOUR Superstore",
       "sf": "PGA TOUR Superstore", "te": "2nd Swing", "qm": "Callaway"}
def S(k, ko): return B.src(LAB[k] + (" 공식" if ko and k in ("px", "qm") else ""), U[k], ko, D)
PRICE = {
 "zx": ("$399.98 할인가(정가 $549.99)", "$399.98 sale (reg. $549.99)"),
 "px": ("Lightning 드라이버 $449.00부터", "Lightning drivers from $449.00"),
 "gm": ("$448.98~$804.98(샤프트 옵션별)", "$448.98–$804.98 (by shaft option)"),
 "gt": ("$649.99", "$649.99"),
 "sf": ("$448.98 할인가(정가 $619.99)", "$448.98 sale (reg. $619.99)"),
 "te": ("새 제품 $399.99부터", "new from $399.99"),
 "qm": ("$449.99 할인가(정가 $649.99)", "$449.99 sale (reg. $649.99)"),
}
NOP = ("판매처 가격 미확인", "retail price not verified")
def P(k, ko=True): return (PRICE[k][0 if ko else 1] + S(k, ko)) if k else NOP[0 if ko else 1]

def slow_table(ko):
    H = ["모델", "MGS 종합", "거리", "정확도", "관용성", "캐리", "총거리"] if ko else \
        ["Model", "MGS total", "Distance", "Accuracy", "Forgiveness", "Carry", "Total"]
    rows = [
     ["<b>LA GOLF Driver</b>", "9.4 (1위)" if ko else "9.4 (#1)", "9.1", "9.6", "9.5", "185.5yd", "201.3yd"],
     ["<b>Srixon ZXi Max</b>", "9.1", "8.5", "<b>9.8</b>", "9.2", "183.1yd", "197.4yd"],
     ["<b>PXG Lightning Max Lite</b>", "9.1", "8.8", "9.4", "9.1", "183.6yd", "199.6yd"],
     ["<b>PING G440 MAX</b>", "8.9", "8.4", "9.4", "9.1", "183.8yd", "195.3yd"],
     ["<b>Titleist GT1</b>", "8.8", "8.6", "8.5", "<b>9.8</b>", "185.1yd", "196.5yd"],
     ["<b>PING G440 SFT</b>", "8.7", "8.2", "8.7", "9.6", "183.2yd", "194.3yd"],
     ["<b>Tour Edge Exotics Max</b>", "8.7", "9.0", "8.1", "9.2", "186.0yd", "199.5yd"],
     ["<b>Callaway Quantum Max</b>", "8.5", "8.5", "8.7", "8.4", "181.0yd", "199.4yd"],
    ]
    note = ("※ 점수·거리: MyGolfSpy Best Drivers of 2026 for Slow Swing Speeds(드라이버 스윙스피드 90mph 미만 구간, 42개 드라이버, 테스터 35명, GC Quad 측정). "
            "점수는 10점 만점이며 거리 40%·정확도 35%·관용성 25%로 계산합니다. 거리는 소수 첫째 자리로 반올림했습니다. "
            "PXG 가격은 Lightning 드라이버 4종 공통의 '시작가' 표기입니다. LA GOLF는 확인한 판매처 페이지가 없어 가격을 적지 않았습니다.") if ko else \
           ("Scores and distances: MyGolfSpy Best Drivers of 2026 for Slow Swing Speeds (driver swing speed under 90 mph; 42 drivers, 35 testers, GC Quad). "
            "Scores are out of 10, weighted 40% distance, 35% accuracy, 25% forgiveness. Distances rounded to one decimal. "
            "The PXG price is the 'starting at' price shared by its four Lightning drivers. We found no retailer page for the LA GOLF Driver, so no price is listed.")
    PH = ["모델", "미국 가격 (출처·확인일)"] if ko else ["Model", "US price (source, check date)"]
    pr = [[f"<b>{n}</b>", P(k, ko)] for n, k in [("LA GOLF Driver", None), ("Srixon ZXi Max", "zx"), ("PXG Lightning Max Lite", "px"), ("PING G440 MAX", "gm"),
          ("Titleist GT1", "gt"), ("PING G440 SFT", "sf"), ("Tour Edge Exotics Max", "te"), ("Callaway Quantum Max", "qm")]]
    return B.table(H, rows) + SM.format(note) + TN(PH, pr)

def shift_table(ko):
    H = ["모델", "90~105mph 점수", "90mph 미만 점수", "변화"] if ko else ["Model", "90–105 mph score", "Under 90 mph score", "Change"]
    up, dn = ("▲ 올라감", "▼ 내려감") if ko else ("▲ up", "▼ down")
    rows = [
     ["TaylorMade Qi4D", "9.3 (" + ("공동 1위" if ko else "tied #1") + ")", "8.8", dn],
     ["Callaway Quantum Max", "9.2", "8.5", dn],
     ["Tour Edge Exotics Max", "9.3", "8.7", dn],
     ["PING G440 MAX", "9.2", "8.9", dn],
     ["LA GOLF Driver", "8.4", "9.4 (" + ("1위" if ko else "#1") + ")", up],
     ["Srixon ZXi", "8.6", "9.2", up],
     ["Srixon ZXi Max", "8.0", "9.1", up],
     ["Titleist GT1", "8.2", "8.8", up],
    ]
    return TN(H, rows) + SM.format("※ 출처: MyGolfSpy 2026 드라이버 테스트의 Mid Swing Speeds(90~105mph)·Slow Swing Speeds(90mph 미만) 결과표." if ko else
                                  "Source: MyGolfSpy 2026 driver test results tables for Mid (90–105 mph) and Slow (under 90 mph) swing speeds.")

def play_table(ko):
    H = ["모델 (90mph 미만)", "플레이 가능 샷", "똑바른 샷", "OB·해저드 비율"] if ko else ["Model (under 90 mph)", "Playable shots", "Straight shots", "Penalty rate"]
    return TN(H, [
     ["Srixon ZXi Max", "99.2%", "64.8%", "0.00%"],
     ["PXG Lightning Max Lite", "98.5%", "62.0%", "0.78%"],
     ["COBRA OPTM Max-K", "98.4%", "54.0%", "0.00%"],
     ["Tour Edge Exotics LS", "97.7%", "58.3%", "0.00%"],
     ["PING G440 K", "97.6%", "53.5%", "0.00%"]]) + \
     SM.format("※ 출처: MyGolfSpy, \"Which 2026 Drivers Keep The Ball In Play At Every Swing Speed\"." if ko else
               "Source: MyGolfSpy, \"Which 2026 Drivers Keep The Ball In Play At Every Swing Speed.\"")

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("핵심:")+"드라이버 스윙스피드 90mph 미만 구간에서는 1위가 바뀝니다. 90~105mph 공동 1위였던 TaylorMade Qi4D는 8.8점, 1위는 LA GOLF Driver(9.4)였습니다.",
 b("가장 곧은 드라이버:")+"Srixon ZXi Max — 정확도 9.8, 플레이 가능 샷 99.2%. 대신 거리는 평범합니다.",
 b("슬라이스·관용성:")+"슬라이스가 고민이면 PING G440 SFT, 빗맞아도 덜 손해 보려면 Titleist GT1(관용성 9.8)."]) + \
"<p>드라이버 리뷰에서 '올해의 1위'를 보면 대부분 <b>스윙이 꽤 빠른 골퍼</b> 기준입니다. 그런데 나이가 들면서 드라이버 스윙스피드가 80mph대로 내려온 시니어 골퍼에게도 그 1위가 정답일까요? MyGolfSpy의 2026 드라이버 테스트 데이터를 보면 답은 <b>'꼭 그렇지는 않다'</b>입니다.</p>" + \
"<p>MyGolfSpy는 올해 드라이버 42개를 테스터 35명이 2만 580번 쳐서 비교했고, 결과를 스윙스피드 구간별로 나눠 공개했습니다. 최근 '모든 스윙스피드에서 공을 페어웨이에 두는 드라이버', '가장 정확한 드라이버 10종' 같은 후속 분석이 이어지며 다시 화제가 됐습니다. 이 글에서는 그중 <b>90mph 미만(느린 스윙) 구간</b> 결과를 중심으로, 시니어 골퍼가 드라이버를 고를 때 무엇을 봐야 하는지와 모델별 장단점, 직접 확인한 미국 가격을 정리했습니다.</p>" + \
"<h2>1. 내 스윙스피드가 90mph 미만일까?</h2>" + \
"<p>MyGolfSpy는 드라이버 스윙스피드 90mph 미만을 '느린 스윙', 90~105mph를 '중간 스윙'으로 나눴습니다. 스윙스피드를 모른다면 드라이버 거리로 대략 가늠해 볼 수 있습니다. 이번 테스트의 90mph 미만 구간에서 드라이버 평균 <b>총거리는 대략 190~204야드</b>였습니다(모델별 평균). 평소 드라이버가 200야드 안팎이라면 이 구간 결과가 내 상황에 더 가깝다고 볼 수 있습니다. 정확한 판단은 연습장 론치 모니터나 피팅에서 확인하는 것이 가장 좋습니다.</p>" + \
B.check([
 "<b>점수 계산 방식:</b> MyGolfSpy 점수는 거리 40%, 정확도 35%, 관용성 25%입니다. 정확도는 '똑바른 샷'과 '플레이 가능한 샷' 비율, 관용성은 빗맞았을 때 캐리·볼 스피드가 얼마나 덜 줄어드는지와 흩어짐으로 계산합니다.",
 "<b>같은 볼·같은 장비:</b> 실내에서 Foresight GC Quad 론치 모니터와 Titleist Pro V1 공으로 측정했습니다.",
 "<b>숫자는 평균값:</b> 내 스윙에서 똑같이 나온다는 뜻은 아닙니다. 모델 간 차이를 보는 참고 자료로 쓰세요."]) + \
"<h2>2. 느린 스윙에서는 순위가 바뀐다</h2>" + \
"<p>가장 눈에 띄는 점은 <b>빠른 스윙에서 잘 나온 드라이버가 느린 스윙에서도 잘 나오지는 않는다</b>는 것입니다. 아래 표는 같은 모델이 두 구간에서 받은 종합 점수입니다.</p>" + \
shift_table(True) + \
"<p>90~105mph 구간 공동 1위 TaylorMade Qi4D, 거리 최고 점수의 Callaway Quantum Max는 느린 구간에서 점수가 내려갔습니다. 반대로 LA GOLF Driver, Srixon ZXi·ZXi Max, Titleist GT1은 느린 구간에서 점수가 크게 올랐습니다. 그러니 리뷰의 '종합 1위'만 보고 사기보다, <b>내 스윙스피드 구간의 결과</b>를 보는 것이 중요합니다.</p>" + \
"<h2>3. 90mph 미만 비교표 (점수·거리·확인한 가격)</h2>" + \
"<p>아래 가격은 오늘(2026-11-30) 판매점·제조사 페이지에서 직접 확인한 값이며, 각 가격 옆에 출처와 확인일을 적었습니다. 연말 할인 기간이라 가격이 자주 바뀌니 구매 전 다시 확인하세요.</p>" + \
slow_table(True) + \
"<h2>4. 페어웨이를 지키는 드라이버 (OB 걱정이 크다면)</h2>" + \
"<p>시니어 골퍼에게는 10야드 더 나가는 것보다 <b>OB 한 번 덜 내는 것</b>이 스코어에 더 도움이 될 때가 많습니다. MyGolfSpy가 '공을 플레이 가능한 곳에 두는 비율'로 정리한 90mph 미만 구간 상위 5개 모델은 다음과 같습니다.</p>" + \
play_table(True) + \
"<p>MyGolfSpy에 따르면 90mph 미만 구간에서는 42개 중 31개 드라이버가 OB·해저드 샷이 한 번도 없었습니다. 스윙이 느리면 공이 크게 휘어도 멀리 벗어나지 않기 때문입니다. 즉 느린 스윙에서는 '페어웨이를 지키는 능력' 차이가 빠른 스윙보다 작고, <b>거리와 관용성(빗맞아도 거리 유지)</b>이 상대적으로 더 중요해집니다.</p>" + \
"<h2>5. 모델별 장단점</h2>" + \
card("LA GOLF", "LA GOLF Driver", P(None), "MyGolfSpy 90mph 미만 구간 종합 1위(9.4). 이 구간 총거리도 최상위권(201.3야드)입니다.",
     ["거리 9.1·정확도 9.6·관용성 9.5로 세 항목 모두 상위권", "MyGolfSpy: 올해 '가장 좋은 기본(스톡) 세팅'이라는 평가", "느린 구간 캐리 185.5야드로 비교 모델 중 상위"],
     ["90~105mph 구간에서는 거리 점수 7.6으로 하위권", "확인한 판매처 가격이 없어 구매처 선택지가 적을 수 있음"],
     "스윙스피드가 확실히 90mph 미만이고, 거리와 방향을 모두 챙기고 싶은 분") + \
card("Srixon", "ZXi Max Driver", P("zx", True), "느린 구간 정확도 1위(9.8). 플레이 가능 샷 99.2%, 똑바른 샷 64.8%로 '페어웨이 지키기' 최고입니다.",
     ["정확도 9.8, OB·해저드 비율 0%", "관용성 9.2", "확인한 가격 중 가장 낮은 축(할인가)"],
     ["MyGolfSpy: '거리가 최우선이면 다른 드라이버를 고려하라'", "느린 구간 거리 점수 8.5로 평범"],
     "OB가 가장 큰 고민인 분, 방향이 거리보다 중요한 분") + \
card("PXG", "Lightning Max Lite Driver", P("px", True), "느린 구간 종합 9.1. 플레이 가능 샷 98.5%로 Srixon ZXi Max 다음입니다.",
     ["정확도 9.4·관용성 9.1", "PXG 기준 헤드 189g의 가벼운 모델(Max Lite)", "총거리 199.6야드로 상위권"],
     ["느린 구간 거리 점수 8.8로 1위 LA GOLF(9.1)보다 낮음", "PXG 페이지 가격은 4종 공통 시작가라 옵션에 따라 올라감"],
     "가벼운 드라이버가 편하고 방향도 중요한 분") + \
card("PING", "G440 MAX Driver", P("gm", True), "느린 구간 종합 8.9. 정확도 9.4·관용성 9.1로 고른 '무난한 선택'입니다.",
     ["두 구간(느린·중간) 모두 8.9~9.2점으로 안정적", "느린 구간 캐리 183.8야드", "가벼운 HL 버전도 판매 중"],
     ["느린 구간 거리 점수 8.4", "샤프트 옵션에 따라 가격 차이가 큼"],
     "스윙스피드가 90mph 언저리라 구간이 애매한 분") + \
card("Titleist", "GT1 Driver", P("gt", True), "느린 구간 관용성 1위(9.8). MyGolfSpy는 '느린 스윙 골퍼를 위해 설계된 드라이버'라고 설명합니다.",
     ["빗맞아도 거리·볼 스피드 손해가 가장 적음", "느린 구간 캐리 185.1야드", "90~105mph(8.2)보다 느린 구간(8.8)에서 점수가 높음"],
     ["정확도 8.5로 방향은 중간 수준", "확인한 가격 중 가장 비쌈"],
     "타점이 자주 흔들리는 분, 가볍고 쉬운 드라이버를 원하는 분") + \
card("PING", "G440 SFT Driver", P("sf", True), "드로우 바이어스(공이 덜 오른쪽으로 휘게 설계) 모델. 느린 구간 관용성 9.6.",
     ["MyGolfSpy: '슬라이스로 고생하는 골퍼에게 아주 좋은 기능'", "관용성 9.6", "현재 할인 중"],
     ["MyGolfSpy: 거리는 경쟁 모델보다 평균 이하(거리 8.2)", "훅이 나는 분에게는 맞지 않음"],
     "슬라이스가 가장 큰 고민인 분") + \
card("Tour Edge", "Exotics Max Driver", P("te", True), "90~105mph 구간 공동 1위급(9.3). 느린 구간에서도 8.7점이며 캐리는 186.0야드로 상위권입니다.",
     ["느린 구간 거리 9.0·관용성 9.2", "새 제품 가격이 비교 모델 중 낮은 편", "중간 스윙으로 올라가도 성적이 좋음"],
     ["느린 구간 정확도 8.1로 방향은 약점", "MyGolfSpy: 'Max' 모델이라 스핀이 많은 편"],
     "거리 손실이 가장 아쉬운 분, 예산을 아끼려는 분") + \
"<div class='note'><b>Callaway Quantum Max는?</b> 90~105mph 구간에서는 거리 점수 9.8로 '길고 정확한' 드라이버였지만, 90mph 미만 구간에서는 종합 8.5로 중간 정도였습니다. 현재 Callaway 공식몰 할인가는 " + P("qm", True) + "입니다. 스윙스피드가 90mph 이상이라면 여전히 좋은 후보입니다.</div>" + \
"<h2>6. 시니어 골퍼를 위한 선택 가이드</h2>" + \
TN(["이런 분이라면", "추천", "이유"], [
 ["OB가 가장 걱정이다", "Srixon ZXi Max", "느린 구간 정확도 1위, 플레이 가능 샷 99.2%"],
 ["슬라이스가 심하다", "PING G440 SFT", "드로우 바이어스, 관용성 9.6"],
 ["타점이 자주 흔들린다", "Titleist GT1", "느린 구간 관용성 1위(9.8)"],
 ["거리와 방향 둘 다", "LA GOLF Driver, PXG Lightning Max Lite", "느린 구간 종합 1위·공동 3위"],
 ["예산이 중요하다", "Srixon ZXi Max, Tour Edge Exotics Max", "확인한 가격 기준 가장 낮은 축"],
 ["스윙스피드가 90mph 근처", "PING G440 MAX", "두 구간 모두 고른 점수"]]) + \
B.check([
 "<b>로프트는 넉넉하게:</b> 느린 스윙에서는 공이 낮게 뜨기 쉽습니다. 9°보다 10.5° 이상을 먼저 시타해 보세요. 조절식 슬리브가 있다면 <a href='/blog/driver-adjust-guide'>슬리브·무게추 조절법</a>도 참고하세요.",
 "<b>길이:</b> MyGolfSpy는 46인치 샤프트가 거리는 늘려도 정확도는 떨어뜨리고 흩어짐을 키운다고 설명합니다. 무조건 긴 샤프트보다 맞히기 쉬운 길이가 낫습니다.",
 "<b>무게:</b> 가벼운 드라이버가 궁금하면 <a href='/blog/lightweight-drivers'>경량 드라이버 6종 비교</a>를 보세요.",
 "<b>훅이 나는 분은 주의:</b> SFT 같은 드로우 바이어스 모델은 슬라이스용입니다. 공이 왼쪽으로 많이 휘는 분은 피하세요."]) + \
"<h3>이 글에서 다룬 모델 가격 보기</h3>" + B.picks([
 ("가장 곧게", "Srixon ZXi Max Driver", "느린 스윙 정확도 1위."),
 ("슬라이스", "PING G440 SFT Driver", "드로우 바이어스, 관용성 9.6."),
 ("관용성", "Titleist GT1 Driver", "느린 스윙 관용성 1위."),
 ("가성비 거리", "Tour Edge Exotics Max Driver", "캐리 상위권, 낮은 가격.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 2026 모델은 중고 매물도 많으니 함께 비교해 보세요.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("The big finding:")+"under 90 mph of driver swing speed, the winner changes. The TaylorMade Qi4D, tied #1 at 90–105 mph, scored 8.8; the LA GOLF Driver led at 9.4.",
 b("Straightest:")+"Srixon ZXi Max — 9.8 accuracy and 99.2% playable shots, though distance is only average.",
 b("Slice and forgiveness:")+"fight a slice? PING G440 SFT. Want mishits to cost less? Titleist GT1 (9.8 forgiveness)."]) + \
"<p>When a review crowns the driver of the year, the result usually reflects <b>fairly fast swings</b>. But if your driver speed has drifted into the 80s, is that winner still the right club for you? MyGolfSpy's 2026 driver test data says <b>not necessarily</b>.</p>" + \
"<p>This year MyGolfSpy had 35 testers hit 42 drivers, 20,580 shots in all, and published the results by swing speed. Follow-up pieces on which drivers keep the ball in play at every speed and the ten most accurate drivers have put the data back in the spotlight. This guide focuses on the <b>under-90 mph (slow swing) results</b>: what seniors should look for in a driver, the pros and cons of each model, and US prices we checked ourselves.</p>" + \
"<h2>1. Is your swing under 90 mph?</h2>" + \
"<p>MyGolfSpy calls a driver swing speed under 90 mph 'slow' and 90–105 mph 'mid'. If you don't know your speed, your driver distance is a rough guide: in the under-90 group, average <b>total driver distance was roughly 190–204 yards</b> (per-model averages). If your drives usually go about 200 yards, these results are likely closer to your game. A launch monitor at the range or a fitting will tell you for sure.</p>" + \
B.check([
 "<b>How the score works:</b> MyGolfSpy weights distance 40%, accuracy 35% and forgiveness 25%. Accuracy uses straight-shot and playable-shot rates; forgiveness looks at how much carry and ball speed drop on mishits, plus dispersion.",
 "<b>Same ball, same gear:</b> measured indoors with a Foresight GC Quad and Titleist Pro V1 balls.",
 "<b>These are averages:</b> your own numbers will differ. Use them to compare models, not as a promise."]) + \
"<h2>2. The rankings change at slower speeds</h2>" + \
"<p>The standout finding: <b>a driver that excels for faster swings doesn't automatically excel for slower ones.</b> Here's the same model's overall score in both groups.</p>" + \
shift_table(False) + \
"<p>The TaylorMade Qi4D (tied #1 at 90–105 mph) and the Callaway Quantum Max (the top distance score in that group) both scored lower under 90 mph. Meanwhile the LA GOLF Driver, Srixon ZXi and ZXi Max, and Titleist GT1 all jumped. So rather than buying the overall winner, <b>look at the results for your own speed group.</b></p>" + \
"<h2>3. Under-90 mph comparison (scores, distance, checked prices)</h2>" + \
"<p>Each price below was checked today (2026-11-30) on a retailer or maker page, with the source and date beside it. Holiday sale prices change often, so check again before you buy.</p>" + \
slow_table(False) + \
"<h2>4. Drivers that keep you in play (if OB is your worry)</h2>" + \
"<p>For many seniors, <b>one fewer penalty shot</b> helps the score more than ten extra yards. These are MyGolfSpy's top five under-90 mph drivers for keeping the ball in play.</p>" + \
play_table(False) + \
"<p>MyGolfSpy found that in the under-90 group, 31 of the 42 drivers had zero penalty shots: at slower speeds even a curving ball doesn't travel far offline. That means the gap between drivers in keeping it in play is smaller than for fast swings, and <b>distance and forgiveness (keeping yards on mishits)</b> matter relatively more.</p>" + \
"<h2>5. Pros and cons by model</h2>" + \
card("LA GOLF", "LA GOLF Driver", P(None, False), "MyGolfSpy's overall winner under 90 mph (9.4), with one of the longest totals in the group (201.3 yards).",
     ["Top-tier in all three: 9.1 distance, 9.6 accuracy, 9.5 forgiveness", "MyGolfSpy called it the best stock driver setup of the year", "185.5-yard carry under 90 mph, near the top"],
     ["Only 7.6 for distance in the 90–105 mph group", "We found no retailer price, so buying options may be limited"],
     "Golfers clearly under 90 mph who want distance and direction", ko=False) + \
card("Srixon", "ZXi Max Driver", P("zx", False), "Most accurate under 90 mph (9.8): 99.2% playable and 64.8% straight shots, the best at staying in play.",
     ["9.8 accuracy and a 0% penalty rate", "9.2 forgiveness", "Among the lowest checked prices (on sale)"],
     ["MyGolfSpy: if distance is your top priority, consider other drivers", "Average 8.5 distance score in the slow group"],
     "Golfers whose biggest worry is OB, or who value direction over distance", ko=False) + \
card("PXG", "Lightning Max Lite Driver", P("px", False), "9.1 overall under 90 mph, with 98.5% playable shots, second only to the ZXi Max.",
     ["9.4 accuracy and 9.1 forgiveness", "A light 189-gram head per PXG (the Max Lite)", "199.6-yard total, near the top"],
     ["8.8 distance score, below the LA GOLF's 9.1", "PXG lists one starting price for all four models; options add cost"],
     "Golfers who like a light driver and care about direction", ko=False) + \
card("PING", "G440 MAX Driver", P("gm", False), "8.9 overall under 90 mph, with balanced 9.4 accuracy and 9.1 forgiveness: the safe choice.",
     ["Steady in both groups (8.9–9.2)", "183.8-yard carry under 90 mph", "A lighter HL version is also sold"],
     ["8.4 distance score in the slow group", "Price varies a lot by shaft option"],
     "Golfers right around 90 mph who sit between groups", ko=False) + \
card("Titleist", "GT1 Driver", P("gt", False), "Most forgiving under 90 mph (9.8). MyGolfSpy says it is engineered for golfers with slower swing speeds.",
     ["Loses the least carry and ball speed on mishits", "185.1-yard carry under 90 mph", "Scores higher for slow swings (8.8) than mid (8.2)"],
     ["Middling 8.5 accuracy", "The highest checked price in this guide"],
     "Golfers whose strike moves around the face, or who want a light, easy driver", ko=False) + \
card("PING", "G440 SFT Driver", P("sf", False), "A draw-bias driver (built to curve less to the right), with 9.6 forgiveness under 90 mph.",
     ["MyGolfSpy: an excellent feature for players who struggle with a slice", "9.6 forgiveness", "Currently on sale"],
     ["MyGolfSpy: below-average distance versus competitors (8.2)", "Not for golfers who hook the ball"],
     "Golfers whose biggest problem is a slice", ko=False) + \
card("Tour Edge", "Exotics Max Driver", P("te", False), "Tied for the top score at 90–105 mph (9.3) and still 8.7 under 90 mph, with a 186.0-yard carry.",
     ["9.0 distance and 9.2 forgiveness in the slow group", "One of the lower new prices here", "Strong if your speed creeps above 90"],
     ["8.1 accuracy in the slow group", "MyGolfSpy: as a Max driver it tends to spin more"],
     "Golfers who miss distance most, or want to save money", ko=False) + \
"<div class='note'><b>What about the Callaway Quantum Max?</b> At 90–105 mph it was a long-and-straight standout with a 9.8 distance score, but under 90 mph it landed mid-pack at 8.5. Callaway's own store has it at " + P("qm", False) + ". If you swing 90 mph or faster, it's still a strong candidate.</div>" + \
"<h2>6. A buying guide for senior golfers</h2>" + \
TN(["If you...", "Try", "Why"], [
 ["worry most about OB", "Srixon ZXi Max", "Most accurate under 90 mph; 99.2% playable"],
 ["fight a big slice", "PING G440 SFT", "Draw bias, 9.6 forgiveness"],
 ["miss the center a lot", "Titleist GT1", "Most forgiving under 90 mph (9.8)"],
 ["want distance and direction", "LA GOLF Driver, PXG Lightning Max Lite", "#1 and tied #3 under 90 mph"],
 ["are on a budget", "Srixon ZXi Max, Tour Edge Exotics Max", "Lowest checked prices"],
 ["swing right around 90 mph", "PING G440 MAX", "Balanced in both groups"]]) + \
B.check([
 "<b>Err on the side of loft:</b> slower swings tend to launch low. Try 10.5° or more before 9°. If your driver has an adjustable sleeve, see our <a href='/blog/driver-adjust-guide'>sleeve and weight settings guide</a>.",
 "<b>Length:</b> MyGolfSpy notes a 46-inch shaft usually adds yards but costs accuracy and widens dispersion. A length you can hit solidly beats the longest shaft.",
 "<b>Weight:</b> curious about lighter drivers? See our <a href='/blog/lightweight-drivers'>six lightweight drivers compared</a>.",
 "<b>If you hook it, skip draw bias:</b> models like the SFT are built for a slice. Avoid them if your ball curves hard left."]) + \
"<h3>Check prices on models in this guide</h3>" + B.picks([
 ("Straightest", "Srixon ZXi Max Driver", "Most accurate for slow swings."),
 ("Slice fix", "PING G440 SFT Driver", "Draw bias, 9.6 forgiveness."),
 ("Forgiveness", "Titleist GT1 Driver", "Most forgiving for slow swings."),
 ("Value distance", "Tour Edge Exotics Max Driver", "Top-tier carry, lower price.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price. Plenty of used 2026 models are available too, so compare before you buy.</p>"

P_ = dict(file="blog-slow-swing-drivers-2026.html", bg="slow", calc="driver", en_first=True,
 cat_ko="시니어 · 드라이버", cat_en="Seniors & drivers",
 title_ko="스윙스피드 90마일 이하 드라이버 고르는 법: 2026 테스트에서 1위가 바뀐 이유",
 title_en="Best drivers for slow swing speeds (under 90 mph): what the 2026 test data shows",
 desc_ko="MyGolfSpy 2026 드라이버 테스트의 90mph 미만 결과: LA GOLF, Srixon ZXi Max, PXG Max Lite, PING G440 MAX·SFT, Titleist GT1, Tour Edge Exotics Max 비교와 출처를 단 미국 가격.",
 desc_en="MyGolfSpy's 2026 driver results under 90 mph: LA GOLF, Srixon ZXi Max, PXG Max Lite, PING G440 MAX and SFT, Titleist GT1 and Tour Edge Exotics Max compared, with sourced US prices.",
 sub_ko="빠른 스윙 기준 '올해의 1위'가 느린 스윙에서도 1위일까요? 90mph 미만 구간 데이터로 시니어에게 맞는 드라이버를 골랐습니다.",
 sub_en="Is the driver of the year still the best pick if you swing under 90 mph? The slow-swing data, model by model.",
 cta_ko=("내 스윙에 맞는 드라이버 찾기","거리와 미스 방향만 넣으면 로프트·샤프트·모델을 추천합니다.","드라이버 계산기 열기"),
 cta_en=("Find the driver that fits your swing","Enter your distance and usual miss for loft, shaft and model picks.","Open the driver calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("MyGolfSpy — Best Drivers of 2026 for Slow Swing Speeds","https://mygolfspy.com/buyers-guides/drivers/best-drivers-of-2026-for-slow-swing-speeds/"),
  ("MyGolfSpy — Best Drivers of 2026 for Mid Swing Speeds","https://mygolfspy.com/buyers-guides/drivers/best-drivers-of-2026-for-mid-swing-speeds/"),
  ("MyGolfSpy — Which 2026 Drivers Keep The Ball In Play At Every Swing Speed","https://mygolfspy.com/news-opinion/which-2026-drivers-keep-the-ball-in-play-at-every-swing-speed/"),
  ("MyGolfSpy — The 10 Most Accurate Drivers Of 2026 (And How They Ranked)","https://mygolfspy.com/buyers-guide/the-10-most-accurate-drivers-of-2026-and-how-they-ranked/"),
  ("MyGolfSpy — Long And Accurate: Four 2026 Drivers That Don't Make You Choose","https://mygolfspy.com/news-opinion/long-and-accurate-four-2026-drivers-that-dont-make-you-choose/"),
  ("MyGolfSpy — PING G440 SFT (Slow Swing Speeds) review","https://mygolfspy.com/reviews/drivers/ping-g440-sft-slow-swing-speeds/"),
  ("PGA TOUR Superstore — Srixon ZXi Max Driver (price checked 2026-11-30)",U["zx"]),
  ("PXG — Lightning Drivers (starting price and Max Lite specs checked 2026-11-30)",U["px"]),
  ("PGA TOUR Superstore — PING G440 Max Driver (price checked 2026-11-30)",U["gm"]),
  ("PGA TOUR Superstore — Titleist GT1 Driver (price checked 2026-11-30)",U["gt"]),
  ("PGA TOUR Superstore — PING G440 SFT Driver (price checked 2026-11-30)",U["sf"]),
  ("2nd Swing — Tour Edge 2026 Exotics Max Driver (new price checked 2026-11-30)",U["te"]),
  ("Callaway — Quantum Max Driver (price checked 2026-11-30)",U["qm"])])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
