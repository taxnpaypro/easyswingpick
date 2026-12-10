import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["drv27"] = "radial-gradient(120% 120% at 80% 0%,#2a3f6a 0%,#15223d 55%,#0a1122 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-10"

# ---- price / release-timing pages actually opened on 2026-12-10 (owner rule 2026-11-24: each has its own source + check date)
U = dict(
 qm="https://www.2ndswing.com/golf-clubs/drivers/callaway-quantum-max-driver",
 gm="https://www.2ndswing.com/golf-clubs/drivers/ping-g440-max-driver",
 om="https://www.cobragolf.com/products/optm-max-d-driver",
 jx="https://usa.mizuno.com/golf-jpx-one-dvr-tensei-blk",
 mj="https://www.tourspecgolf.com/blog/majesty-royale-2027/",
)
LAB = {"qm": "2nd Swing", "gm": "2nd Swing", "om": "COBRA", "jx": "Mizuno", "mj": "TourSpecGolf"}
def S(k, ko): return B.src(LAB[k] + (" 공식" if ko and k in ("om", "jx") else ""), U[k], ko, D)
PRICE = {
 "qm": ("새 제품 $449.99부터", "new from $449.99"),
 "gm": ("새 제품 $447.00부터 (기본 샤프트)", "new from $447.00 (stock shafts)"),
 "om": ("$399.00 할인가 (정가 $599.00)", "$399.00 sale (reg. $599.00)"),
 "jx": ("$450.00 할인가 (정가 $600.00)", "$450.00 sale (reg. $600.00)"),
}
NOP = ("판매처 가격 미확인", "retail price not verified")
def P(k, ko=True): return (PRICE[k][0 if ko else 1] + S(k, ko)) if k else NOP[0 if ko else 1]
# Majesty Royale 2027: Japan on-sale date, from the retailer that says it will carry the line
MJ = ("일본 판매 시작 2026년 12월 18일" , "on sale in Japan December 18, 2026")
def MJD(ko=True): return MJ[0 if ko else 1] + S("mj", ko)

def list_table(ko):
    H = ["브랜드 · 라인", "USGA 리스트에 오른 모델", "새 기술 (보도 기준)", "시니어가 볼 모델"] if ko else \
        ["Brand · line", "Models on the USGA list", "What's new (as reported)", "Senior-relevant models"]
    rows = [
     ["<b>PING G450</b>", "MAX (9·10.5·12°), LST (7.5·9·10.5°), SFT (9·10.5°), MiniMax (13°)" if ko else "MAX (9/10.5/12°), LST (7.5/9/10.5°), SFT (9/10.5°), MiniMax (13°)",
      "솔 슬롯 'FASTFLEX', 카본 크라운 'Carbonfly Wrap'" if ko else "FASTFLEX sole slot, Carbonfly Wrap crown",
      "MAX(관용성), SFT(슬라이스), MiniMax" if ko else "MAX (forgiveness), SFT (slice), MiniMax"],
     ["<b>Callaway Quantum 2</b>", "Max, Max D, Max Fast, TD, TD Max, Nirvana TD", "Tri-Force 페이스, 3D 격자 솔 표기, Nirvana TD는 '3D printed unibody' 표기" if ko else "Tri-Force face, 3D lattice sole markings; Nirvana TD marked '3D printed unibody'",
      "Max Fast(경량), Max D(드로우)" if ko else "Max Fast (lightweight), Max D (draw)"],
     ["<b>COBRA SVT</b>", "LS, X, K, D (MyGolfSpy가 USGA 이미지로 추정)" if ko else "LS, X, K, D (as read from USGA images by MyGolfSpy)",
      "3D 프린팅 티타늄 페이스, K·D는 카본 솔 비중 큼" if ko else "3D-printed titanium face; K and D have lots of carbon on the sole",
      "K(최대 관용성 추정), D(드로우 추정)" if ko else "K (likely max forgiveness), D (likely draw)"],
     ["<b>Mizuno JPX One Max</b>", "드라이버·페어웨이우드(3·4·5·7·9번)·하이브리드(19·22·25·28°)" if ko else "Driver, fairways (3, 4, 5, 7, 9), hybrids (19/22/25/28°)",
      "Nanoalloy 페이스, 뒤쪽 무게추, 조절식 호젤로 보임" if ko else "Nanoalloy face, rear weight port, appears adjustable",
      "라인 전체가 관용성 중심" if ko else "The whole line leans toward forgiveness"],
    ]
    note = ("※ 출처: PING — GolfWRX(2026-11-02)·MyGolfSpy, Callaway·COBRA — MyGolfSpy·Golf Digest(2026-11-30), Mizuno — MyGolfSpy(2026-11-17). "
            "USGA 적합 리스트는 '대회에서 써도 되는 클럽' 목록이라, 이름·로프트·사진 외의 성능·가격은 아직 제조사가 발표하지 않았습니다. "
            "COBRA는 개별 SVT 모델을 아직 공식 설명하지 않았다고 Golf Business News가 전했습니다.") if ko else \
           ("Sources: PING — GolfWRX (2026-11-02) and MyGolfSpy; Callaway and COBRA — MyGolfSpy and Golf Digest (2026-11-30); Mizuno — MyGolfSpy (2026-11-17). "
            "The USGA conforming list only shows that a club is legal for competition, so beyond names, lofts and photos, the makers haven't released performance details or prices. "
            "Golf Business News reports that COBRA has yet to detail the individual SVT models.")
    return B.table(H, rows) + SM.format(note)

