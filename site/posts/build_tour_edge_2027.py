import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["te27"] = "radial-gradient(120% 120% at 80% 0%,#3a4f6a 0%,#1a2a3f 55%,#0a1422 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-24"

# ---- pages actually opened on 2026-12-24 (owner rule 2026-11-24: every price / release timing has its own source + check date)
U = dict(
 ls="https://www.pgatoursuperstore.com/2027-exotics-lite-steel-irons/2000000066690.html",
 lg="https://www.pgatoursuperstore.com/2027-exotics-lite-graphite-irons/2000000066687.html",
 dr="https://www.pgatoursuperstore.com/2027-exotics-max-2.0-driver/2000000066677.html",
 pr="https://www.firstcallgolf.com/industry-news/release/2026-12-15/tour-edge-introduces-three-new-performance-irons-to-the-exotics-series",
)
def S(k, ko):
    lab = ("Tour Edge 보도자료" if ko else "Tour Edge release") if k == "pr" else "PGA TOUR Superstore"
    return B.src(lab, U[k], ko, D)
PRICE = {  # PGA TOUR Superstore shows a range per page; it does not say which set makeup maps to which price
 "ls": ("스틸 $689.99~$799.99", "steel $689.99–$799.99"),
 "lg": ("그래파이트 $779.99~$899.99", "graphite $779.99–$899.99"),
 "dr": ("$499.99", "$499.99"),
}
def P(k, ko=True): return PRICE[k][0 if ko else 1] + S(k, ko)
def PP(a, c, ko=True): return P(a, ko) + "<br>" + P(c, ko)
MSRP = {  # 7-piece set prices in Tour Edge's own launch release
 "h": ("7개 세트 스틸 $949.99 / 그래파이트 $1,049.99", "7-piece set: $949.99 steel / $1,049.99 graphite"),
 "m": ("7개 세트 스틸 $799.99 / 그래파이트 $899.99", "7-piece set: $799.99 steel / $899.99 graphite"),
}
NA = ("이번 확인에서 판매점 페이지를 열지 못해 적지 않음", "store page not opened in this check, so not listed")
def M(k, ko=True): return MSRP[k][0 if ko else 1] + S("pr", ko)
SHIP = lambda ko: ("예약 주문, '2027-01-14 이후 발송' 표시" if ko else "pre-order, marked 'ships after 01/14/2027'") + S("ls", ko)
RETAIL = lambda ko: ("예약 주문은 2026-12-15 시작, 매장 판매는 2027-01-15" if ko else "pre-orders from 2026-12-15, retail on 2027-01-15") + S("pr", ko)

