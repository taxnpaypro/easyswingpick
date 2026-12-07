import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.CALC["wedge"] = "https://claude.ai/artifact/UHd2KFRkKYuNJ1QLsSUAm2"
B.HERO_BG["fwedges"] = "radial-gradient(120% 120% at 80% 0%,#5a4a2c 0%,#33291a 55%,#1a140a 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-07"

# ---- price pages actually opened on 2026-12-07 (owner rule 2026-11-24: every price has its own source + check date)
U = dict(
 cbz="https://www.2ndswing.com/golf-clubs/wedges/cleveland-cbz-wedge",
 cbx="https://www.globalgolf.com/golf-clubs/1065312-cleveland-cbx-full-face-2-wedge/?styp=252",
 cb12="https://www.golfgalaxy.com/p/callaway-cb12-wedge-25calmgolfcllwycb1xkw/25calmgolfcllwycb1xkw",
 t3="https://usa.mizuno.com/golf-mizuno-pro-t3-white-satin-wedge-right-hand/",
 xcw="https://www.golfgalaxy.com/p/maxfli-xcw-wedge-26maxmmxflxcwwdgxwdg/26maxmmxflxcwwdgxwdg",
)
LAB = {"cbz": "2nd Swing", "cbx": "GlobalGolf", "cb12": "Golf Galaxy", "t3": "Mizuno USA", "xcw": "Golf Galaxy"}
def S(k, ko): return B.src(LAB[k] + (" 공식" if ko and k == "t3" else ""), U[k], ko, D)
PRICE = {
 "cbz": ("새 제품 $179.99부터", "new from $179.99"),
 "cbx": ("$129.99 (정가 $179.99 표시, 60° 그래파이트 기준)", "$129.99 (list $179.99 shown; 60° graphite listing)"),
 "cb12": ("$179.99~$189.99 (로프트·샤프트별)", "$179.99–$189.99 (by loft and shaft)"),
 "t3": ("$130.00 (정가 $180.00 표시, 세일 카테고리)", "$130.00 ($180.00 standard price shown; sale section)"),
 "xcw": ("$129.99", "$129.99"),
}
def P(k, ko=True): return PRICE[k][0 if ko else 1] + S(k, ko)

def spec_table(ko):
    H = ["웨지", "형태", "로프트", "바운스", "그래파이트 샤프트", "미국 가격 (출처·확인일)"] if ko else \
        ["Wedge", "Type", "Lofts", "Bounce", "Graphite shaft", "US price (source, check date)"]
    cb, ff, bl = ("캐비티백", "캐비티백 풀페이스", "블레이드형 단조") if ko else ("Cavity back", "Cavity back, full face", "Forged blade-style")
    sc = "얕은 캐비티백" if ko else "Shallow cavity back"
    y, n = ("있음", "없음 (스틸만)") if ko else ("Yes", "No (steel only)")
    rows = [
     ["<b>Cleveland CBZ</b>", cb, "44–60°", "12° (44–52·58–60), 14° (54·56)", y + " (KBS Hi-Rev G 80)", P("cbz", ko)],
     ["<b>Cleveland CBX Full-Face 2</b>", ff, "50–60°", "12°", y + " (Project X Catalyst 80)", P("cbx", ko)],
     ["<b>Callaway CB12</b>", cb, "50–60°", "12° (50·52·58·60), 14° (54·56)", y + " (Project X Denali Green 90)", P("cb12", ko)],
     ["<b>Mizuno Pro T-3</b>", sc, "46–60°", "4–12°", n, P("t3", ko)],
     ["<b>Maxfli XCW</b>", bl, "50–60°", "6–12°", n, P("xcw", ko)],
    ]
    note = ("※ 로프트·바운스·샤프트는 위 판매처·제조사 페이지의 스펙표 기준입니다(CBZ 그래파이트 샤프트는 MyGolfSpy 출시 기사로 확인). "
            "판매처마다 보여 주는 로프트와 샤프트 조합이 달라서, 같은 모델도 옵션에 따라 가격이 다를 수 있습니다.") if ko else \
           ("Lofts, bounce and shafts come from the spec tables on the retailer and maker pages above (CBZ graphite confirmed in MyGolfSpy's launch story). "
            "Stores show different loft and shaft combinations, so the same model can cost more or less depending on options.")
    return B.table(H, rows) + SM.format(note)

