import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other senior guides
B.HERO_BG["mini"] = "radial-gradient(120% 120% at 80% 0%,#4a3a6a 0%,#241a3b 55%,#110b1e 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-31"

# ---- pages actually opened on 2026-12-31 (owner rule 2026-11-24: every price / release-timing statement has its own source + check date)
U = dict(
 r7="https://www.2ndswing.com/taylormade-r7-quad-mini-driver",
 gts="https://www.titleist.com/product/gts300-mini-driver/683C.html",
 qm="https://www.callawaygolf.com/product/drivers-2026-quantum-mini",
 kt="https://www.cobragolf.com/products/king-tec-mini-driver",
 ex="https://www.golfdiscount.com/collections/mini-drivers/products/tour-edge-exotics-mini-driver-2026",
 pin="https://www.pinhighsupply.com/pages/2027-release-tracker",
 pinb="https://www.pinhighsupply.com/blogs/news/best-new-golf-clubs-2027-release-dates-prices",
)
LAB = {"r7": "2nd Swing", "gts": "Titleist", "qm": "Callaway", "kt": "COBRA", "ex": "Golf Discount",
       "pin": "Pin High 2027 Release Tracker", "pinb": "Pin High"}
def S(k, ko): return B.src(LAB[k] + (" 공식" if ko and k in ("gts", "qm", "kt") else ""), U[k], ko, D)
PRICE = {
 "r7": ("새 제품 $399.99, 중고 $339.99부터", "new $399.99, used from $339.99"),
 "gts": ("$549", "$549"),
 "qm": ("$449.99 할인가(정가 $549.99)", "$449.99 sale (reg. $549.99)"),
 "kt": ("$479.00", "$479.00"),
 "ex": ("$399.99", "$399.99"),
}
def P(k, ko=True): return PRICE[k][0 if ko else 1] + S(k, ko)

def score_table(ko):
    H = ["모델", "MGS 종합", "거리", "정확도", "관용성", "MyGolfSpy 한 줄 평"] if ko else \
        ["Model", "MGS overall", "Distance", "Accuracy", "Forgiveness", "MyGolfSpy verdict"]
    rows = [
     ["<b>TaylorMade R7 Quad</b>", "8.9 (" + ("1위" if ko else "#1") + ")", "9.2", "8.9", "8.2",
      "가장 멀리. 대신 관용성은 약점" if ko else "Longest; forgiveness is the weak spot"],
     ["<b>Titleist GTS300</b>", "8.8 (" + ("2위" if ko else "#2") + ")", "8.9", "8.8", "8.5",
      "티·잔디 두 상황에서 가장 고른 성적" if ko else "Most consistent from tee and turf"],
     ["<b>Callaway Quantum Mini</b>", "8.7 (" + ("3위" if ko else "#3") + ")", "9.2", "8.8", "8.5",
      "R7 Quad와 같은 거리 점수" if ko else "Same distance score as the R7 Quad"],
     ["<b>COBRA KING TEC</b>", "—", "—", "—", "—",
      "관용성 최고·페어웨이(잔디)에서 최고" if ko else "Best for forgiveness and best off the fairway"],
     ["<b>Tour Edge Exotics Mini</b>", "—", "—", "—", "—",
      "가장 짧지만 '가장 플레이하기 좋은' 모델" if ko else "Shortest, but 'the most playable'"],
    ]
    note = ("※ 출처: MyGolfSpy Best Mini Drivers of 2026(6개 모델, 티·잔디 모두 측정, 거리 40%·정확도 35%·관용성 25%) 및 \"Mini Driver Off the Tee vs. Off the Fairway\". "
            "COBRA KING TEC와 Tour Edge Exotics Mini는 확인한 페이지에 세부 점수가 나와 있지 않아 '—'로 두었습니다.") if ko else \
           ("Source: MyGolfSpy Best Mini Drivers of 2026 (six models, hit from a tee and off turf; weighted 40% distance, 35% accuracy, 25% forgiveness) and \"Mini Driver Off the Tee vs. Off the Fairway.\" "
            "The pages we read don't show category scores for the COBRA KING TEC or Tour Edge Exotics Mini, so those cells are blank.")
    return B.table(H, rows) + SM.format(note)

def tee_turf_table(ko):
    H = ["6개 모델 평균", "잔디(페어웨이)", "티"] if ko else ["Average of all six", "Off the turf", "Off a tee"]
    rows = [
     ["클럽 스피드" if ko else "Club speed", "100.8 mph", "102.3 mph"],
     ["볼 스피드" if ko else "Ball speed", "143.5 mph", "146.1 mph"],
     ["발사각" if ko else "Launch angle", "10.7°", "13.3°"],
     ["스핀" if ko else "Spin", "3,345 rpm", "3,167 rpm"],
     ["최고 높이" if ko else "Peak height", "26.9 yd", "34.1 yd"],
     ["캐리" if ko else "Carry", "226.2 yd", "237.4 yd"],
     ["똑바른 샷 비율" if ko else "Straight shots", "55.8%", "51.8%"],
    ]
    return TN(H, rows) + SM.format("※ 출처: MyGolfSpy, \"Mini Driver Off the Tee vs. Off the Fairway: What The Data Shows\"(2026-09-29). 테스터 평균 클럽 스피드가 100mph 이상이라는 점에 주의하세요." if ko else
                                  "Source: MyGolfSpy, \"Mini Driver Off the Tee vs. Off the Fairway: What The Data Shows\" (2026-09-29). Note the testers averaged over 100 mph of club speed.")