def spec_table(ko):
    H = ["", "Exotics Lite", "Exotics Max 2.0", "Exotics HB"]
    if ko:
        rows = [
         ["분류", "경량·고탄도 (느린 스윙)", "게임 임프루브먼트", "플레이어스 디스턴스"],
         ["7번 로프트", "<b>29°</b>", "27.5°", "31°"],
         ["로프트 범위", "5번 23° ~ SW 54°", "4번 19° ~ SW 56°", "4번 22° ~ AW 50°"],
         ["헤드 구성", "5~PW, AW, SW", "4~PW, AW, GW, SW", "4~PW, AW"],
         ["무게", "Max 2.0보다 약 7%·28g 가벼움, 스윙웨이트 D0", "—", "—"],
         ["기본 스틸", "KBS Max MT85 (R, S)", "KBS Tour Lite (R, S)", "Dynamic Gold Mid 100 / 115"],
         ["기본 그래파이트", "Fujikura Ventus (White 5L·5A·5R 등)", "Fujikura Ventus (동일)", "Fujikura Ventus (동일)"],
         ["그립", "Tour Velvet 360 Lite", "Tour Velvet 360", "Tour Velvet 360"],
         ["구조", "중공(속 빈) 헤드, 얕은 페이스, 오프셋", "Enhanced Pyramid Face, 낮고 뒤쪽 무게중심, 넓은 솔", "단조 1025 카본 바디 + 크롬몰리 페이스, 중공"],
        ]
        note = ("※ 출처: Tour Edge 발표 자료(FirstCallGolf 게재), MyGolfSpy, Golf Digest, Golf Monthly. 로프트는 Tour Edge 발표 로프트 표 기준이며 "
                "7번 로프트는 MyGolfSpy·Golf Monthly 기사와 일치합니다. 세 모델 모두 진동을 줄이는 TPU 소재 'VIBRCOR'가 헤드 안에 들어갑니다. "
                "Tour Edge 발표는 Lite·HB를 오른손 전용으로 적었지만 PGA TOUR Superstore의 Lite 페이지에는 왼손 선택지가 보여, 왼손잡이는 주문 전에 꼭 확인하세요.")
    else:
        rows = [
         ["Category", "Lightweight, high launch (slower swings)", "Game-improvement", "Player's distance"],
         ["7-iron loft", "<b>29°</b>", "27.5°", "31°"],
         ["Loft range", "5-iron 23° to SW 54°", "4-iron 19° to SW 56°", "4-iron 22° to AW 50°"],
         ["Heads offered", "5-PW, AW, SW", "4-PW, AW, GW, SW", "4-PW, AW"],
         ["Weight", "About 7% / 28 g lighter than Max 2.0; D0 swing weight", "—", "—"],
         ["Stock steel", "KBS Max MT85 (R, S)", "KBS Tour Lite (R, S)", "Dynamic Gold Mid 100 / 115"],
         ["Stock graphite", "Fujikura Ventus (White 5L, 5A, 5R and more)", "Fujikura Ventus (same)", "Fujikura Ventus (same)"],
         ["Grip", "Tour Velvet 360 Lite", "Tour Velvet 360", "Tour Velvet 360"],
         ["Build", "Hollow head, shallow face, offset", "Enhanced Pyramid Face, low and rearward CG, wide sole", "Forged 1025 carbon body, chromoly face, hollow"],
        ]
        note = ("Sources: Tour Edge's launch release (via FirstCallGolf), MyGolfSpy, Golf Digest, Golf Monthly. Lofts follow Tour Edge's loft chart; the "
                "7-iron lofts match MyGolfSpy and Golf Monthly. All three have VIBRCOR, a TPU insert inside the head that damps vibration. "
                "Tour Edge's release lists the Lite and HB as right-handed only, but PGA TOUR Superstore's Lite pages show a left-hand option, so lefties should confirm before ordering.")
    return TN(H, rows) + SM.format(note)

def price_table(ko):
    H = ["모델", "Tour Edge 발표가", "PGA TOUR Superstore (예약가 범위)"] if ko else ["Model", "Tour Edge list price", "PGA TOUR Superstore (pre-order range)"]
    rows = [
     ["<b>Exotics Lite</b>", M("m", ko), PP("ls", "lg", ko)],
     ["<b>Exotics Max 2.0</b>", M("m", ko), NA[0 if ko else 1]],
     ["<b>Exotics HB</b>", M("h", ko), NA[0 if ko else 1]],
    ]
    n = ("※ PGA TOUR Superstore는 페이지마다 가격을 범위로만 보여 주고, 어떤 세트 구성(예: 5~PW, 6~AW)이 어느 가격인지는 적지 않았습니다. "
         "장바구니에서 구성을 고르면 정확한 금액이 나옵니다. Max 2.0·HB는 이번에 판매점 가격을 확인하지 못해 Tour Edge 발표가만 적었습니다. 출시 직후라 할인가는 없었습니다.") if ko else \
        ("PGA TOUR Superstore shows only a price range on each page and doesn't say which set makeup (e.g. 5-PW or 6-AW) costs what; "
         "pick the makeup to see the exact amount. Max 2.0 and HB store prices were not checked this time, so only Tour Edge's list prices are shown for them. No sale prices were shown at launch.")
    return TN(H, rows) + SM.format(n)

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("느린 스윙이라면:")+"Exotics Lite — Max 2.0보다 약 28g 가볍고 7번 로프트가 29°로 세 모델 중 공을 띄우기 쉬운 쪽입니다.",
 b("거리·관용성 균형:")+"Exotics Max 2.0 — 7번 27.5°의 게임 임프루브먼트. MyGolfSpy 비교 시타에서 HB보다 15~17야드 더 날아갔습니다.",
 b("출시:")+RETAIL(True)+"."]) + \