def test_table(ko):
    H = ["웨지 (MyGolfSpy 2026 테스트)", "종합", "정확도", "일관성", "스핀"] if ko else \
        ["Wedge (MyGolfSpy 2026 test)", "Overall", "Accuracy", "Consistency", "Spin"]
    rows = [
     ["Kirkland Signature GEN3 Forged", "<b>9.1</b>", "9.1", "9.0", "9.0"],
     ["New Level SPN V3", "<b>9.1</b>", "<b>9.5</b>", "8.6", "8.7"],
     ["Titleist Vokey SM11", "8.9", "8.9", "8.4", "<b>9.0</b>"],
     ["Maxfli XCW", "8.7", "8.4", "<b>9.4</b>", "8.6"],
    ]
    note = ("※ 출처: MyGolfSpy 2026 Most Wanted 웨지 테스트(56° 웨지 15개, 풀스윙·50야드 마른 상태·50야드 젖은 상태). 점수 가중치는 정확도 50%, 스핀 30%, 일관성 20%입니다. "
            "이 테스트에는 캐비티백 전용 부문이 없고, 시니어·느린 스윙만 따로 본 데이터도 없습니다. 이 표의 Kirkland·New Level·Vokey는 이 글에서 가격을 확인하지 않았습니다.") if ko else \
           ("Source: MyGolfSpy 2026 Most Wanted wedge test (15 56° wedges; full swing, 50 yards dry, 50 yards wet). Scores weight accuracy 50%, spin 30%, consistency 20%. "
            "The test had no cavity-back category and no separate data for seniors or slow swings. We did not check prices for the Kirkland, New Level or Vokey in this guide.")
    return TN(H, rows) + SM.format(note)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("시니어·초중급의 기본값:")+"아이언이 캐비티백이라면 웨지도 캐비티백부터 보세요. Cleveland CBZ·CBX Full-Face 2, Callaway CB12가 대표 모델입니다.",
 b("가볍게 치고 싶다면:")+"이 글의 세 캐비티백 모델은 그래파이트 샤프트 선택지가 있습니다. Mizuno Pro T-3·Maxfli XCW는 확인한 페이지 기준 스틸만 있습니다.",
 b("테스트 데이터:")+"MyGolfSpy 2026 웨지 테스트에서 일관성 1위는 Maxfli XCW(9.4)였지만, 이 테스트에는 캐비티백 부문이 없었습니다."]) + \
"<p>그린 주변에서 뒤땅이나 토핑이 잦고, 50~80야드 거리에서 공이 짧게 떨어지는 일이 많다면 <b>웨지 종류</b>부터 확인해 보세요. 많은 골퍼가 아이언은 쉬운 캐비티백을 쓰면서, 웨지는 투어 선수가 쓰는 블레이드형(머슬백 모양)을 그대로 씁니다. 헤드가 작고 무게가 가운데 모여 있어서 조금만 빗맞아도 거리 손해가 큽니다.</p>" + \
"<p>이 글은 시니어와 초중급 골퍼를 위해 <b>관용성 높은 캐비티백 웨지</b>를 중심으로 비교했습니다. 모델별 로프트·바운스·그래파이트 샤프트 여부와 장단점, 오늘(2026-12-07) 판매처·제조사 페이지에서 직접 확인한 미국 가격(각 가격 옆에 출처와 확인일 표시)을 정리했습니다.</p>" + \
"<h2>1. 왜 캐비티백 웨지인가</h2>" + \
"<p>Cleveland는 CBZ 웨지를 소개하면서 자사 연구 결과를 근거로 들었습니다. Golf Digest가 전한 내용을 정리하면 다음과 같습니다. 모두 <b>제조사(Cleveland) 주장</b>이라는 점을 감안해서 보세요.</p>" + \
B.check([
 "<b>골퍼의 약 87%가 캐비티백 아이언을 씁니다.</b> 그래서 Cleveland는 '골퍼 10명 중 9명 가까이는 캐비티백 웨지가 더 낫다'고 말합니다.",
 "<b>중·고 핸디캡 골퍼 샷의 약 80%가 페이스 중앙과 토(앞쪽) 사이에 맞습니다.</b> 캐비티백은 무게를 가장자리로 보내 이런 샷의 손해를 줄입니다.",
 "<b>목표보다 10야드 이상 짧게 떨어지는 샷이 블레이드형보다 최대 40% 적었다</b>고 Cleveland는 밝혔습니다.",
 "<b>벙커샷:</b> MyGolfSpy 기사도 캐비티백 웨지가 '덜 정교한 볼 스트라이커에게 더 관용적이고 벙커 플레이를 조금 쉽게 만든다'는 Cleveland의 설명을 소개합니다."]) + \