def spec_table(ko):
    H = ["모델", "로프트", "길이", "헤드", "조절 기능", "미국 가격 (출처·확인일)"] if ko else \
        ["Model", "Lofts", "Length", "Head", "Adjustability", "US price (source, check date)"]
    rows = [
     ["<b>TaylorMade R7 Quad</b>", "13.5° " + ("(좌·우), 15.5°(우타만) 추가" if ko else "(LH and RH), 15.5° (RH only) added"), "—", "305cc",
      "무게추 4개(쿼드)" if ko else "Four-weight (quad) system", P("r7", ko)],
     ["<b>Titleist GTS300</b>", "13°", '43.5"', "305cc", "SureFit " + ("호젤·무게추 2개" if ko else "hosel, two weights"), P("gts", ko)],
     ["<b>Callaway Quantum Mini</b>", "11.5°, 13.5°", '44"', "340cc", "OptiFit 4 " + ("호젤(7단계)·앞뒤 무게" if ko else "hosel (7 settings), front/back weight"), P("qm", ko)],
     ["<b>COBRA KING TEC Mini</b>", "13.5° " + ("기본(11.5~15.5° 조절)" if ko else "stock (11.5–15.5° adjustable)"), '43.75"', "300cc",
      "FutureFit33 " + ("33가지·무게추 2개" if ko else "(33 settings), two weights"), P("kt", ko)],
     ["<b>Tour Edge Exotics Mini</b>", "11.5°, 13.5°", '43.75"', "280cc", "호젤 조절, 뒤 13g 고정 무게" if ko else "Adjustable hosel, fixed 13 g rear weight", P("ex", ko)],
    ]
    note = ("※ 사양은 각 제조사·판매점 페이지 기준입니다. R7 Quad 로프트는 MyGolfSpy의 2025-12-18 로프트 추가 기사, 길이는 확인한 페이지에 없어 '—'로 두었습니다. "
            "COBRA 페이지는 헤드 크기를 본문 303cc, 사양표 300cc로 다르게 적고 있어 사양표 값을 썼습니다. 일반 드라이버 헤드는 보통 460cc입니다.") if ko else \
           ("Specs come from each maker or retailer page. R7 Quad lofts are from MyGolfSpy's 2025-12-18 loft-options story; its length wasn't on the pages we read. "
            "COBRA's page lists the head as 303cc in the text and 300cc in the spec table; we used the spec table. A standard driver head is usually 460cc.")
    return TN(H, rows) + SM.format(note)

def choose_table(ko):
    if ko:
        return TN(["이런 분이라면", "고려할 모델", "이유"], [
         ["드라이버가 자꾸 크게 휜다", "Titleist GTS300, COBRA KING TEC", "관용성 8.5·관용성 최고 모델"],
         ["티샷도, 페어웨이 세컨드샷도 쓰고 싶다", "COBRA KING TEC, Titleist GTS300", "잔디 성적 최고·두 상황에서 가장 고름"],
         ["로프트가 높아야 공이 뜬다", "TaylorMade R7 Quad 15.5°(우타), COBRA KING TEC", "15.5° 옵션 또는 15.5°까지 조절"],
         ["거리를 최대한 지키고 싶다", "TaylorMade R7 Quad, Callaway Quantum Mini", "거리 점수 9.2"],
         ["예산이 중요하다", "Tour Edge Exotics Mini, R7 Quad 중고", "확인한 가격 중 가장 낮은 축"],
         ["드라이버 거리만 가장 중요하다", "미니 드라이버보다 일반 드라이버", "MyGolfSpy: 거리 최우선이면 대부분 일반 드라이버"]])
    return TN(["If you…", "Look at", "Why"], [
     ["spray your driver offline", "Titleist GTS300, COBRA KING TEC", "8.5 forgiveness; best for forgiveness"],
     ["want one club for the tee and the fairway", "COBRA KING TEC, Titleist GTS300", "Best off the turf; most consistent in both"],
     ["need loft to get the ball up", "TaylorMade R7 Quad 15.5° (RH), COBRA KING TEC", "15.5° head, or adjusts up to 15.5°"],
     ["want to keep as much distance as possible", "TaylorMade R7 Quad, Callaway Quantum Mini", "9.2 distance scores"],
     ["are on a budget", "Tour Edge Exotics Mini, used R7 Quad", "Lowest prices we checked"],
     ["care only about driver distance", "A regular driver, not a mini", "MyGolfSpy: distance-first golfers mostly stay with a driver"]])