"<p>Tour Edge는 MyGolfSpy가 2026년 '올해의 회사(Company of the Year)'로 뽑은 브랜드입니다. 같은 해 시니어·초중급용 Hot Launch Max D 아이언이 슈퍼 게임 임프루브먼트 부문 정확도 1위를 했고, Exotics Max 드라이버도 상위권에 들었습니다. 그 Tour Edge가 12월 15일 <b>2027년형 Exotics 아이언 3종(HB, Max 2.0, Lite)</b>을 발표했습니다.</p>" + \
"<p>세 모델은 이름은 비슷해도 대상 골퍼가 완전히 다릅니다. MyGolfSpy는 이 라인업을 \"한 가족, 세 가지 다른 역할\"이라고 표현했습니다. 이 글에서는 특히 <b>스윙이 느려진 시니어 골퍼</b> 입장에서 어떤 모델을 봐야 하는지, 로프트·무게·샤프트 차이와 오늘(2026-12-24) 직접 확인한 미국 가격(출처·확인일 표시)을 정리했습니다.</p>" + \
"<h2>1. 세 모델 한눈에 비교</h2>" + spec_table(True) + \
"<p>먼저 눈여겨볼 점은 <b>7번 아이언 로프트</b>입니다. 같은 '7번'이라도 Max 2.0은 27.5°, Lite는 29°, HB는 31°입니다. 로프트가 낮을수록 같은 스윙에서 거리는 늘지만 공을 띄우기는 어려워집니다. 그래서 <b>7번 거리 숫자만으로 모델을 비교하면 안 됩니다.</b> Max 2.0이 HB보다 멀리 나가는 이유의 상당 부분은 로프트 차이입니다.</p>" + \
"<h2>2. 미국 가격과 출시일 (출처·확인일 표시)</h2>" + \
"<p>세 모델 모두 지금은 예약 주문 상태입니다. PGA TOUR Superstore의 Lite 페이지에는 " + SHIP(True) + "가 붙어 있습니다.</p>" + price_table(True) + \
"<h2>3. 모델별 장단점</h2>" + \
card("Tour Edge", "Exotics Lite Irons", PP("ls", "lg", True),
     "느린~중간 스윙 스피드 골퍼를 위해 가볍게 만든 고탄도 아이언입니다. Tour Edge와 MyGolfSpy 모두 X725 후속, 높은 탄도와 슬라이스 완화를 목표로 한다고 설명합니다.",
     ["Max 2.0보다 약 7%(28g) 가볍고 스윙웨이트 D0 — 같은 힘으로 더 빠르게 휘두르기 쉬움",
      "Golf Monthly 시타(7번 29°): 볼 스피드 129.4mph, 캐리 188.6야드, 발사각 17.7°, 최고 높이 114.2피트, 스핀 5,246rpm",
      "Golf Monthly: 빗맞아도 헤드가 덜 비틀리고 잔디에서 쉽게 쓸어 친다",
      "그래파이트에 Ventus White 5L·5A(시니어)·5R 선택지"],
     ["Golf Monthly: 하이브리드 같은 헤드 모양이 모두의 취향은 아님",
      "원래 공을 높이 치는 사람에게는 탄도가 과할 수 있음 (Golf Monthly)",
      "Golf Monthly 숫자는 리뷰어 한 명의 실내 측정이며 클럽 스피드가 공개되지 않음 — 시니어 평균보다 빠른 스윙일 가능성"],
     "7번 아이언 거리가 줄었고, 공이 낮게 뜨거나 슬라이스가 나는 시니어") + \
card("Tour Edge", "Exotics Max 2.0 Irons", M("m", True),
     "Tour Edge가 '정확도를 잃지 않으면서 더 멀리'를 내세운 게임 임프루브먼트 아이언입니다. 4번부터 SW까지 10개 헤드가 있어 웨지까지 맞추기 쉽습니다.",
     ["MyGolfSpy 비교 시타: HB보다 캐리 15~17야드 더 나감, 높은 탄도와 약 45° 강하각",
      "넓은 솔과 낮고 뒤쪽에 있는 무게중심(MOI+ 설계)",
      "Tour Edge 발표 기준 오른손·왼손 모두 생산"],
     ["7번 27.5°로 로프트가 강한 편 — 스윙이 느리면 롱아이언이 잘 안 뜰 수 있음",
      "MyGolfSpy: 예상보다는 스핀이 있었지만 HB보다 스핀이 적음"],
     "헤드스피드가 아직 평균 정도이고, 거리와 관용성을 함께 원하는 분") + \