"<p>반대로, 공을 정확하게 맞히고 그린 주변에서 페이스를 열고 닫는 다양한 샷을 즐긴다면 블레이드형이 더 맞을 수 있습니다. 블레이드형은 솔(바닥) 모양과 바운스 선택지가 더 많은 편입니다.</p>" + \
"<h2>2. 바운스, 시니어에게 왜 중요할까</h2>" + \
"<p><b>바운스</b>는 웨지 바닥(솔)이 땅에 박히지 않고 튕겨 나가게 하는 각도입니다. 숫자가 클수록 뒤땅을 쳤을 때 헤드가 덜 박힙니다. 스윙이 가파르거나 뒤땅이 잦거나, 모래가 부드러운 벙커에서 자주 치는 분은 바운스가 큰 쪽이 유리합니다. Callaway도 CB12의 'Tri-Sole'이 '공 뒤를 먼저 치는 골퍼에게 관용적'이라고 설명합니다(제조사 설명, Golf Digest).</p>" + \
TN(["이런 분이라면", "먼저 볼 것"], [
 ["뒤땅이 잦다", "바운스 12~14°, 넓은 솔 (CBZ 54·56°, CB12 54·56°는 14°)"],
 ["토핑(공 윗부분 맞음)이 잦다", "넓은 솔 캐비티백, 너무 큰 바운스는 피하기"],
 ["단단한 맨땅·얇은 잔디에서 자주 친다", "중간 바운스"],
 ["스윙이 느리고 웨지가 무겁게 느껴진다", "그래파이트 샤프트 옵션이 있는 모델"]]) + \
"<h2>3. 캐비티백 웨지 비교표 (스펙·확인한 가격)</h2>" + \
"<p>아래 가격은 오늘(2026-12-07) 판매점·제조사 페이지에서 직접 확인한 값이며, 각 가격 옆에 출처와 확인일을 적었습니다. 연말 할인 기간이라 가격이 자주 바뀌니 구매 전 다시 확인하세요.</p>" + \
spec_table(True) + \
"<h2>4. 참고: MyGolfSpy 2026 웨지 테스트 결과</h2>" + \
"<p>MyGolfSpy는 2026년 웨지 15개를 Foresight GC Quad 론치 모니터와 Titleist Pro V1 공으로 실내에서 테스트했습니다(총 11,400샷 분량 데이터). 다만 투어형 블레이드 웨지 위주였고, <b>캐비티백 웨지 부문은 없었습니다</b>. 이 글의 캐비티백 모델들은 이 테스트에 들어가지 않았으니, 아래 표는 '블레이드형 웨지 중에서는 이런 결과였다'는 참고 자료로 보세요.</p>" + \
test_table(True) + \
"<h2>5. 모델별 장단점</h2>" + \
"<h3>캐비티백 (관용성 우선)</h3>" + \
card("Cleveland", "CBZ Wedge", P("cbz", True), "Cleveland의 최신 캐비티백 웨지로, 이전 CBX 4 ZipCore 다음 모델입니다. Golf Monthly는 '큰 헤드 모양 최고 웨지'로 꼽았습니다.",
     ["로프트 44~60° 9종(2° 간격)으로 아이언 세트와 맞추기 쉬움", "54·56° 샌드웨지는 S자 솔·바운스 14° (2nd Swing 스펙표)", "그래파이트 KBS Hi-Rev G 80 선택 가능", "Cleveland: Z-Alloy 소재가 이전 모델보다 25% 부드럽고 녹슬지 않음(제조사 주장)"],
     ["Golf Monthly: 탄도가 높은 편이라 모든 골퍼에게 맞지는 않음", "솔 모양이 로프트별로 정해져 있어 그라인드 선택 폭은 좁음"],
     "캐비티백 아이언을 쓰고, 웨지 세트를 한 번에 맞추고 싶은 분") + \