METHOD_KO = ("<div class='note'><b>이 글을 만든 방법</b> 직접 시타하지 않았습니다. MyGolfSpy의 2026 미니 드라이버 테스트(6개 모델, 실내 론치 모니터)와 후속 데이터 기사, "
 "GolfWRX 회원 투표, Golf Digest의 GTS300 소개 기사를 읽고 정리했습니다. 가격과 사양은 2026-12-31 판매점·제조사 페이지에서 직접 확인했고, 가격마다 옆에 출처와 확인일을 달았습니다. "
 "'구매처 보기'·'다른 매장 가격' 버튼은 제휴 링크이며 추천 순서에는 영향을 주지 않습니다.</div>")
METHOD_EN = ("<div class='note'><b>How we made this guide</b> We did not hit these clubs ourselves. We read MyGolfSpy's 2026 mini driver test (six models, indoor launch monitor) and its follow-up data stories, "
 "the GolfWRX members' vote and Golf Digest's GTS300 launch story. Prices and specs were checked on retailer and maker pages on 2026-12-31, with the source and date next to every price. "
 "The 'Check price' and 'Compare price' buttons are affiliate links; they don't change our picks.</div>")

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("What it is:")+"a mini driver is a small-headed (280–340cc), shorter, higher-lofted driver. Think 'more control than a driver, more distance than a 3-wood.'",
 b("Test winner:")+"TaylorMade R7 Quad (8.9) was longest; Titleist GTS300 (8.8) was the most consistent; COBRA KING TEC was best for forgiveness and off the fairway.",
 b("For seniors:")+"the test golfers swung over 100 mph. If yours is slower, buy the most loft you can (13.5–15.5°) and compare it with your driver on a launch monitor first."]) + \
"<p>Mini drivers were one of the busiest club categories of 2026. TaylorMade added more lofts to the R7 Quad, Titleist launched a bigger GTS300, Callaway, COBRA and Tour Edge all have one, and PING's first mini driver, the G450 MiniMax, is already on the USGA conforming list. Many golfers in their 60s and 70s ask the same question: <b>if my driver goes crooked, should I switch to a mini driver?</b></p>" + \
"<p>The short answer from the test data: a mini driver can be a <b>straighter, easier tee club</b>, but it is not a free distance upgrade, and the published tests were hit by golfers faster than most seniors. This guide explains what a mini driver is, what MyGolfSpy's 2026 test found, who it suits (and who it doesn't), and the specs and US prices of five current models, each price checked on a store or maker page today.</p>" + \
METHOD_EN + \
"<h2>1. What is a mini driver?</h2>" + \
"<p>A mini driver sits between a driver and a 3-wood. The heads in this guide measure 280 to 340cc, against the usual 460cc of a driver, and the stock lengths we found run 43.5 to 44 inches, shorter than most drivers. MyGolfSpy notes that nominal mini driver lofts range from 11.5° to 13.5°, and some models now go to 15.5°. The shorter shaft and smaller head are meant to make the club easier to control, and the shallower face lets you also hit it off the fairway.</p>" + \
B.check([
 "<b>Off the tee:</b> a replacement for the driver on tight holes, or for golfers who miss too many fairways.",
 "<b>Off the fairway:</b> a long second shot on par 5s. In MyGolfSpy's data every model hit it straighter off the turf than off a tee, but lower and shorter.",
 "<b>What it is not:</b> a longer driver. MyGolfSpy writes that most golfers who want distance above everything stay with a traditional driver."]) + \