def swap_table(ko):
    H = ["지금 살 수 있는 2026 모델", "2027 후속 (USGA 리스트)", "2026 모델 가격 (출처·확인일)"] if ko else \
        ["2026 model you can buy now", "2027 successor (USGA list)", "2026 model price (source, check date)"]
    rows = [
     ["<b>PING G440 MAX</b>", "G450 MAX", P("gm", ko)],
     ["<b>PING G440 SFT</b>", "G450 SFT", P(None, ko)],
     ["<b>Callaway Quantum Max</b>", "Quantum 2 Max · Max Fast", P("qm", ko)],
     ["<b>COBRA OPTM MAX-D</b>", "SVT D (" + ("추정" if ko else "likely") + ")", P("om", ko)],
     ["<b>Mizuno JPX ONE</b>", "JPX One Max", P("jx", ko)],
    ]
    note = ("※ 2027 모델은 확인일 기준 가격과 미국 판매일이 발표되지 않아 적지 않았습니다. G440 SFT는 오늘 열어 본 판매처 페이지에서 현재 가격을 확인하지 못해 비워 두었습니다. "
            "2nd Swing 가격은 새 제품 최저가이며 샤프트·로프트 옵션에 따라 올라갈 수 있습니다.") if ko else \
           ("2027 prices and US on-sale dates had not been announced as of the check date, so none are listed. We couldn't confirm a live G440 SFT price on a retailer page today, so it's left blank. "
            "2nd Swing prices are the lowest new-club price and can rise with shaft or loft options.")
    return TN(H, rows) + SM.format(note)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("새 모델이 줄줄이 등장:")+"11월 USGA 적합 리스트에 PING G450, Callaway Quantum 2, COBRA SVT, Mizuno JPX One Max가 올라왔습니다. 가격과 미국 판매일은 아직 발표 전입니다.",
 b("시니어가 볼 모델:")+"G450 MAX·SFT·MiniMax, Quantum 2 Max Fast(경량)·Max D(드로우), SVT K·D, JPX One Max.",
 b("지금 살까:")+"2026 모델은 정가보다 내린 할인가가 많습니다(3번 표, 가격마다 출처 표시). 내 스윙에 맞는 모델이 있다면 기다릴 이유가 크지 않습니다."]) + \