card("Cleveland", "CBX Full-Face 2 Wedge", P("cbx", True), "페이스 전체에 홈(그루브)이 있는 캐비티백 웨지. Golf Monthly '최고의 풀페이스 웨지'이자 초보자용 추천 모델입니다.",
     ["Golf Monthly: '캐비티백 디자인이 풀샷에서 더 큰 관용성'", "페이스 끝(토)에 맞아도 그루브가 있음", "확인한 가격 중 가장 낮은 축(세일)"],
     ["Golf Monthly: 블레이드형만큼 날렵한 느낌은 아님", "Cleveland가 CBZ 풀페이스 버전도 내놓아, CBX Full-Face 2 새 제품 재고·옵션은 판매처마다 다름"],
     "벙커·러프에서 페이스를 열어 치는 일이 많고, 예산을 아끼려는 분") + \
card("Callaway", "CB12 Wedge", P("cb12", True), "Callaway의 게임 임프루브먼트 웨지. Golf Digest는 '일반 웨지보다 넓은 솔의 캐비티백'이라고 소개했습니다. Golf Monthly 관용성 웨지 1순위입니다.",
     ["Callaway: 캐비티에서 아낀 12g을 가장자리로 보냄(제조사 설명)", "Tri-Sole: '공 뒤를 먼저 치는 골퍼에게 관용적'(Callaway)", "그래파이트 Project X Denali Green 90 선택 가능 (Golf Galaxy)"],
     ["Golf Monthly: 바운스·그라인드 선택지가 적음(한 가지 솔)", "로프트가 50~60°뿐이라 피칭과 갭 사이를 촘촘히 채우기 어려움"],
     "뒤땅이 잦고, 넓은 솔로 편하게 치고 싶은 분") + \
"<h3>블레이드형이지만 비교적 쉬운 쪽</h3>" + \
card("Mizuno", "Pro T-3 Wedge", P("t3", True), "MyGolfSpy '2026 가장 똑똑한 웨지 구매' 1위. 2025년 테스트 최고 웨지(종합 8.9)로, 정확도·일관성·스핀 모두 1위였습니다.",
     ["MyGolfSpy: '약간의 관용성을 더하는 얕은 캐비티백'", "젖은 상태 스핀 유지율 97% (2025 테스트)", "Golf Monthly: 러프에서 뛰어났고 풀샷 관용성이 충분"],
     ["Mizuno 공식 페이지 기준 스틸 샤프트만 (KBS Hi-Rev 2.0 115)", "헤드가 캐비티백 모델보다 작음"],
     "어느 정도 정확하게 맞히는 중급자, 단조 타감을 원하는 분") + \
card("Maxfli", "XCW Wedge", P("xcw", True), "MyGolfSpy 2026 웨지 테스트 '일관성' 부문 1위(9.4). DICK'S·Golf Galaxy 전용 브랜드입니다.",
     ["MyGolfSpy: 세 가지 조건 모두에서 거리 조절·방향이 가장 일정", "MyGolfSpy: 헤드가 '조금 더 크고 게임 임프루브먼트에 가까운' 모양", "확인한 가격 중 가장 낮은 축"],
     ["캐비티백이 아닌 단조 블레이드형", "오른손 전용, 스틸 샤프트만 (Golf Galaxy)", "MyGolfSpy: Maxfli의 클럽 제조 복귀는 아직 초기 단계"],
     "블레이드 모양을 좋아하지만 일정한 거리를 원하는 분") + \