card("Tour Edge", "Exotics HB Irons", M("h", True),
     "단조 카본 바디에 중공 구조를 넣은 플레이어스 디스턴스 아이언으로, 2024년 C725의 후속입니다. 세 모델 중 헤드가 가장 작고 탑라인이 가장 얇습니다(GOLF.com).",
     ["단조 바디의 타감과 중공 구조의 거리를 함께 노린 모델",
      "7번 31°로 로프트가 가장 약해 같은 번호 대비 탄도가 높게 설계",
      "Tour Edge의 단조 CB·MB 아이언과 섞어 쓰기 좋게 설계"],
     ["세 모델 중 가장 비쌈",
      "작은 헤드 — 빗맞은 샷 관용성은 Lite·Max 2.0보다 낮을 가능성이 큼",
      "시니어·초보자보다는 중·저 핸디캡 골퍼용"],
     "스윙 스피드가 있고 작은 헤드를 선호하는 중·저 핸디캡 골퍼") + \
"<h2>4. 시니어 골퍼라면 이렇게 고르세요</h2>" + \
TN(["이런 분이라면", "추천", "이유"], [
 ["7번 거리가 많이 줄었고 공이 잘 안 뜬다", "Exotics Lite (그래파이트)", "가장 가볍고, 7번 29°로 띄우기 쉬움"],
 ["슬라이스가 자주 난다", "Exotics Lite", "오프셋·고탄도, 슬라이스 완화를 목표로 설계"],
 ["헤드스피드가 아직 평균 정도, 관용성도 중요", "Exotics Max 2.0", "넓은 솔·낮은 무게중심, 거리 우위"],
 ["왼손잡이", "Exotics Max 2.0", "Tour Edge 발표 기준 왼손 생산 확인"],
 ["타감·작은 헤드 선호, 스윙 빠름", "Exotics HB", "단조 바디, 플레이어스 디스턴스"]]) + \
B.check([
 "<b>샤프트 무게가 먼저:</b> 헤드가 아무리 가벼워도 무거운 스틸 샤프트를 쓰면 효과가 줄어듭니다. 스윙이 느리면 Lite의 그래파이트(Ventus White 5A 등)부터 시타해 보세요.",
 "<b>세트 구성 확인:</b> Lite는 4번이 없고 5번부터 시작합니다. 5번도 어렵다면 하이브리드로 바꾸세요 — <a href='/blog/senior-hybrids-2026'>시니어 하이브리드 비교</a> 참고.",
 "<b>지금 살까, 기다릴까:</b> 2027년형은 아직 예약 단계라 할인이 없습니다. 예산이 중요하면 2026년형 Hot Launch Max D 같은 이전 모델도 함께 비교해 보세요 — <a href='/blog/forgiving-irons-seniors-2026'>관용성 아이언 상위 6종</a>.",
 "<b>드라이버도 함께 나왔습니다:</b> 같은 시기 Exotics Max 2.0 드라이버(" + P("dr", True) + ")도 예약 판매 중입니다. 18g 이동식 무게추로 드로우·중립·페이드를 바꿀 수 있고, 로프트는 9°·10.5°·12°입니다."]) + \