"<p>연말이 되면 골프 장비 뉴스는 '내년 신제품'으로 가득합니다. 신제품은 공식 발표 전에 먼저 <b>USGA 적합 클럽 리스트</b>(대회에서 써도 되는 클럽 목록)에 이름과 사진이 올라오는데, 2026년 11월에는 PING, Callaway, COBRA, Mizuno의 2027년 드라이버가 한꺼번에 올라왔습니다. Callaway와 COBRA는 <b>3D 프린팅</b>을 드라이버에 본격적으로 쓰기 시작했다는 점에서 화제가 됐습니다.</p>" + \
"<p>시니어 골퍼라면 궁금한 것은 하나입니다. <b>\"지금 할인하는 2026 드라이버를 살까, 신제품을 기다릴까?\"</b> 이 글에서는 리스트에 오른 모델 중 느린 스윙·슬라이스·가벼운 무게를 원하는 골퍼에게 해당하는 모델을 골라 정리하고, 바로 살 수 있는 2026 모델의 오늘 가격(출처·확인일 표시)을 함께 비교했습니다. 아직 성능 테스트가 없는 신제품이라 <b>보도된 사실만</b> 적었고, 추정인 부분은 추정이라고 표시했습니다.</p>" + \
"<h2>1. USGA 리스트에 오른 2027 드라이버 한눈에 보기</h2>" + \
list_table(True) + \
"<h2>2. 브랜드별로 무엇이 바뀌나</h2>" + \
"<h3>PING G450 — 시니어에게 가장 익숙한 라인</h3>" + \
"<p>G440의 후속인 G450은 MAX, LST, SFT 세 가지 일반 드라이버와 13° 미니 드라이버 <b>MiniMax</b>로 구성됩니다. GolfWRX는 MAX를 '최대 관용성과 안정성', SFT를 '드로우 성향을 넣은 슬라이스 교정용', LST를 '빠른 스윙용'으로 소개했습니다. 새 기술은 솔에 홈을 판 <b>FASTFLEX</b>로, Golf Digest는 TaylorMade의 Speed Pocket이나 Mizuno의 Cortech Chamber와 비슷한 방식으로 보인다고 했습니다. Golf Digest는 이런 솔 슬롯이 아마추어의 빗맞은 샷에 도움이 된다고 설명합니다. Tyrrell Hatton은 G450 LST 9° 드라이버와 21° G450 Max 7번 우드를 들고 DP World Tour Championship에서 우승했습니다(Golf Digest).</p>" + \
"<h3>Callaway Quantum 2 — 가벼운 'Max Fast'가 관심</h3>" + \
"<p>Quantum 2는 Max, Max D, Max Fast, TD, TD Max, Nirvana TD 여섯 모델입니다. MyGolfSpy에 따르면 <b>Max Fast는 경량 모델</b>, Max D는 드로우 성향 모델입니다. 다만 Max Fast의 무게는 어떤 자료에도 아직 나오지 않았습니다. 페이스는 티타늄·폴리메시·카본을 겹친 Tri-Force 구조를 이어 가고, Nirvana TD 헤드에는 '3D printed unibody'라는 표기가 있습니다.</p>" + \
"<h3>COBRA SVT — 3D 프린팅 티타늄 페이스</h3>" + \
"<p>COBRA SVT는 <b>페이스 자체를 3D 프린팅 티타늄으로</b> 만든 것이 특징입니다(Golf Digest). MyGolfSpy는 USGA 사진을 보고 네 모델을 LS(저스핀), X(기본), K(최대 관용성으로 추정), D(드로우로 추정)로 읽었습니다. 반면 Golf Business News는 COBRA가 아직 개별 모델을 공식 설명하지 않았다고 전했으니, 모델 성격은 발표를 기다려야 합니다.</p>" + \
"<h3>Mizuno JPX One Max — 'Max'로 관용성 강화</h3>" + \
"<p>2026년 테스트에서 하이브리드·페어웨이우드 1위를 한 JPX One에 관용성을 키운 <b>Max</b> 라인이 추가됩니다. 드라이버는 Nanoalloy 페이스와 뒤쪽 무게추를 쓰고, 페어웨이우드는 3·5·7·9번과 16.5° 4번 우드, 하이브리드는 19·22·25·28°(오른손 기준)로 리스트에 올랐습니다. 7번·9번 우드까지 있어 시니어 세트 구성에 쓰기 좋습니다. 우드 선택은 <a href='/blog/senior-7-wood-9-wood'>7번·9번 우드 가이드</a>를 참고하세요.</p>" + \
"<h3>MAJESTY Royale 2027 — 한국 시니어에게 익숙한 일본 경량 드라이버</h3>" + \
"<p>일본 브랜드 MAJESTY의 2027 Royale 드라이버는 Royale 라인 처음으로 <b>8단계 조절 호젤</b>(9.5~11.5°)을 넣었습니다. 클럽 무게는 282g(R·R2)~290g(S), 기본 샤프트 LV570B는 42~49g입니다. "+MJD(True)+". 미국 판매처 TourSpecGolf는 이 라인을 취급할 예정이라고 밝혔지만 미국 판매일은 적지 않았습니다. 같은 글에서 TourSpecGolf는 Royale을 '어느 정도 스피드가 남은 골퍼'용으로, 더 느린 스윙에는 Prestigio를 권합니다.</p>" + \
"<h2>3. 지금 사는 2026 모델 vs 기다리는 2027 모델</h2>" + \
"<p>아래는 2027 모델과 짝이 되는 2026 모델입니다. 가격은 오늘(2026-12-10) 판매점·제조사 페이지에서 직접 확인했고 각 가격 옆에 출처와 확인일을 적었습니다.</p>" + \
swap_table(True) + \
"<p>느린 스윙에서 이 2026 모델들이 실제로 어떤 점수를 받았는지는 <a href='/blog/slow-swing-drivers-2026'>스윙스피드 90마일 이하 드라이버 비교</a>에 MyGolfSpy 데이터로 정리해 두었습니다.</p>" + \
"<h2>4. 기다리기 vs 지금 사기: 장단점</h2>" + \
TN(["", "2027 신제품을 기다리면", "2026 모델을 지금 사면"], [
 ["<b>장점</b>", "새 기술(솔 슬롯, 3D 프린팅 페이스, 경량 모델)을 먼저 써 봄 · 시타·테스트 결과를 보고 고를 수 있음", "정가보다 내린 할인가(3번 표 참고) · 이미 나온 테스트 데이터로 고를 수 있음 · 바로 봄 시즌 준비"],
 ["<b>단점</b>", "가격·판매일 미발표 · 출시 직후엔 할인이 적은 편 · 성능 차이는 아직 아무도 모름", "후속작이 나오면 '구형'이 됨 · 인기 사양(시니어 샤프트·왼손)은 재고가 빨리 빠질 수 있음"]]) + \