"<h2>6. 시니어 골퍼를 위한 선택 가이드</h2>" + \
TN(["이런 분이라면", "추천", "이유"], [
 ["아이언이 캐비티백이고 웨지가 어렵다", "Cleveland CBZ", "로프트 9종, 그래파이트 옵션"],
 ["뒤땅이 잦다", "Callaway CB12", "넓은 Tri-Sole, 54·56° 바운스 14°"],
 ["벙커가 가장 어렵다", "Cleveland CBX Full-Face 2, CBZ 56°", "풀페이스 그루브, 큰 바운스"],
 ["예산이 중요하다", "Cleveland CBX Full-Face 2, Maxfli XCW", "확인한 가격 기준 낮은 축"],
 ["공은 잘 맞히는 편, 타감 중시", "Mizuno Pro T-3", "MyGolfSpy 스마트 바이 1위"]]) + \
B.check([
 "<b>아이언 세트와 맞추기:</b> 피칭웨지 로프트를 먼저 확인하고, 그다음 웨지를 4~6° 간격으로 맞추세요. 요즘 아이언은 피칭웨지 로프트가 낮아서 갭웨지가 꼭 필요한 경우가 많습니다.",
 "<b>무게 맞추기:</b> 아이언이 그래파이트인데 웨지만 무거운 스틸이면 스윙 리듬이 달라질 수 있습니다. 그래파이트 옵션이 있는지 먼저 확인하세요.",
 "<b>개수 줄이기:</b> 웨지를 4개 넣기보다, 캐비티백 웨지 2~3개와 쉬운 우드·하이브리드를 넣는 편이 시니어에게 나을 수 있습니다. <a href='/blog/senior-hybrids-2026'>시니어 하이브리드 비교</a>와 <a href='/blog/forgiving-irons-seniors-2026'>관용성 높은 아이언</a>도 함께 보세요.",
 "<b>시타는 50야드로:</b> 같은 50야드를 여러 번 쳐서 가장 짧은 샷과 가장 긴 샷의 차이를 비교하세요. 그 차이가 작은 웨지가 내게 맞는 웨지입니다."]) + \