"<h3>이 글에서 다룬 클럽 가격 보기</h3>" + B.picks([
 ("느린 스윙", "Tour Edge Exotics Lite Irons", "가볍고 잘 뜨는 2027 신형."),
 ("거리·관용성", "Tour Edge Exotics Max 2.0 Irons", "7번 27.5° 게임 임프루브먼트."),
 ("단조 타감", "Tour Edge Exotics HB Irons", "플레이어스 디스턴스."),
 ("드라이버", "Tour Edge Exotics Max 2.0 Driver", "18g 무게추, 12° 로프트까지.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 성능 숫자는 기사에 나온 테스트 값이며 내 스윙에서 똑같이 나온다는 뜻은 아닙니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("Slower swing?")+"Exotics Lite — about 28 g lighter than the Max 2.0, with a 29° 7-iron: the easiest of the three to launch.",
 b("Distance plus forgiveness:")+"Exotics Max 2.0 — a 27.5° 7-iron game-improvement iron that carried 15–17 yards past the HB in MyGolfSpy's side-by-side.",
 b("Release:")+RETAIL(False)+"."]) + \
"<p>Tour Edge was MyGolfSpy's 2026 Company of the Year. Its Hot Launch Max D iron finished first for accuracy in the super game-improvement test, and its Exotics Max driver finished near the top of the driver test. On December 15 the company announced <b>three 2027 Exotics irons: HB, Max 2.0 and Lite</b>.</p>" + \
"<p>The names are similar, but each iron is built for a different golfer; MyGolfSpy called the lineup one family with three very different jobs. This guide looks at them from the point of view of a <b>senior golfer whose swing has slowed down</b>: loft, weight and shaft differences, and US prices we checked today (2026-12-24), each with its source and check date.</p>" + \
"<h2>1. The three irons at a glance</h2>" + spec_table(False) + \
"<p>Look at the <b>7-iron loft</b> first. The Max 2.0's 7-iron is 27.5°, the Lite's 29° and the HB's 31°. Lower loft adds distance at the same swing speed but makes the ball harder to launch, so <b>don't compare 7-iron distances alone.</b> Much of the Max 2.0's distance edge over the HB comes from loft.</p>" + \
"<h2>2. US prices and release date (sourced, with check dates)</h2>" + \
"<p>All three are pre-order only right now. The PGA TOUR Superstore Lite pages are " + SHIP(False) + ".</p>" + price_table(False) + \
"<h2>3. Pros and cons by model</h2>" + \
card("Tour Edge", "Exotics Lite Irons", PP("ls", "lg", False),
     "A lightweight, high-launch iron for slow to moderate swing speeds. Tour Edge and MyGolfSpy describe it as the X725's successor, aimed at a higher flight and less slice.",
     ["About 7% (28 g) lighter than the Max 2.0 with a D0 swing weight, so it's easier to swing faster with the same effort",
      "Golf Monthly test (29° 7-iron): 129.4 mph ball speed, 188.6 yd carry, 17.7° launch, 114.2 ft peak height, 5,246 rpm spin",
      "Golf Monthly: twists less on off-center hits and sweeps off the turf easily",
      "Graphite options include Ventus White 5L, 5A (senior) and 5R"],
     ["Golf Monthly: the hybrid-like head shape won't suit everyone",
      "Golfers who already hit it high may get too much height (Golf Monthly)",
      "Golf Monthly's numbers are one reviewer indoors with no club speed given — likely faster than a typical senior swing"],
     "Seniors whose 7-iron has lost yards and who launch it low or slice", ko=False) + \
card("Tour Edge", "Exotics Max 2.0 Irons", M("m", False),
     "Tour Edge's game-improvement iron, pitched as more distance without giving up accuracy. Ten heads from 4-iron to SW make it easy to match the wedges.",
     ["MyGolfSpy side-by-side: carried 15–17 yards past the HB, with high launch and a descent angle around 45°",
      "Wide sole and a low, rearward CG (MOI+ design)",
      "Made in right- and left-handed versions per Tour Edge"],
     ["Strong 27.5° 7-iron — long irons may not launch well for slower swings",
      "MyGolfSpy: spun less than the HB, though more than expected"],
     "Golfers with roughly average speed who want distance and forgiveness together", ko=False) + \
card("Tour Edge", "Exotics HB Irons", M("h", False),
     "A player's distance iron with a forged carbon body and hollow construction, replacing 2024's C725. It has the smallest head and thinnest topline of the three (GOLF.com).",
     ["Aims for forged feel with hollow-body distance",
      "Weakest 7-iron loft (31°) of the three for a higher flight at the same number",
      "Designed to blend with Tour Edge's forged CB and MB irons"],
     ["The most expensive of the three",
      "Smaller head — likely less forgiving on mishits than the Lite or Max 2.0",
      "Built for mid-to-low handicaps rather than seniors or beginners"],
     "Mid-to-low handicappers with speed who like a compact head", ko=False) + \
"<h2>4. How a senior golfer should choose</h2>" + \
TN(["If you...", "Try", "Why"], [
 ["have lost a lot of 7-iron distance and struggle to launch", "Exotics Lite (graphite)", "Lightest, and the 29° 7-iron launches easily"],
 ["slice often", "Exotics Lite", "Offset and high launch, built to reduce a slice"],
 ["still have about average speed and want forgiveness", "Exotics Max 2.0", "Wide sole, low CG, distance edge"],
 ["play left-handed", "Exotics Max 2.0", "Left-handed version confirmed in Tour Edge's release"],
 ["like a compact head and swing fast", "Exotics HB", "Forged body, player's distance"]]) + \
B.check([
 "<b>Shaft weight first:</b> a light head can't help much on a heavy steel shaft. With a slower swing, start by testing the Lite in graphite (Ventus White 5A, for example).",
 "<b>Check the set makeup:</b> the Lite has no 4-iron and starts at the 5. If the 5 is hard too, swap it for a hybrid — see our <a href='/blog/senior-hybrids-2026'>senior hybrids comparison</a>.",
 "<b>Buy now or wait?</b> The 2027 irons are pre-order only, with no discounts. If budget matters, compare last year's models such as the Hot Launch Max D — see <a href='/blog/forgiving-irons-seniors-2026'>the six most forgiving irons of 2026</a>.",
 "<b>A new driver too:</b> the Exotics Max 2.0 driver (" + P("dr", False) + ") is on pre-order as well, with an 18 g sliding weight for draw, neutral or fade and 9°, 10.5° or 12° lofts."]) + \
"<h3>Check prices on clubs in this guide</h3>" + B.picks([
 ("Slower swings", "Tour Edge Exotics Lite Irons", "Light, high-launch 2027 set."),
 ("Distance + forgiveness", "Tour Edge Exotics Max 2.0 Irons", "27.5° 7-iron game-improvement."),
 ("Forged feel", "Tour Edge Exotics HB Irons", "Player's distance."),
 ("Driver", "Tour Edge Exotics Max 2.0 Driver", "18 g weight, up to 12° loft.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price. Performance numbers are test results reported in the articles, not a promise for your swing.</p>"

P_ = dict(file="blog-tour-edge-exotics-irons-2027.html", bg="te27", calc="iron", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="시니어 · 아이언", cat_en="Seniors & irons",
 title_ko="Tour Edge 2027 Exotics 아이언 3종 비교: 느린 스윙엔 Lite, 거리엔 Max 2.0",
 title_en="Tour Edge Exotics 2027 irons: HB vs Max 2.0 vs Lite for slower swings",
 desc_ko="2027 Tour Edge Exotics HB·Max 2.0·Lite 아이언의 로프트·무게·샤프트 비교, 시니어에게 맞는 모델, 출처를 단 미국 가격과 출시일.",
 desc_en="Tour Edge's 2027 Exotics HB, Max 2.0 and Lite irons compared: lofts, weight, shafts, which suits slower swings, and sourced US prices and release date.",
 sub_ko="이름은 비슷하지만 대상이 다른 세 아이언. 스윙이 느려진 시니어는 어떤 것을 봐야 할까요?",
 sub_en="Three irons with similar names and very different jobs. Here's which one fits a slower swing.",
 cta_ko=("내 스윙에 맞는 아이언 찾기","7번 아이언 거리와 미스 방향을 넣으면 헤드 종류·샤프트·모델을 추천합니다.","아이언 계산기 열기"),
 cta_en=("Find the irons that fit your swing","Enter your 7-iron distance and usual miss for head type, shaft and model picks.","Open the iron calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("Tour Edge launch release: three new Exotics irons (FirstCallGolf, 2026-12-15) — lofts, shafts, list prices, dates", U["pr"]),
  ("MyGolfSpy — Tour Edge Exotics 2027: One Iron Family, Three Very Different Jobs","https://mygolfspy.com/news-opinion/tour-edge-exotics-2027-one-iron-family-three-very-different-jobs/"),
  ("Golf Digest — Tour Edge Exotics HB, Max 2.0, Lite: what you need to know","https://www.golfdigest.com/story/tour-edge-exotics-hb-max-2-0-lite-what-you-need-to-know"),
  ("Golf Monthly — Tour Edge Exotics Lite iron review","https://www.golfmonthly.com/reviews/irons/tour-edge-exotics-lite-iron-review"),
  ("GOLF.com — Tour Edge adds 3 new models to Exotics family of irons","https://golf.com/gear/irons/tour-edge-adds-3-new-models-exotics-family-irons/"),
  ("MyGolfSpy — The 10 Biggest Golf Equipment Surprises Of 2026","https://mygolfspy.com/news-opinion/the-10-biggest-golf-equipment-surprises-of-2026/"),
  ("MyGolfSpy — Editor's Choice Awards 2026 (Company of the Year)","https://mygolfspy.com/news-opinion/editors-choice-awards-2026/"),
  ("PGA TOUR Superstore — 2027 Exotics Lite Steel Irons (price checked 2026-12-24)",U["ls"]),
  ("PGA TOUR Superstore — 2027 Exotics Lite Graphite Irons (price checked 2026-12-24)",U["lg"]),
  ("PGA TOUR Superstore — 2027 Exotics Max 2.0 Driver (price checked 2026-12-24)",U["dr"])])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