"<h2>5. 모델별 장단점 (지금 살 수 있는 2026 시니어 후보)</h2>" + \
card("PING", "G440 MAX Driver", P("gm", True), "2027 G450 MAX의 전 모델. 관용성 중심의 PING 기본 드라이버입니다.",
     ["MyGolfSpy 90mph 미만 테스트 8.9점 (<a href='/blog/slow-swing-drivers-2026'>느린 스윙 드라이버 비교</a>)", "후속작이 나와도 PING은 피팅 데이터가 풍부해 맞추기 쉬움"],
     ["G450 MAX의 FASTFLEX 솔 슬롯은 없음", "프리미엄 샤프트 옵션은 가격이 크게 올라감(2nd Swing 표기)"],
     "관용성을 최우선으로 하는 분") + \
card("Callaway", "Quantum Max Driver", P("qm", True), "2027 Quantum 2 Max의 전 모델. 2026 라인의 관용성 모델입니다.",
     ["Quantum 2와 같은 Tri-Force 페이스 계열", "출시 후 새 제품 가격이 내려와 있음(위 가격·출처 참고)"],
     ["경량 전용 모델을 원하면 Quantum 2 Max Fast 발표를 기다려 볼 만함"],
     "균형 잡힌 관용성 드라이버를 할인가로 원하는 분") + \
card("COBRA", "OPTM MAX-D Driver", P("om", True), "드로우 성향의 2026 COBRA 드라이버. 확인한 가격 중 가장 낮습니다.",
     ["확인한 새 제품 가격 중 최저", "드로우 성향이라 슬라이스가 있는 분에게 맞춤"],
     ["3D 프린팅 페이스는 2027 SVT부터", "훅이 나는 분에게는 맞지 않음"],
     "슬라이스가 있고 예산이 중요한 분") + \