"<h3>이 글에서 다룬 웨지 가격 보기</h3>" + B.picks([
 ("캐비티백 기본", "Cleveland CBZ Wedge", "로프트 9종, 그래파이트 옵션."),
 ("벙커·예산", "Cleveland CBX Full Face 2 Wedge", "풀페이스 캐비티백."),
 ("뒤땅 방지", "Callaway CB12 Wedge", "넓은 Tri-Sole."),
 ("타감·정확도", "Mizuno Pro T-3 Wedge", "MyGolfSpy 스마트 바이 1위.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 캐비티백 웨지는 중고 매물도 많으니 함께 비교해 보세요.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("The default for seniors and higher handicaps:")+"if your irons are cavity backs, start with cavity-back wedges too. The Cleveland CBZ, CBX Full-Face 2 and Callaway CB12 are the main options.",
 b("Want a lighter wedge?")+"All three cavity-back models here offer graphite shafts. The Mizuno Pro T-3 and Maxfli XCW pages we checked list steel only.",
 b("Test data:")+"the Maxfli XCW was the most consistent wedge in MyGolfSpy's 2026 test (9.4), but that test had no cavity-back category."]) + \
"<p>If you chunk or blade chips around the green and your 50-to-80-yard shots keep coming up short, take a look at <b>what kind of wedge</b> you carry. Many golfers play easy cavity-back irons but still use tour-style blade wedges. Those small heads concentrate mass behind the center, so even a small miss costs distance.</p>" + \
"<p>This guide is for senior and mid-to-high-handicap golfers, and it focuses on <b>forgiving cavity-back wedges</b>. For each model you'll find lofts, bounce, whether a graphite shaft is offered, pros and cons, and US prices we checked today (2026-12-07) on retailer or maker pages, each with its source and check date.</p>" + \
"<h2>1. Why a cavity-back wedge?</h2>" + \
"<p>When Cleveland introduced the CBZ, it backed the design with its own research. Here is what Golf Digest reported. Keep in mind these are <b>Cleveland's claims</b>.</p>" + \
B.check([
 "<b>About 87% of golfers play cavity-back irons.</b> So Cleveland says nearly 9 in 10 golfers would be better off with cavity-back wedges.",
 "<b>About 80% of shots from mid-to-high handicappers land toward the center and toe.</b> A cavity back moves mass to the perimeter to reduce the loss on those strikes.",
 "<b>Shots finishing more than 10 yards short happened up to 40% less often</b> than with traditional blade-style wedges, Cleveland says.",
 "<b>Bunkers:</b> MyGolfSpy's story also relays Cleveland's point that cavity-back wedges are more forgiving for less-than-elite ball-strikers and make bunker play a little easier."]) + \
"<p>On the other hand, if you strike it cleanly and like opening and closing the face for different shots around the green, a blade-style wedge may suit you better. Blade wedges usually offer more sole grinds and bounce choices.</p>" + \
"<h2>2. Bounce: why it matters for seniors</h2>" + \
"<p><b>Bounce</b> is the angle that keeps the sole from digging and lets it skid through the turf. More bounce means less digging when you hit behind the ball. If your swing is steep, you hit a lot of fat shots, or your bunkers have soft sand, more bounce helps. Callaway says the CB12's Tri-Sole is forgiving for players who typically hit behind the ball (maker's description, via Golf Digest).</p>" + \
TN(["If you...", "Look for"], [
 ["hit a lot of fat shots", "12–14° bounce and a wide sole (CBZ and CB12 54°/56° have 14°)"],
 ["thin a lot of shots", "A wide-soled cavity back; avoid very high bounce"],
 ["often play off firm, tight lies", "Mid bounce"],
 ["have a slower swing and wedges feel heavy", "A model with a graphite shaft option"]]) + \
"<h2>3. Cavity-back wedges compared (specs and checked prices)</h2>" + \
"<p>Each price below was checked today (2026-12-07) on a retailer or maker page, with the source and date beside it. Holiday sale prices change often, so check again before you buy.</p>" + \
spec_table(False) + \
"<h2>4. For reference: MyGolfSpy's 2026 wedge test</h2>" + \
"<p>MyGolfSpy tested 15 wedges indoors in 2026 with a Foresight GC Quad launch monitor and Titleist Pro V1 balls (11,400 shots' worth of data). The field was mostly tour-style blade wedges and <b>there was no cavity-back category</b>. None of the cavity-back models in this guide were in that test, so read the table below as \"how the blade-style wedges did\", not as a ranking of the wedges above.</p>" + \
test_table(False) + \
"<h2>5. Pros and cons by model</h2>" + \
"<h3>Cavity backs (forgiveness first)</h3>" + \
card("Cleveland", "CBZ Wedge", P("cbz", False), "Cleveland's latest cavity-back wedge, the model after the CBX 4 ZipCore. Golf Monthly named it the best large-profile wedge.",
     ["Nine lofts from 44° to 60° in 2° steps, easy to match to an iron set", "54° and 56° sand wedges have an S-shaped sole with 14° of bounce (2nd Swing spec table)", "Graphite KBS Hi-Rev G 80 available", "Cleveland says its Z-Alloy is 25% softer than the previous model and doesn't rust (maker's claim)"],
     ["Golf Monthly: the higher ball flight won't suit everyone", "Sole shape is fixed by loft, so grind choice is limited"],
     "Golfers who play cavity-back irons and want a matching wedge set", ko=False) + \
card("Cleveland", "CBX Full-Face 2 Wedge", P("cbx", False), "A cavity-back wedge with grooves across the whole face. Golf Monthly's best full-face wedge and a pick for beginners.",
     ["Golf Monthly: the cavity-back design offers more forgiveness on full shots", "Grooves still there when you catch it out on the toe", "Among the lowest checked prices (on sale)"],
     ["Golf Monthly: not quite as sharp-looking as a blade wedge", "Cleveland now also makes CBZ full-face versions, so new CBX Full-Face 2 stock and options vary by store"],
     "Golfers who open the face a lot in bunkers and rough, or want to save money", ko=False) + \
card("Callaway", "CB12 Wedge", P("cb12", False), "Callaway's game-improvement wedge. Golf Digest describes it as a wide-soled cavity back; Golf Monthly ranks it its top forgiving wedge.",
     ["Callaway: 12 grams saved in the cavity moved to the perimeter (maker's description)", "Tri-Sole: forgiving for players who hit behind the ball (Callaway)", "Graphite Project X Denali Green 90 available (Golf Galaxy)"],
     ["Golf Monthly: limited bounce and grind options (one sole)", "Only 50–60° lofts, so filling the gap below your pitching wedge is harder"],
     "Golfers who hit a lot of fat shots and want a wide, easy sole", ko=False) + \
"<h3>Blade-style, but on the easier side</h3>" + \
card("Mizuno", "Pro T-3 Wedge", P("t3", False), "#1 in MyGolfSpy's '5 Smartest Wedge Buys for 2026'. It was the best wedge of the 2025 test (8.9 overall) and led accuracy, consistency and spin.",
     ["MyGolfSpy: a shallow cavity back that adds a little forgiveness", "97% wet spin retention (2025 test)", "Golf Monthly: performed exceptionally from the rough, plenty of forgiveness on full shots"],
     ["Steel shaft only on Mizuno's page (KBS Hi-Rev 2.0 115)", "Smaller head than the cavity-back models"],
     "Mid handicappers who strike it fairly well and want a forged feel", ko=False) + \
card("Maxfli", "XCW Wedge", P("xcw", False), "Most consistent wedge in MyGolfSpy's 2026 test (9.4). Sold only at DICK'S and Golf Galaxy.",
     ["MyGolfSpy: best distance control and dispersion across all three conditions", "MyGolfSpy: slightly bigger and a little more game-improvement-like in shape", "Among the lowest checked prices"],
     ["A forged blade-style wedge, not a cavity back", "Right-handed only, steel shafts only (Golf Galaxy)", "MyGolfSpy: Maxfli's return to clubmaking is still in its early stages"],
     "Golfers who like a blade look but want consistent distances", ko=False) + \
"<h2>6. A buying guide for senior golfers</h2>" + \
TN(["If you...", "Try", "Why"], [
 ["play cavity-back irons and struggle with wedges", "Cleveland CBZ", "Nine lofts, graphite option"],
 ["hit a lot of fat shots", "Callaway CB12", "Wide Tri-Sole, 14° bounce at 54°/56°"],
 ["find bunkers the hardest", "Cleveland CBX Full-Face 2, CBZ 56°", "Full-face grooves, more bounce"],
 ["are on a budget", "Cleveland CBX Full-Face 2, Maxfli XCW", "Lowest checked prices"],
 ["strike it well and care about feel", "Mizuno Pro T-3", "MyGolfSpy's #1 smart buy"]]) + \
B.check([
 "<b>Match your iron set:</b> check your pitching-wedge loft first, then space your wedges 4–6° apart. Modern pitching wedges are strong, so many golfers need a gap wedge.",
 "<b>Match the weight:</b> if your irons are graphite but your wedges are heavy steel, your tempo can change. Check for a graphite option first.",
 "<b>Carry fewer wedges:</b> two or three cavity-back wedges plus an easy wood or hybrid may serve a senior better than four wedges. See our <a href='/blog/senior-hybrids-2026'>senior hybrids comparison</a> and <a href='/blog/forgiving-irons-seniors-2026'>most forgiving irons</a>.",
 "<b>Test at 50 yards:</b> hit several 50-yard shots and compare your shortest and longest. The wedge with the smallest gap is the one that fits you."]) + \
"<h3>Check prices on wedges in this guide</h3>" + B.picks([
 ("Cavity-back default", "Cleveland CBZ Wedge", "Nine lofts, graphite option."),
 ("Bunkers & budget", "Cleveland CBX Full Face 2 Wedge", "Full-face cavity back."),
 ("Fat-shot fix", "Callaway CB12 Wedge", "Wide Tri-Sole."),
 ("Feel & accuracy", "Mizuno Pro T-3 Wedge", "MyGolfSpy's #1 smart buy.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price. Plenty of used cavity-back wedges are available too, so compare before you buy.</p>"

P_ = dict(file="blog-forgiving-wedges-seniors-2026.html", bg="fwedges", calc="wedge", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="시니어 · 웨지", cat_en="Seniors & wedges",
 title_ko="웨지가 어렵다면: 시니어·초중급을 위한 캐비티백 웨지 2026 비교",
 title_en="Forgiving wedges for seniors: cavity-back wedges compared for 2026",
 desc_ko="뒤땅·토핑이 잦은 시니어·초중급 골퍼를 위한 캐비티백 웨지 비교: Cleveland CBZ·CBX Full-Face 2, Callaway CB12, Mizuno Pro T-3, Maxfli XCW의 로프트·바운스·그래파이트 옵션과 출처를 단 미국 가격.",
 desc_en="Cavity-back wedges for seniors and higher handicaps: Cleveland CBZ and CBX Full-Face 2, Callaway CB12, Mizuno Pro T-3 and Maxfli XCW compared on lofts, bounce, graphite options and sourced US prices.",
 sub_ko="아이언은 쉬운 캐비티백인데 웨지는 투어용 블레이드라면, 웨지부터 바꿔 볼 차례입니다.",
 sub_en="If your irons are forgiving cavity backs but your wedges are tour blades, your wedges are the next thing to change.",
 cta_ko=("내 스윙에 맞는 웨지 찾기","PW 로프트와 거리만 넣으면 로프트 간격·바운스·모델을 추천합니다.","웨지 계산기 열기"),
 cta_en=("Find the wedges that fit your game","Enter your pitching-wedge loft and distances for loft gaps, bounce and model picks.","Open the wedge calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("Golf Digest — Cleveland CBZ cavity-back wedge: What you need to know","https://www.golfdigest.com/story/cleveland-cbz-cavity-back-wedge--what-you-need-to-know"),
  ("MyGolfSpy — Cleveland Golf Still Says 87 Percent Of Us Are Doing It Wrong","https://mygolfspy.com/news-opinion/cleveland-golf-still-says-87-percent-of-us-are-doing-it-wrong/"),
  ("Golf Digest — Callaway CB12 wedges: What you need to know","https://www.golfdigest.com/story/callaway-cb12-wedges--what-you-need-to-know"),
  ("Golf Monthly — Most forgiving wedges","https://www.golfmonthly.com/best-golf-deals/most-forgiving-wedges-210651"),
  ("MyGolfSpy — Best Wedges of 2026 (Most Wanted test)","https://mygolfspy.com/buyers-guides/golf-wedges/best-wedges-of-2026/"),
  ("MyGolfSpy — 5 Smartest Wedge Buys For 2026","https://mygolfspy.com/news-opinion/5-smartest-wedge-buys-for-2026/"),
  ("MyGolfSpy — Need A New Wedge? Here's What Our Wedge Testing Says Matters Most","https://mygolfspy.com/news-opinion/need-a-new-wedge-heres-what-our-wedge-testing-says-matters-most/"),
  ("MyGolfSpy — Maxfli XCW review","https://mygolfspy.com/reviews/golf-wedges/maxfli-xcw/"),
  ("MyGolfSpy — These New Maxfli XCW Wedges Might Shift A Paradigm","https://mygolfspy.com/news-opinion/these-new-maxfli-xcw-wedges-might-shift-a-paradigm-just-not-the-one-you-might-think/"),
  ("2nd Swing — Cleveland CBZ Wedge (price and specs checked 2026-12-07)",U["cbz"]),
  ("GlobalGolf — Cleveland CBX Full Face 2 Wedge (price checked 2026-12-07)",U["cbx"]),
  ("Golf Galaxy — Callaway CB12 Wedge (price and specs checked 2026-12-07)",U["cb12"]),
  ("Mizuno USA — Mizuno Pro T-3 White Satin Wedge (price and specs checked 2026-12-07)",U["t3"]),
  ("Golf Galaxy — Maxfli XCW Wedge (price and specs checked 2026-12-07)",U["xcw"])])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