"<h2>2. What the 2026 test found</h2>" + \
"<p>MyGolfSpy tested six mini drivers in 2026, hitting each from a tee and from turf. Here are the ranks and scores we could read on its pages.</p>" + \
score_table(False) + \
"<p>GolfWRX members voted in a similar order: R7 Quad 29%, Callaway Quantum 25% and Titleist GTS300 23%. Two reviews add useful caution. MyGolfSpy's R7 Quad review says, \"If you struggle with a driver off the tee, R7 Quad is a solution,\" but also \"Don't buy this if you want forgiveness.\" Its GTS300 review calls it a \"premier dual-purpose mini driver,\" but not the best pure driver replacement.</p>" + \
"<h2>3. Tee vs. fairway, and why swing speed matters</h2>" + \
"<p>MyGolfSpy averaged all six models in both conditions. Off a tee the ball launched higher and carried about 11 yards farther; off the turf it flew lower but straighter.</p>" + \
tee_turf_table(False) + \
"<p>Look at the first row: the testers averaged about <b>101–102 mph of club speed</b> with a mini driver. Many senior golfers swing a full driver well under 90 mph (see our <a href='/blog/slow-swing-drivers-2026'>slow-swing driver guide</a>). At lower speed the ball comes off the face slower and climbs less, so a low-lofted mini driver can fly too low to carry far. None of the tests we read measured mini drivers at senior speeds, so we can't give yard numbers for slower swings. What we can say: <b>the slower you swing, the more loft you should look for</b>, and the more important it is to test before buying.</p>" + \
"<h2>4. Who a mini driver suits (and who it doesn't)</h2>" + \
"<div class='pcx'><div class='p'><b>✓ Likely a good fit</b><ul>" + \
"<li>You lose several balls a round with your driver and would trade a few yards for more fairways.</li>" + \
"<li>Your 3-wood off the deck is hard to launch, but off a tee you hit it well.</li>" + \
"<li>You play short or tight courses where a driver is often too much club.</li>" + \
"<li>You want one club that can do both: tee shot and long second shot.</li></ul></div>" + \
"<div class='c'><b>✗ Probably not</b><ul>" + \
"<li>You already hit your driver fairly straight. You would likely just lose distance.</li>" + \
"<li>Your swing is slow and your driver already flies low. Unless you choose a high loft (13.5–15.5°), a mini driver may fly even lower.</li>" + \
"<li>You need maximum forgiveness: a 460cc driver head is bigger, and MyGolfSpy marks the R7 Quad down on forgiveness.</li>" + \
"<li>You are hoping for more distance. MyGolfSpy says distance-first golfers mostly stay with a driver.</li></ul></div></div>" + \
"<h2>5. Specs and US prices of five current models</h2>" + \
"<p>Every price below was checked today (2026-12-31) on the page linked beside it. Prices change often around the holidays and the new-season launches, so check again before you buy.</p>" + \
spec_table(False) + \
"<h2>6. Pros and cons by model</h2>" + \
card("TaylorMade", "R7 Quad Mini Driver", P("r7", False), "MyGolfSpy's 2026 mini driver winner (8.9) and the longest in both tee and turf testing. Also the GolfWRX members' pick.",
     ["Highest distance score (9.2)", "Now in 13.5° for both hands and 15.5° for right-handers", "Plenty of used copies at 2nd Swing"],
     ["Forgiveness 8.2, the lowest of the three scored models", "MyGolfSpy: 'Don't buy this if you want forgiveness'"],
     "Golfers who hit the center fairly often and want driver-like distance with more control. Right-handed seniors should look at the 15.5°.", ko=False) + \
card("Titleist", "GTS300 Mini Driver", P("gts", False), "Second in MyGolfSpy's test (8.8) and the most consistent between tee and turf. Golf Digest reports Titleist's goal was a more forgiving mini driver than the GT280.",
     ["Accuracy 8.8 and forgiveness 8.5", "Same scores from tee and turf, the steadiest of the six", "SureFit hosel and two movable weights"],
     ["Only one loft (13°) on Titleist's page", "The highest price we checked", "MyGolfSpy: two others are better as a pure driver replacement"],
     "Golfers who want one club for the tee and the fairway.", ko=False) + \
card("Callaway", "Quantum Mini Driver", P("qm", False), "Third in MyGolfSpy's test (8.7), with the same 9.2 distance score as the R7 Quad. The largest head here (340cc).",
     ["Distance 9.2; accuracy 8.8; forgiveness 8.5", "Callaway describes it as more control than a driver, more distance than a fairway wood", "On sale on Callaway's site; weight can move back for more launch"],
     ["Lofts top out at 13.5°", "Longest stock length here (44\"), which can be harder to control"],
     "Golfers who want distance and like a bigger head at address.", ko=False) + \
card("COBRA", "KING TEC Mini Driver", P("kt", False), "MyGolfSpy's 'Best for Forgiveness' and 'Best for the Fairway', and its best performer off the turf 'by a wide margin'.",
     ["Best off the turf in the test", "13.5° stock, adjustable from 11.5° to 15.5°", "COBRA calls it 'a straighter and safer option off the tee'"],
     ["Its category scores weren't shown on the pages we read", "Higher price than the R7 Quad's new price at 2nd Swing"],
     "Seniors who want loft they can adjust and a club that also works from the fairway.", ko=False) + \
card("Tour Edge", "Exotics Mini Driver", P("ex", False), "The shortest in MyGolfSpy's test, but called 'the most playable'. Tour Edge says the head is about 5 mm shallower than other minis.",
     ["Among the lowest prices we checked", "Shallow 280cc head for fairway shots", "11.5° and 13.5° with an adjustable hosel"],
     ["Shortest of the six in testing", "Tour Edge's launch release lists right-handed models only"],
     "Budget-minded golfers who mainly want to keep the ball in play.", ko=False) + \