card("Mizuno", "JPX ONE Driver", P("jx", True), "Nanoalloy 페이스를 쓴 2026 Mizuno 드라이버. 2027에는 관용성을 키운 JPX One Max가 추가됩니다.",
     ["Mizuno 공식몰에서 할인 중(위 가격·출처 참고)", "한국에서도 익숙한 브랜드"],
     ["공식몰 표기 기준 이 사양은 Tensei 1K Black 65 S·X 샤프트라 느린 스윙에는 무거움", "더 쉬운 'Max' 버전은 2027 모델"],
     "어느 정도 스윙 스피드가 있는 분 (느린 스윙이면 JPX One Max를 기다리는 편이 자연스러움)") + \
"<h2>6. 이런 분에게 맞습니다</h2>" + \
TN(["이런 분이라면", "추천", "이유"], [
 ["올봄 전에 드라이버를 바꿔야 한다", "2026 모델 (G440 MAX, Quantum Max, OPTM MAX-D)", "테스트 데이터가 있고 할인가"],
 ["가벼운 드라이버가 필요하다", "Quantum 2 Max Fast 발표 대기 또는 MAJESTY", "경량 모델이 새로 나옴"],
 ["슬라이스가 고민", "지금은 OPTM MAX-D, 기다린다면 G450 SFT·Quantum 2 Max D", "드로우 성향 모델"],
 ["드라이버가 어렵다 (티샷 OB가 잦다)", "G450 MiniMax 발표 대기", "13° 미니 드라이버"],
 ["최신 기술을 먼저 써 보고 싶다", "COBRA SVT, Quantum 2", "3D 프린팅 기술"]]) + \
B.check([
 "<b>먼저 내 스윙 확인:</b> 신제품인지보다 로프트·샤프트 무게·강도가 더 중요합니다. 아래 드라이버 계산기로 내 헤드스피드에 맞는 사양을 먼저 확인하세요.",
 "<b>로프트는 높게:</b> 스윙이 느리면 9°보다 10.5°·12°가 공을 띄우기 쉽습니다. G450 MAX는 12° 옵션도 리스트에 올라와 있습니다.",
 "<b>발표 후 첫 할인은 늦게:</b> 신제품은 출시 직후 정가로 팔리는 경우가 많습니다. 정가에 사기 부담스럽다면 2026 모델 할인가나 중고를 비교하세요.",
 "<b>미니 드라이버도 고려:</b> 드라이버가 늘 부담된다면 미니 드라이버가 대안이 될 수 있습니다. 블랙프라이데이 글의 <a href='/blog/black-friday-2026-clubs'>미니 드라이버 항목</a>도 참고하세요."]) + \