"<h2>7. Coming in 2027: PING G450 MiniMax and Callaway Quantum 2 Mini</h2>" + \
"<p>The PING G450 MiniMax, PING's first mini driver, is on the USGA conforming list (Golf Guide Book lists it as a 13° head). Its release is <b>reported for January 2027 but not confirmed by PING</b>, and its price is still listed as TBA" + B.src(LAB["pin"], U["pin"], False, D) + ". A Callaway Quantum 2 Mini (13.5°) has also appeared on the conforming list, with no official release date or price yet" + B.src(LAB["pinb"], U["pinb"], False, D) + ". " + \
"If you are not in a hurry, it may be worth waiting a few weeks to see them; new launches also tend to push prices of 2026 models down, though we can't promise by how much.</p>" + \
"<h2>8. Which one should I look at?</h2>" + \
choose_table(False) + \
B.check([
 "<b>Buy the loft, not the label:</b> for slower swings start with 13.5° or more. Only the R7 Quad (15.5°, RH) and KING TEC (adjusts to 15.5°) go higher in this group.",
 "<b>Ask for a lighter, softer shaft:</b> stock shafts are often stiff flex (Callaway's default is a Ventus Black 60 Stiff). Ask the fitter or store for a lighter, more flexible option that suits your speed.",
 "<b>Compare with your own clubs:</b> hit the mini driver, your driver and your 3-wood on a launch monitor. If the mini doesn't carry farther than your 3-wood and straighter than your driver, it doesn't earn a spot.",
 "<b>Check your gaps:</b> if a mini driver replaces your 3-wood, see our <a href='/blog/senior-fairway-woods-2026'>senior fairway wood guide</a> and <a href='/blog/senior-7-wood-9-wood'>7-wood and 9-wood guide</a> to fill the yardages below it."]) + \