"<h3>이 글에서 다룬 2026 드라이버 가격 보기</h3>" + B.picks([
 ("관용성", "PING G440 MAX Driver", "G450 MAX의 전 모델."),
 ("할인가", "Callaway Quantum Max Driver", "Quantum 2 Max의 전 모델."),
 ("슬라이스·예산", "Cobra OPTM MAX-D Driver", "드로우 성향, 확인한 최저가."),
 ("Mizuno", "Mizuno JPX ONE Driver", "Nanoalloy 페이스.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 2027 모델 정보는 USGA 리스트와 언론 보도 기준이며, 제조사 공식 발표 후 달라질 수 있습니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("A wave of 2027 drivers:")+"PING G450, Callaway Quantum 2, COBRA SVT and Mizuno JPX One Max hit the USGA conforming list in November. Prices and US on-sale dates aren't announced yet.",
 b("Models seniors should watch:")+"G450 MAX, SFT and MiniMax; Quantum 2 Max Fast (lightweight) and Max D (draw); SVT K and D; JPX One Max.",
 b("Buy now?")+"Many 2026 models are now below their original prices (see the table in section 3, each price sourced). If one fits your swing, there's little reason to wait."]) + \
"<p>Late in the year, golf equipment news fills up with next year's clubs. New models show up first on the <b>USGA conforming club list</b> (the list of clubs legal for competition), with names and photos, before the brands announce them. In November 2026, 2027 drivers from PING, Callaway, COBRA and Mizuno all appeared within a few weeks, and Callaway and COBRA made headlines for putting <b>3D printing</b> into their drivers.</p>" + \
"<p>For senior golfers the real question is simple: <b>\"Should I buy a discounted 2026 driver now, or wait for the new ones?\"</b> This guide picks out the listed models aimed at slower swings, slices and lighter weights, and compares them with the 2026 drivers you can buy today, with prices checked today (each with its source and check date). None of the new clubs has been tested yet, so we stick to <b>what has been reported</b> and label guesses as guesses.</p>" + \
"<h2>1. 2027 drivers on the USGA list at a glance</h2>" + \
list_table(False) + \
"<h2>2. What's changing, brand by brand</h2>" + \
"<h3>PING G450 — the line seniors know best</h3>" + \
"<p>The G440's successor, the G450, comes in three full-size drivers, MAX, LST and SFT, plus a 13° mini driver called the <b>MiniMax</b>. GolfWRX describes the MAX as built for maximum forgiveness and stability, the SFT as a slice-correction option with internal draw bias, and the LST as made for faster swings. The new technology is a <b>FASTFLEX</b> sole slot, which Golf Digest says appears similar to TaylorMade's Speed Pocket and Mizuno's Cortech Chamber and notes that slots like these help recreational golfers on mishits. Tyrrell Hatton won the DP World Tour Championship with a 9° G450 LST driver and a 21° G450 Max 7-wood in the bag (Golf Digest).</p>" + \
"<h3>Callaway Quantum 2 — watch the lightweight 'Max Fast'</h3>" + \
"<p>Quantum 2 has six models: Max, Max D, Max Fast, TD, TD Max and Nirvana TD. MyGolfSpy calls the <b>Max Fast the lightweight option</b> and the Max D draw-biased. No source gives the Max Fast's weight yet. The face keeps the layered titanium, poly-mesh and carbon Tri-Force design, and the Nirvana TD head is marked '3D printed unibody.'</p>" + \
"<h3>COBRA SVT — a 3D-printed titanium face</h3>" + \
"<p>The COBRA SVT's headline is a <b>face that is itself 3D-printed titanium</b> (Golf Digest). Reading the USGA photos, MyGolfSpy identified four models: LS (low spin), X (core), K (likely max forgiveness) and D (likely draw). Golf Business News, however, reports that COBRA hasn't detailed the individual models yet, so wait for the launch before relying on those roles.</p>" + \
"<h3>Mizuno JPX One Max — more forgiveness</h3>" + \
"<p>The JPX One, which won the 2026 hybrid and fairway tests, gets a more forgiving <b>Max</b> line. The driver uses a Nanoalloy face and a rear weight port; the fairways are listed as 3, 5, 7 and 9 woods plus a 16.5° 4-wood, and the hybrids in 19, 22, 25 and 28° (right-handed). A 7- and 9-wood make it a natural fit for senior set-building; see our <a href='/blog/senior-7-wood-9-wood'>7-wood and 9-wood guide</a>.</p>" + \
"<h3>MAJESTY Royale 2027 — a light Japanese driver many Korean seniors know</h3>" + \
"<p>Japanese brand MAJESTY's 2027 Royale driver adds the line's first <b>adjustable hosel, with 8 settings</b> (9.5–11.5°). Club weight is 282 g (R, R2) to 290 g (S), on a 42–49 g LV570B stock shaft. "+MJD(False)+". US retailer TourSpecGolf says it will carry the line but gives no US date. In the same article it pitches the Royale at golfers who still have some speed and points slower swingers to the Prestigio.</p>" + \
"<h2>3. Buy the 2026 model now, or wait for 2027?</h2>" + \
"<p>Here are the 2026 drivers that pair with each 2027 successor. Each price was checked today (2026-12-10) on a retailer or maker page, with the source and date beside it.</p>" + \
swap_table(False) + \
"<p>For how these 2026 drivers actually scored at slower swing speeds, see our <a href='/blog/slow-swing-drivers-2026'>drivers for swing speeds under 90 mph</a>, built on MyGolfSpy's data.</p>" + \
"<h2>4. Waiting vs. buying now: pros and cons</h2>" + \
TN(["", "Wait for a 2027 driver", "Buy a 2026 driver now"], [
 ["<b>Pros</b>", "Get the new tech first (sole slots, 3D-printed faces, lightweight models) · choose after demos and test results", "Sale prices below the original (see section 3) · choose from existing test data · ready for spring"],
 ["<b>Cons</b>", "No price or date yet · few discounts right after launch · nobody knows the real performance gain yet", "It becomes 'last year's model' once the successor launches · popular specs (senior flex, left-handed) can sell out"]]) + \
"<h2>5. Pros and cons by model (2026 senior options you can buy now)</h2>" + \
card("PING", "G440 MAX Driver", P("gm", False), "The predecessor of the 2027 G450 MAX: PING's forgiveness-first core driver.",
     ["Scored 8.9 in MyGolfSpy's under-90 mph test (<a href='/blog/slow-swing-drivers-2026'>slow-swing driver guide</a>)", "PING's fitting data makes it easy to dial in, even after the successor arrives"],
     ["No FASTFLEX sole slot (that's new on the G450)", "Premium shaft options cost much more (per 2nd Swing's listings)"],
     "Golfers who put forgiveness first", ko=False) + \
card("Callaway", "Quantum Max Driver", P("qm", False), "The predecessor of the 2027 Quantum 2 Max: the forgiving model of the 2026 line.",
     ["Same Tri-Force face family as Quantum 2", "New-club price has dropped since launch (price and source above)"],
     ["If you want a dedicated lightweight model, the Quantum 2 Max Fast may be worth waiting for"],
     "Golfers who want a balanced, forgiving driver at a sale price", ko=False) + \
card("COBRA", "OPTM MAX-D Driver", P("om", False), "COBRA's draw-biased 2026 driver, and the lowest checked price here.",
     ["Lowest checked new-club price", "Draw bias suits golfers who slice"],
     ["The 3D-printed face arrives with the 2027 SVT", "Not for golfers who hook the ball"],
     "Slicers on a budget", ko=False) + \
card("Mizuno", "JPX ONE Driver", P("jx", False), "Mizuno's 2026 driver with a Nanoalloy face. The 2027 JPX One Max adds a more forgiving version.",
     ["On sale on Mizuno's own store (price and source above)", "A brand many Korean golfers already know"],
     ["The configuration on Mizuno's store uses a Tensei 1K Black 65 shaft in S or X, heavy for slower swings", "The easier 'Max' version is a 2027 model"],
     "Golfers with some speed (slower swingers may prefer to wait for the JPX One Max)", ko=False) + \
"<h2>6. Who each option suits</h2>" + \
TN(["If you...", "Try", "Why"], [
 ["need a new driver before spring", "A 2026 model (G440 MAX, Quantum Max, OPTM MAX-D)", "Test data exists, and they're on sale"],
 ["need a lighter driver", "Wait for the Quantum 2 Max Fast, or look at MAJESTY", "New lightweight models are coming"],
 ["fight a slice", "OPTM MAX-D now, or wait for the G450 SFT / Quantum 2 Max D", "Draw-biased designs"],
 ["find the driver hard to hit (frequent OB)", "Wait for the G450 MiniMax", "A 13° mini driver"],
 ["want the newest tech first", "COBRA SVT, Quantum 2", "3D-printed construction"]]) + \
B.check([
 "<b>Check your swing first:</b> loft, shaft weight and flex matter more than the model year. Use the driver calculator below to see which specs fit your head speed.",
 "<b>Go higher on loft:</b> with a slower swing, 10.5° or 12° launches more easily than 9°. The G450 MAX is listed with a 12° option.",
 "<b>New clubs rarely start discounted:</b> fresh launches usually sell at full price. If that's a stretch, compare 2026 sale prices or used clubs.",
 "<b>Consider a mini driver:</b> if the driver always feels like a struggle, a mini driver can be an alternative. See the <a href='/blog/black-friday-2026-clubs'>mini driver section</a> of our Black Friday guide."]) + \
"<h3>Check prices on the 2026 drivers in this guide</h3>" + B.picks([
 ("Forgiveness", "PING G440 MAX Driver", "Predecessor of the G450 MAX."),
 ("Sale price", "Callaway Quantum Max Driver", "Predecessor of the Quantum 2 Max."),
 ("Slice & budget", "Cobra OPTM MAX-D Driver", "Draw bias, lowest checked price."),
 ("Mizuno", "Mizuno JPX ONE Driver", "Nanoalloy face.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price. 2027 model details come from the USGA list and press reports and may change once the makers announce them.</p>"

P_ = dict(file="blog-2027-drivers-seniors.html", bg="drv27", calc="driver", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="신제품 · 드라이버", cat_en="New gear & drivers",
 title_ko="2027 신형 드라이버 미리보기: 시니어는 지금 살까, 기다릴까?",
 title_en="2027 drivers on the USGA list: what seniors should know before buying",
 desc_ko="USGA 적합 리스트에 오른 PING G450, Callaway Quantum 2, COBRA SVT, Mizuno JPX One Max, MAJESTY Royale 2027 정리와 지금 살 수 있는 2026 드라이버의 출처를 단 미국 가격.",
 desc_en="PING G450, Callaway Quantum 2, COBRA SVT, Mizuno JPX One Max and MAJESTY Royale 2027 from the USGA list, plus sourced US prices on the 2026 drivers you can buy now.",
 sub_ko="11월 USGA 리스트에 2027 드라이버가 대거 등장했습니다. 시니어에게 맞는 모델과 지금 할인 중인 2026 모델을 비교했습니다.",
 sub_en="A wave of 2027 drivers hit the USGA list in November. Here are the senior-friendly ones, and the 2026 models on sale now.",
 cta_ko=("내 스윙에 맞는 드라이버 찾기","드라이버 거리와 미스 방향을 넣으면 로프트·샤프트·모델을 추천합니다.","드라이버 계산기 열기"),
 cta_en=("Find the driver that fits your swing","Enter your driver distance and usual miss for loft, shaft and model picks.","Open the driver calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("GolfWRX — PING G450 drivers hit conforming list along with new mini driver contender (2026-11-02)","https://golfwrx.com/788944/ping-g450-drivers-hit-conforming-list-along-with-new-mini-driver-contender/"),
  ("MyGolfSpy — PING G450 Drivers Hit The USGA List And One Is A Mini","https://mygolfspy.com/news-opinion/ping-g450-drivers-hit-the-usga-list-and-one-of-them-is-a-mini/"),
  ("Golf Digest — Tyrrell Hatton and the PING G450 driver (2026-11-17)","https://www.golfdigest.com/post/tyrrell-hatton-ping-g450-driver-tour-launch-dp-world"),
  ("MyGolfSpy — Callaway Goes All-In On 3D Printing With Six New Quantum 2 Drivers (2026-11-30)","https://mygolfspy.com/news-opinion/callaway-goes-all-in-on-3d-printing-with-six-new-quantum-2-drivers/"),
  ("Golf Digest — 3D-printed drivers: Callaway Quantum 2 and Cobra SVT on the USGA list (2026-11-30)","https://www.golfdigest.com/story/3d-printed-drivers-callaway-quantum-2-cobra-svt-usga-conforming-list"),
  ("MyGolfSpy — COBRA's SVT Driver Has A 3D-Printed Face","https://mygolfspy.com/news-opinion/cobras-svt-driver-has-a-3d-printed-face-heres-what-we-know-so-far/"),
  ("Golf Business News — Cobra takes 3D printing into driver faces with new SVT range (2026-11-30)","https://golfbusinessnews.com/news/new-products/cobra-takes-3d-printing-into-driver-faces-with-new-svt-range/"),
  ("MyGolfSpy — New GTS Hybrids, Mizuno Max and Srixon Blade: What The USGA List Just Revealed (2026-11-17)","https://mygolfspy.com/news-opinion/new-gts-hybrids-mizuno-max-and-srixon-blade-what-the-usga-list-just-revealed/"),
  ("TourSpecGolf — 2027 MAJESTY Royale (specs, Japan on-sale date; checked 2026-12-10)",U["mj"]),
  ("2nd Swing — Callaway Quantum Max Driver (price checked 2026-12-10)",U["qm"]),
  ("2nd Swing — Ping G440 MAX Driver (price checked 2026-12-10)",U["gm"]),
  ("COBRA — OPTM MAX-D Driver (price checked 2026-12-10)",U["om"]),
  ("Mizuno USA — JPX ONE Driver, Tensei Black (price checked 2026-12-10)",U["jx"])])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