"<h3>Check prices on models in this guide</h3>" + B.picks([
 ("Test winner", "TaylorMade R7 Quad Mini Driver", "Longest; 15.5° option."),
 ("All-rounder", "Titleist GTS300 Mini Driver", "Most consistent tee and turf."),
 ("Fairway use", "COBRA KING TEC Mini Driver", "Best off the turf; adjustable loft."),
 ("Budget", "Tour Edge Exotics Mini Driver", "Most playable, lower price.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price.</p>"

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("미니 드라이버란:")+"헤드가 작고(280~340cc) 샤프트가 짧으며 로프트가 높은 드라이버입니다. '드라이버보다 똑바로, 3번 우드보다 멀리'를 노린 클럽입니다.",
 b("테스트 결과:")+"TaylorMade R7 Quad(8.9)가 가장 멀리, Titleist GTS300(8.8)이 가장 고르게, COBRA KING TEC가 관용성과 페어웨이 샷에서 최고였습니다.",
 b("시니어라면:")+"테스터 클럽 스피드가 100mph 이상이었습니다. 스윙이 더 느리면 로프트를 최대한 높게(13.5~15.5°) 고르고, 사기 전에 내 드라이버와 론치 모니터로 비교하세요."]) + \
"<p>2026년에 가장 바빴던 클럽 종류 중 하나가 미니 드라이버입니다. TaylorMade는 R7 Quad에 로프트를 추가했고, Titleist는 더 커진 GTS300을 내놨으며, Callaway·COBRA·Tour Edge도 모두 미니 드라이버가 있습니다. PING의 첫 미니 드라이버 G450 MiniMax도 이미 USGA 공인 목록에 올라왔습니다. 그래서 60~70대 골퍼분들이 자주 묻습니다. <b>\"드라이버가 자꾸 휘는데, 미니 드라이버로 바꾸면 나을까?\"</b></p>" + \
"<p>테스트 데이터로 보면 답은 이렇습니다. 미니 드라이버는 <b>더 똑바로, 더 편하게 칠 수 있는 티샷 클럽</b>이 될 수 있지만, 거리가 공짜로 늘어나는 클럽은 아닙니다. 또 공개된 테스트는 대부분의 시니어보다 스윙이 빠른 골퍼들이 쳤습니다. 이 글에서는 미니 드라이버가 무엇인지, MyGolfSpy 2026 테스트 결과, 맞는 분과 맞지 않는 분, 현재 모델 5종의 사양과 미국 가격(오늘 판매점·제조사 페이지에서 직접 확인)을 정리했습니다.</p>" + \
METHOD_KO + \
"<h2>1. 미니 드라이버란?</h2>" + \
"<p>미니 드라이버는 드라이버와 3번 우드 사이에 있는 클럽입니다. 이 글의 모델들은 헤드가 280~340cc로 일반 드라이버(보통 460cc)보다 작고, 기본 길이도 43.5~44인치로 대부분의 드라이버보다 짧습니다. MyGolfSpy에 따르면 미니 드라이버의 표기 로프트는 보통 11.5~13.5°이고, 최근에는 15.5°까지 나온 모델도 있습니다. 짧은 샤프트와 작은 헤드는 컨트롤을 쉽게 하고, 얇은 페이스 덕분에 페어웨이에서도 칠 수 있습니다.</p>" + \
B.check([
 "<b>티샷:</b> 좁은 홀에서 드라이버 대신, 또는 페어웨이를 자주 놓치는 골퍼의 드라이버 대신.",
 "<b>페어웨이:</b> 파5 세컨드샷용. MyGolfSpy 데이터에서 모든 모델이 티보다 잔디에서 더 똑바로 갔지만, 더 낮고 짧았습니다.",
 "<b>아닌 것:</b> 더 멀리 가는 드라이버가 아닙니다. MyGolfSpy는 거리를 가장 중요하게 보는 골퍼는 대부분 일반 드라이버를 쓴다고 말합니다."]) + \
"<h2>2. 2026 테스트 결과</h2>" + \
"<p>MyGolfSpy는 2026년에 미니 드라이버 6종을 티와 잔디 양쪽에서 테스트했습니다. 확인할 수 있었던 순위와 점수는 다음과 같습니다.</p>" + \
score_table(True) + \
"<p>GolfWRX 회원 투표도 비슷했습니다. R7 Quad 29%, Callaway Quantum 25%, Titleist GTS300 23%였습니다. 리뷰에는 주의할 점도 있습니다. MyGolfSpy는 R7 Quad에 대해 \"드라이버 티샷이 어렵다면 해결책\"이라면서도 \"관용성을 원하면 사지 말라\"고 썼습니다. GTS300은 \"최고의 다용도 미니 드라이버\"지만 순수한 드라이버 대체용으로는 최선이 아니라고 평가했습니다.</p>" + \
"<h2>3. 티샷 vs 페어웨이, 그리고 스윙스피드가 중요한 이유</h2>" + \
"<p>MyGolfSpy가 6개 모델을 두 조건에서 평균 낸 결과입니다. 티에서는 더 높이 떠서 약 11야드 더 날아갔고, 잔디에서는 낮지만 더 똑바로 갔습니다.</p>" + \
tee_turf_table(True) + \
"<p>첫 줄을 보세요. 테스터들의 미니 드라이버 클럽 스피드는 평균 <b>약 101~102mph</b>였습니다. 많은 시니어 골퍼의 드라이버 스윙스피드는 90mph보다 한참 낮습니다(<a href='/blog/slow-swing-drivers-2026'>느린 스윙 드라이버 가이드</a> 참고). 스피드가 낮으면 볼 스피드도 낮아 공이 덜 뜨기 때문에, 로프트가 낮은 미니 드라이버는 너무 낮게 날아 캐리가 짧아질 수 있습니다. 우리가 읽은 테스트 중 시니어 스피드로 미니 드라이버를 측정한 자료는 없어서 느린 스윙의 거리 숫자는 드릴 수 없습니다. 분명한 것은 <b>스윙이 느릴수록 로프트가 높은 모델을 찾고, 사기 전에 꼭 시타해 봐야 한다</b>는 점입니다.</p>" + \
"<h2>4. 맞는 분, 맞지 않는 분</h2>" + \
"<div class='pcx'><div class='p'><b>✓ 잘 맞을 가능성이 큰 분</b><ul>" + \
"<li>드라이버로 한 라운드에 공을 여러 개 잃고, 몇 야드를 포기하더라도 페어웨이를 지키고 싶은 분</li>" + \
"<li>3번 우드가 바닥에서는 잘 안 뜨지만 티에 올리면 잘 맞는 분</li>" + \
"<li>짧거나 좁은 코스를 자주 쳐서 드라이버가 부담스러운 분</li>" + \
"<li>티샷과 롱 세컨드샷을 클럽 하나로 해결하고 싶은 분</li></ul></div>" + \
"<div class='c'><b>✗ 맞지 않을 가능성이 큰 분</b><ul>" + \
"<li>이미 드라이버가 꽤 똑바로 가는 분 — 거리만 줄 가능성이 큽니다.</li>" + \
"<li>스윙이 느리고 드라이버도 이미 낮게 뜨는 분 — 높은 로프트(13.5~15.5°)가 아니면 더 낮게 날 수 있습니다.</li>" + \
"<li>관용성이 가장 중요한 분 — 460cc 드라이버 헤드가 더 크고, MyGolfSpy는 R7 Quad의 관용성을 약점으로 봤습니다.</li>" + \
"<li>거리 증가를 기대하는 분 — MyGolfSpy는 거리 최우선 골퍼는 대부분 일반 드라이버를 쓴다고 말합니다.</li></ul></div></div>" + \
"<h2>5. 현재 모델 5종 사양과 미국 가격</h2>" + \
"<p>아래 가격은 모두 오늘(2026-12-31) 옆에 링크한 페이지에서 확인했습니다. 연말과 신제품 발표 시기에는 가격이 자주 바뀌니 구매 전에 다시 확인하세요.</p>" + \
spec_table(True) + \
"<h2>6. 모델별 장단점</h2>" + \
card("TaylorMade", "R7 Quad 미니 드라이버", P("r7", True), "MyGolfSpy 2026 미니 드라이버 1위(8.9). 티·잔디 모두 가장 멀리 갔고, GolfWRX 회원 투표 1위이기도 합니다.",
     ["거리 점수 최고(9.2)", "13.5°(좌·우)와 15.5°(우타) 옵션", "2nd Swing에 중고 매물이 많음"],
     ["관용성 8.2로 점수가 공개된 3개 모델 중 가장 낮음", "MyGolfSpy: '관용성을 원하면 사지 말라'"],
     "공을 비교적 가운데 맞히고, 드라이버에 가까운 거리와 더 나은 컨트롤을 원하는 분. 오른손 시니어라면 15.5°를 먼저 보세요.") + \
card("Titleist", "GTS300 미니 드라이버", P("gts", True), "MyGolfSpy 테스트 2위(8.8)이자 티·잔디 성적이 가장 고른 모델. Golf Digest에 따르면 Titleist는 GT280보다 관용성이 높은 미니 드라이버를 목표로 만들었습니다.",
     ["정확도 8.8·관용성 8.5", "티와 잔디 성적 차이가 6종 중 가장 작음", "SureFit 호젤과 무게추 2개"],
     ["Titleist 페이지 기준 로프트가 13° 하나뿐", "확인한 가격 중 가장 비쌈", "MyGolfSpy: 순수 드라이버 대체용으로는 다른 두 모델이 더 나음"],
     "티샷과 페어웨이 샷을 클럽 하나로 해결하고 싶은 분") + \
card("Callaway", "Quantum 미니 드라이버", P("qm", True), "MyGolfSpy 테스트 3위(8.7). 거리 점수는 R7 Quad와 같은 9.2이고, 헤드가 이 글에서 가장 큽니다(340cc).",
     ["거리 9.2·정확도 8.8·관용성 8.5", "Callaway 설명: 드라이버보다 컨트롤, 페어웨이우드보다 거리", "공식몰 할인 중, 무게를 뒤로 옮기면 더 높이 뜸"],
     ["로프트가 13.5°까지만 있음", "기본 길이 44인치로 이 글에서 가장 길어 컨트롤이 조금 어려울 수 있음"],
     "거리와 큰 헤드의 안정감을 원하는 분") + \
card("COBRA", "KING TEC 미니 드라이버", P("kt", True), "MyGolfSpy '관용성 최고'·'페어웨이 최고' 모델이자 잔디에서 '압도적인 차이로' 가장 좋은 성적을 낸 모델입니다.",
     ["테스트에서 잔디 성적 최고", "기본 13.5°, 11.5~15.5°까지 조절", "COBRA 설명: '더 똑바르고 안전한 티샷 옵션'"],
     ["확인한 페이지에 세부 점수가 없음", "2nd Swing R7 Quad 새 제품 가격보다 비쌈"],
     "로프트를 높게 조절하고 페어웨이에서도 쓰고 싶은 시니어") + \
card("Tour Edge", "Exotics 미니 드라이버", P("ex", True), "MyGolfSpy 테스트에서 가장 짧았지만 '가장 플레이하기 좋은' 모델. Tour Edge는 헤드가 다른 미니 드라이버보다 약 5mm 얕다고 설명합니다.",
     ["확인한 가격 중 가장 낮은 축", "얕은 280cc 헤드로 페어웨이 샷에 유리", "11.5°·13.5°, 호젤 조절 가능"],
     ["테스트 6종 중 거리가 가장 짧음", "Tour Edge 출시 자료에는 오른손용만 나옴"],
     "예산을 아끼면서 공을 페어웨이에 두는 것이 우선인 분") + \
"<h2>7. 2027년 신제품: PING G450 MiniMax, Callaway Quantum 2 Mini</h2>" + \
"<p>PING의 첫 미니 드라이버 G450 MiniMax는 USGA 공인 목록에 올라 있습니다(Golf Guide Book은 13° 헤드로 소개). 출시는 <b>2027년 1월로 보도됐지만 PING이 확인하지는 않았고</b>, 가격도 아직 미정(TBA)입니다" + B.src(LAB["pin"], U["pin"], True, D) + ". Callaway Quantum 2 Mini(13.5°)도 공인 목록에 올라왔지만 공식 출시일과 가격은 아직 없습니다" + B.src(LAB["pinb"], U["pinb"], True, D) + ". " + \
"급하지 않다면 몇 주 기다려 신제품을 보고 고르는 것도 방법입니다. 신제품이 나오면 2026 모델 가격이 내려가는 경우가 많지만, 얼마나 내려갈지는 약속할 수 없습니다.</p>" + \
"<h2>8. 나에게 맞는 모델은?</h2>" + \
choose_table(True) + \
B.check([
 "<b>이름보다 로프트:</b> 스윙이 느리면 13.5° 이상부터 시타하세요. 이 글의 모델 중 15.5°까지 되는 것은 R7 Quad(오른손)와 KING TEC(조절)뿐입니다.",
 "<b>가볍고 부드러운 샤프트:</b> 기본 샤프트가 스티프(S)인 경우가 많습니다(Callaway 기본은 Ventus Black 60 Stiff). 피터나 매장에 내 스피드에 맞는 더 가볍고 부드러운 샤프트를 요청하세요.",
 "<b>내 클럽과 비교:</b> 론치 모니터에서 미니 드라이버, 내 드라이버, 3번 우드를 같이 쳐 보세요. 3번 우드보다 멀리, 드라이버보다 똑바로 가지 않는다면 굳이 넣을 이유가 없습니다.",
 "<b>거리 간격 확인:</b> 미니 드라이버로 3번 우드를 빼면 그 아래 거리를 채워야 합니다. <a href='/blog/senior-fairway-woods-2026'>시니어 페어웨이우드 가이드</a>와 <a href='/blog/senior-7-wood-9-wood'>7번·9번 우드 가이드</a>를 참고하세요."]) + \
"<h3>이 글에서 다룬 모델 가격 보기</h3>" + B.picks([
 ("테스트 1위", "TaylorMade R7 Quad Mini Driver", "가장 멀리, 15.5° 옵션."),
 ("다용도", "Titleist GTS300 Mini Driver", "티·잔디 성적이 가장 고름."),
 ("페어웨이", "COBRA KING TEC Mini Driver", "잔디 성적 최고, 로프트 조절."),
 ("가성비", "Tour Edge Exotics Mini Driver", "가장 플레이하기 좋음, 낮은 가격.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다.</p>"

P_ = dict(file="blog-mini-drivers-seniors-2026.html", bg="mini", calc="driver", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="시니어 · 드라이버", cat_en="Seniors & drivers",
 title_ko="미니 드라이버, 시니어에게 맞을까? 2026 테스트로 본 5종 비교",
 title_en="Mini drivers for seniors: who should carry one? 2026 test data, 5 models",
 desc_ko="MyGolfSpy 2026 미니 드라이버 테스트로 본 TaylorMade R7 Quad, Titleist GTS300, Callaway Quantum Mini, COBRA KING TEC, Tour Edge Exotics Mini 비교. 시니어에게 맞는 로프트와 출처를 단 미국 가격.",
 desc_en="TaylorMade R7 Quad, Titleist GTS300, Callaway Quantum Mini, COBRA KING TEC and Tour Edge Exotics Mini compared with MyGolfSpy's 2026 test data: who a mini driver suits, the loft seniors need, and sourced US prices.",
 sub_ko="드라이버가 자꾸 휜다면 미니 드라이버가 답일까요? 테스트 데이터와 사양·가격으로 맞는 분과 맞지 않는 분을 나눴습니다.",
 sub_en="If your driver keeps going crooked, is a mini driver the answer? The test data, specs and prices, and who it really suits.",
 cta_ko=("내 스윙에 맞는 드라이버 찾기","거리와 미스 방향만 넣으면 로프트·샤프트·모델을 추천합니다. 미니 드라이버와 비교할 기준으로 써 보세요.","드라이버 계산기 열기"),
 cta_en=("Find the driver that fits your swing","Enter your distance and usual miss for loft, shaft and model picks: a baseline to compare a mini driver against.","Open the driver calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("MyGolfSpy — Best Mini Drivers of 2026","https://mygolfspy.com/buyers-guides/mini-drivers/best-mini-drivers-of-2026/"),
  ("MyGolfSpy — Mini Driver Off the Tee vs. Off the Fairway: What The Data Shows","https://mygolfspy.com/buyers-guide/mini-driver-off-the-tee-vs-off-the-fairway-what-the-data-shows/"),
  ("MyGolfSpy — How To Choose The Right Mini Driver Based On How You'll Use It","https://mygolfspy.com/buyers-guide/how-to-choose-the-right-mini-driver-based-on-how-youll-use-it-what-the-data-shows/"),
  ("MyGolfSpy — The Mini Driver Matrix (loft range)","https://mygolfspy.com/news-opinion/the-mini-driver-matrix-a-comprehensive-comparison-for-every-golfer/"),
  ("MyGolfSpy — TaylorMade R7 Quad review","https://mygolfspy.com/reviews/mini-drivers/taylormade-r7-quad-26/"),
  ("MyGolfSpy — Titleist GTS300 review","https://mygolfspy.com/reviews/mini-drivers/titleist-gts300/"),
  ("MyGolfSpy — TaylorMade Expands R7 Quad Mini Driver Loft Options","https://mygolfspy.com/news-opinion/taylormade-expands-r7-quad-mini-driver-loft-options/"),
  ("GolfWRX — Members Choice: Best mini driver of 2026","https://www.golfwrx.com/787680/golfwrx-members-choice-best-mini-driver-of-2026/"),
  ("Golf Digest — Titleist GTS300 mini driver: need to know","https://www.golfdigest.com/story/titleist-gts300-mini-driver-need-to-know"),
  ("Tour Edge — Exotics Mini Driver launch release","https://www.touredge.com/blogs/news/mini-driver-major-control-tour-edge-introduces-the-new-exotics-mini-driver"),
  ("Golf Guide Book — First 2027 golf clubs on the USGA conforming list","https://golfguidebook.com/first-2027-golf-clubs-usga-conforming-list/"),
  ("2nd Swing — TaylorMade R7 Quad Mini Driver (new and used price checked 2026-12-31)",U["r7"]),
  ("Titleist — GTS300 Mini Driver (price and specs checked 2026-12-31)",U["gts"]),
  ("Callaway — Quantum Mini Driver (price and specs checked 2026-12-31)",U["qm"]),
  ("COBRA — KING TEC Mini Driver (price and specs checked 2026-12-31)",U["kt"]),
  ("Golf Discount — Tour Edge Exotics Mini Driver (price checked 2026-12-31)",U["ex"]),
  ("Pin High Supply — 2027 Release Tracker (G450 timing checked 2026-12-31)",U["pin"]),
  ("Pin High Supply — Best New Golf Clubs for 2027 (Quantum 2 Mini checked 2026-12-31)",U["pinb"])])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
