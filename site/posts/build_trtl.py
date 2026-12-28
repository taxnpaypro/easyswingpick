import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
from build_senior_hybrids import STY, card  # same model-card style as the other guides
B.HERO_BG["trtl"] = "radial-gradient(120% 120% at 80% 0%,#4a3f6a 0%,#22203f 55%,#0d0c1f 100%)"
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "
SM = "<p style='font-size:.85rem;color:var(--muted)'>{}</p>"
STY = STY.replace("</style>", ".tw.n table{min-width:0}</style>")
TN = lambda h, r: B.table(h, r).replace('<div class="tw">', '<div class="tw n">', 1)
D = "2026-12-28"

# ---- pages actually opened on 2026-12-28 (owner rule 2026-11-24: every price / release timing has its own source + check date)
U = dict(
 db="https://odyssey.callawaygolf.com/putters/putters-2027-trtl-db.html",
 s="https://odyssey.callawaygolf.com/putters/putters-2027-trtl-slant.html",
 ch="https://odyssey.callawaygolf.com/putters/putters-2027-trtl-ch.html",
 mx="https://odyssey.callawaygolf.com/putters/putters-2027-square-2-square-trtl-max.html",
 gg="https://www.golfgalaxy.com/p/odyssey-trtl-s-putter-26odymgolfotbxwnicds4/26odymgolfotbxwnicds4",
 dk="https://www.dickssportinggoods.com/p/odyssey-trtl-max-square-2-square-putter-26odymgolfgtcwmeu6ec8/26odymgolfgtcwmeu6ec8",
 pr="https://www.callawaygolf.com/press/odyssey-golf-announces-new-trtl-putters",
)
LAB = {"gg": "Golf Galaxy", "dk": "DICK'S", "pr": ("Odyssey 보도자료", "Odyssey press release")}
def S(k, ko):
    l = LAB.get(k, ("Odyssey 공식", "Odyssey"))
    if isinstance(l, tuple): l = l[0 if ko else 1]
    return B.src(l, U[k], ko, D)
PRICE = {"db": "$349.99", "s": "$349.99", "ch": "$349.99", "mx": "$399.99", "gg": "$349.99", "dk": "$399.99"}
def P(k, ko=True): return PRICE[k] + S(k, ko)
RETAIL = lambda ko: ("미국 매장 판매 2026년 11월 6일 시작" if ko else "US retail since November 6, 2026") + S("pr", ko)

def spec_table(ko):
    H = (["", "TRTL DB", "TRTL S", "TRTL CH", "TRTL MAX S2S"] if ko else ["", "TRTL DB", "TRTL S", "TRTL CH", "TRTL MAX S2S"])
    if ko:
        rows = [
         ["넥(호젤)", "더블 벤드", "슬랜트", "크랭크", "Square 2 Square (제로토크)"],
         ["토우행", "<b>0°</b> (페이스 밸런스)", "<b>30°</b>", "<b>20°</b>", "Odyssey 표기 '90° UP'"],
         ["오프셋", "샤프트 3/4개", "샤프트 1/2개", "샤프트 1개", "해당 없음"],
         ["헤드 무게", "355g", "355g", "360g", "<b>375g</b>"],
         ["코너 무게추 (앞/뒤, Odyssey 표기값)", "5 / 15", "5 / 10", "2.5 / 10", "10 / 10"],
         ["길이", "33·34·35인치", "33·34·35인치", "33·34·35인치", "33·34·35인치"],
         ["왼손", "Odyssey 페이지엔 오른손만", "Odyssey 페이지엔 오른손만", "Odyssey 페이지엔 오른손만", "DICK'S에 왼손 선택지"],
         ["가격", P("db"), P("s"), P("ch"), P("mx")],
        ]
        note = ("※ 스펙 출처: 각 모델의 Odyssey 공식 제품 페이지(확인일 2026-12-28). 네 모델 모두 로프트 3°, 라이각 70°, SL 120 스틸 샤프트, Ai-Star 인서트입니다. "
                "그립은 DB·S·CH가 TRTL Pistol, MAX S2S는 역테이퍼형 'S2S TRTL Offset Reverse Taper 2.0'입니다. 관성모멘트(MOI)는 MyGolfSpy 기준 일반 모델이 5,000 이상, MAX는 6,000에 가깝습니다.")
    else:
        rows = [
         ["Neck (hosel)", "Double bend", "Slant", "Crank", "Square 2 Square (zero torque)"],
         ["Toe hang", "<b>0°</b> (face-balanced)", "<b>30°</b>", "<b>20°</b>", "Odyssey lists '90° UP'"],
         ["Offset", "3/4 shaft", "1/2 shaft", "Full shaft", "N/A"],
         ["Head weight", "355 g", "355 g", "360 g", "<b>375 g</b>"],
         ["Corner weights (front/back, Odyssey spec values)", "5 / 15", "5 / 10", "2.5 / 10", "10 / 10"],
         ["Lengths", "33, 34, 35 in", "33, 34, 35 in", "33, 34, 35 in", "33, 34, 35 in"],
         ["Left-handed", "Odyssey page: RH only", "Odyssey page: RH only", "Odyssey page: RH only", "LH option at DICK'S"],
         ["Price", P("db", False), P("s", False), P("ch", False), P("mx", False)],
        ]
        note = ("Specs: each model's Odyssey product page (checked 2026-12-28). All four have 3° loft, 70° lie, an SL 120 steel shaft and the Ai-Star insert. "
                "DB, S and CH come with the TRTL Pistol grip; the MAX S2S uses a reverse-taper 'S2S TRTL Offset Reverse Taper 2.0' grip. MyGolfSpy puts MOI at well over 5,000 for the standard heads and closer to 6,000 for the MAX.")
    return TN(H, rows) + SM.format(note)

def stroke_table(ko):
    if ko:
        return TN(["내 스트로크", "맞는 토우행", "TRTL 모델"], [
         ["거의 일자로 왔다 갔다 (직선형)", "0° 안팎 (페이스 밸런스)", "<b>TRTL DB</b>"],
         ["살짝 원을 그림 (약한 아크)", "약 15~35°", "<b>TRTL CH</b>(20°) 또는 <b>TRTL S</b>(30°)"],
         ["크게 원을 그림 (강한 아크)", "40° 이상", "TRTL 기본값으로는 없음 — 무게추 조정은 피터와 상의"],
         ["페이스가 열리고 닫히는 게 불안함", "제로토크", "<b>TRTL MAX S2S</b>"]]) + SM.format(
         "※ 토우행 구간은 EasySwingPick 퍼터 계산기의 기준입니다. Odyssey와 GOLF.com은 코너 무게추로 무게중심과 토우행을 미세 조정할 수 있다고 설명합니다.")
    return TN(["Your stroke", "Toe hang that fits", "TRTL model"], [
     ["Nearly straight back and through", "About 0° (face-balanced)", "<b>TRTL DB</b>"],
     ["Slight arc", "About 15–35°", "<b>TRTL CH</b> (20°) or <b>TRTL S</b> (30°)"],
     ["Strong arc", "40°+", "None of the stock TRTLs — ask a fitter about the weights"],
     ["You worry about the face opening and closing", "Zero torque", "<b>TRTL MAX S2S</b>"]]) + SM.format(
     "Toe-hang ranges follow the EasySwingPick putter calculator. Odyssey and GOLF.com say the corner weights fine-tune the center of gravity and toe hang.")

def test_table(ko):
    H = ["모델", "3~15피트 성공 (60개 중)"] if ko else ["Model", "Holed from 3–15 ft (of 60)"]
    return TN(H, [["TRTL DB", "43"], ["TRTL S", "43"], ["TRTL MAX S2S", "41"], ["TRTL CH (크랭크)" if ko else "TRTL CH (crank)", "37"]]) + SM.format(
     "※ 출처: The Club House 리뷰(영국, 2026-11-22). 리뷰어 한 명이 거리별 6개씩 두 번 친 소규모 테스트이며, 같은 리뷰에서 48번의 롱퍼트 중 47번이 3피트 안에 멈췄습니다. 표본이 작아 모델 간 차이를 일반화하기는 어렵습니다."
     if ko else
     "Source: The Club House review (UK, 2026-11-22). One reviewer, two rounds of six putts per distance — a small test, so don't read too much into the gaps. In the same review 47 of 48 lag putts finished within 3 feet.")

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("무엇:")+"Odyssey의 새 고관성 말렛 퍼터 TRTL(터틀). 넥만 다른 기본형 3종(DB·S·CH)과 제로토크 TRTL MAX S2S, 모두 4종입니다.",
 b("고르는 법:")+"스트로크가 일자면 DB(토우행 0°), 살짝 원을 그리면 CH(20°)나 S(30°), 페이스 회전이 걱정되면 MAX S2S.",
 b("가격·출시:")+"기본형 "+P("db")+", MAX S2S "+P("mx")+". "+RETAIL(True)+"."]) + \
"<p>Odyssey가 2026년 가을 내놓은 <b>TRTL(터틀) 퍼터</b>가 연말 골프 매체 리뷰에 잇따라 오르고 있습니다. GolfWRX(12월 7일), Plugged In Golf(12월 14일), Golf Monthly, MyGolfSpy가 차례로 다뤘고, Odyssey 보도자료에 따르면 이 네 모델은 미국보다 먼저 나온 <b>일본에서 퍼터 판매 1~4위</b>를 차지했습니다. 투어에서는 Billy Horschel이 TRTL로 바꾼 뒤 12라운드 동안 퍼팅으로 7타 이상을 더 얻었다고 GOLF.com이 전했습니다.</p>" + \
"<p>이름이 하나라 헷갈리기 쉽지만, 실제로는 <b>넥(호젤) 모양에 따라 토우행이 0°·20°·30°로 다르고</b>, 제로토크 모델은 무게와 그립까지 다릅니다. 퍼터는 비싼 모델보다 <b>내 스트로크에 맞는 토우행</b>이 더 중요합니다. 이 글에서는 네 모델의 공식 스펙, 리뷰에서 나온 장단점, 시니어 골퍼가 고를 때 볼 점, 그리고 오늘(2026-12-28) 직접 확인한 미국 가격(출처·확인일 표시)을 정리했습니다.</p>" + \
"<h2>1. TRTL 4종 한눈에 비교</h2>" + spec_table(True) + \
"<p>네 모델 모두 헤드 네 모서리에 <b>교체식 무게추</b>가 있습니다. MyGolfSpy에 따르면 두 개는 가볍고 두 개는 무거우며, 위치를 바꾸면 무게중심이 앞·뒤·힐·토우 쪽으로 움직이고 토우행도 미세하게 달라집니다(GOLF.com). GolfWRX 리뷰어는 무거운 추를 앞으로 옮기면 블레이드에 가까운 느낌이 난다고 했습니다. 다만 처음부터 혼자 바꾸기보다는 매장 피터와 함께 조정하는 편이 안전합니다(Golf Monthly).</p>" + \
"<h2>2. 내 스트로크에 맞는 모델 고르기</h2>" + stroke_table(True) + \
"<p>내 스트로크가 어떤 유형인지 모르겠다면 아래 퍼터 계산기에서 스트로크 모양과 미스 방향을 넣어 보세요. 토우행·헤드 모양·길이를 추천해 줍니다. 계산기 결과가 '페이스 밸런스'라면 DB, '약간의 토우행'이라면 CH나 S부터 시타해 보는 식입니다.</p>" + \
"<h2>3. 리뷰에서 나온 실제 사용감</h2>" + \
"<p>새 <b>Ai-Star 인서트</b>는 알루미늄 안쪽 층 위에 더 단단한 우레탄을 얹은 2중 구조로, 이전 Ai-Dual보다 타구감이 또렷하다는 평이 공통입니다. Golf Monthly는 '반응이 매우 좋은 타감'과 '빠르게 굴러가는 롤'을, GolfWRX는 '토우·힐에 맞아도 공이 크게 벗어나지 않는다'고 평가했습니다. Plugged In Golf는 MAX S2S를 '써 본 퍼터 중 가장 쉬운 퍼터'라고 했습니다. 영국 The Club House는 네 모델을 모두 비교 테스트했습니다.</p>" + test_table(True) + \
"<h2>4. 모델별 장단점</h2>" + \
card("Odyssey", "TRTL DB (더블 벤드)", P("db"),
     "토우행 0°의 페이스 밸런스 모델입니다. 퍼터 헤드를 거의 일자로 움직이는 골퍼를 위한 기본 선택입니다.",
     ["The Club House 테스트에서 S와 함께 성공 개수 1위(60개 중 43개)", "The Club House: 스트로크 내내 매우 안정적", "무거운 추가 뒤쪽(15)에 있어 관성이 큰 세팅"],
     ["Odyssey 공식 페이지 기준 오른손만", "아크가 큰 스트로크에는 맞지 않을 수 있음"],
     "일자형 스트로크, 짧은 퍼트에서 방향이 흔들리는 분") + \
card("Odyssey", "TRTL S (슬랜트)", P("s") + "<br>" + P("gg"),
     "토우행 30°로, 살짝 원을 그리는 스트로크에 맞습니다. Golf Monthly와 GolfWRX가 리뷰한 모델입니다.",
     ["Golf Monthly: 깔끔한 모양에 높은 MOI, 정렬이 쉬움", "GolfWRX: 거리 조절이 쉽고 빗맞아도 방향 유지", "The Club House 성공 개수 공동 1위"],
     ["Golf Monthly: 페이스 홈에 젖은 잔디·흙이 잘 낌", "Odyssey 페이지 재고 표시 '2-3 Weeks'" + S("s", True), "오른손만"],
     "약한 아크 스트로크, 블레이드에서 말렛으로 넘어오는 분") + \
card("Odyssey", "TRTL CH (크랭크)", P("ch"),
     "샤프트 1개 분량 오프셋의 크랭크 넥, 토우행 20°입니다. 오프셋이 커서 손이 공보다 앞에 오기 쉬운 셋업입니다.",
     ["토우행 20°로 약한 아크에 무난", "4종 중 오프셋이 가장 큼 (Odyssey 스펙)"],
     ["The Club House 테스트에서 성공 개수가 가장 적었음(37개)", "The Club House: 넥 부분이 다소 투박해 보임", "오른손만"],
     "약한 아크에 오프셋 있는 퍼터를 좋아하는 분") + \
card("Odyssey", "TRTL MAX S2S (제로토크)", P("mx") + "<br>" + P("dk"),
     "기본형보다 조금 크고 MOI가 6,000에 가까운 제로토크 모델입니다(MyGolfSpy). Plugged In Golf는 다른 TRTL보다 MOI가 20% 높다고 전했습니다.",
     ["Plugged In Golf: '써 본 퍼터 중 가장 쉬운 퍼터', 빗맞아도 같은 거리", "헤드 375g으로 4종 중 가장 무거움", "DICK'S에서 왼손 선택 가능"],
     ["4종 중 가장 비쌈", "The Club House: S2S 전용 역테이퍼 그립이 마음에 들지 않았다", "묵직한 타감이 처음엔 낯설 수 있음(Plugged In Golf)"],
     "페이스가 열리고 닫히는 게 불안한 분, 제로토크 퍼터를 써 본 분, 왼손잡이") + \
"<h2>5. 시니어 골퍼라면 이것부터 확인하세요</h2>" + \
B.check([
 "<b>길이:</b> 네 모델 모두 33·34·35인치가 있습니다. 허리를 덜 숙이고 싶다고 무작정 긴 퍼터를 고르기보다, 셋업 자세에서 눈이 공 바로 위나 조금 안쪽에 오는 길이를 매장에서 확인하세요.",
 "<b>그립:</b> MAX S2S는 손목 움직임을 줄이는 역테이퍼형 전용 그립입니다. 손가락 관절이 불편하다면 그립 두께도 시타 때 함께 보세요.",
 "<b>무게:</b> 헤드가 355~375g으로 묵직한 편입니다. 짧은 퍼트에서 손이 떨리는 분께는 도움이 될 수 있지만, 빠른 그린에서 거리감은 직접 굴려 봐야 압니다.",
 "<b>홈 청소:</b> 페이스 홈에 젖은 잔디가 끼면 짧게 굴러갈 수 있다는 지적이 있으니(Golf Monthly), 아침 이슬 라운드에선 타월로 페이스를 한 번 닦아 주세요.",
 "<b>제로토크가 처음이라면:</b> 제로토크 퍼터 전반은 <a href='https://claude.ai/artifact/NWpmwJSA5cBGYK6q7ra3AY'>제로토크 퍼터 비교</a>에서 L.A.B.·Spider ZT와 함께 정리했습니다."]) + \
"<h2>6. 누구에게 맞고, 누구에게 안 맞을까</h2>" + \
TN(["이런 분이라면", "추천"], [
 ["말렛이 처음이지만 블레이드처럼 깔끔한 모양을 원함", "TRTL S"],
 ["일자 스트로크, 1~2m 퍼트에서 자주 빗나감", "TRTL DB"],
 ["제로토크 퍼터에 관심 있음, 왼손잡이", "TRTL MAX S2S"],
 ["강한 아크 스트로크(토우행 40° 이상이 맞음)", "TRTL보다는 토우행 큰 블레이드형 검토"],
 ["예산이 빠듯함", "TRTL은 정가 판매 중 — 이전 모델 할인이나 중고 검토"]]) + \
"<h3>이 글에서 다룬 퍼터 가격 보기</h3>" + B.picks([
 ("일자 스트로크", "Odyssey TRTL DB Putter", "토우행 0°, 페이스 밸런스."),
 ("약한 아크", "Odyssey TRTL S Putter", "토우행 30°, 리뷰 평가 좋음."),
 ("오프셋 선호", "Odyssey TRTL CH Putter", "크랭크 넥, 토우행 20°."),
 ("제로토크", "Odyssey Square 2 Square TRTL Max Putter", "375g, 가장 높은 MOI.")]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 확인 시점에 할인가는 없었습니다. 테스트 숫자는 각 리뷰에 나온 값이며 내 스트로크에서 똑같이 나온다는 뜻은 아닙니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("What:")+"Odyssey's new high-MOI TRTL (\"turtle\") mallet: three standard heads that differ only by neck (DB, S, CH) plus the zero-torque TRTL MAX S2S.",
 b("How to choose:")+"Straight stroke → DB (0° toe hang); slight arc → CH (20°) or S (30°); worried about face rotation → MAX S2S.",
 b("Price and release:")+"Standard models "+P("db", False)+", MAX S2S "+P("mx", False)+". "+RETAIL(False)+"."]) + \
"<p>Odyssey's <b>TRTL putters</b> arrived this fall and have been all over the year-end reviews: GolfWRX (Dec. 7), Plugged In Golf (Dec. 14), Golf Monthly and MyGolfSpy have all covered them. Odyssey's launch release says the four models were the <b>top four selling putters in Japan</b>, where they came out first. On tour, GOLF.com reported that Billy Horschel gained more than seven strokes putting over 12 rounds after switching to a TRTL.</p>" + \
"<p>It looks like one putter, but the <b>neck changes the toe hang (0°, 20° or 30°)</b>, and the zero-torque model also has a heavier head and a different grip. In a putter, matching toe hang to your stroke matters more than the price tag. This guide covers the official specs for all four, what reviewers liked and didn't, what senior golfers should check, and US prices we checked today (2026-12-28), each with its source and check date.</p>" + \
"<h2>1. The four TRTL models at a glance</h2>" + spec_table(False) + \
"<p>Every TRTL has <b>four swappable corner weights</b>. MyGolfSpy says two are light and two heavy; moving them shifts the center of gravity front, back, heel or toe and fine-tunes toe hang (GOLF.com). The GolfWRX reviewer found that moving the heavy weights forward gave a more blade-like feel. Golf Monthly suggests making those changes with a fitter rather than on your own.</p>" + \
"<h2>2. Match the model to your stroke</h2>" + stroke_table(False) + \
"<p>Not sure what kind of stroke you have? Enter your stroke shape and usual miss in our putter calculator below; it suggests toe hang, head shape and length. If it says face-balanced, start with the DB; if it says a little toe hang, try the CH or S first.</p>" + \
"<h2>3. What the reviewers found</h2>" + \
"<p>The new <b>Ai-Star insert</b> puts a firmer urethane face over an aluminum inner layer, and reviewers agree it gives more feedback than the Ai-Dual it replaces. Golf Monthly praised an \"incredibly responsive\" feel and quick roll; GolfWRX said putts don't travel far offline on heel or toe misses. Plugged In Golf called the MAX S2S \"the easiest putter I have ever used.\" The Club House in the UK tested all four side by side.</p>" + test_table(False) + \
"<h2>4. Pros and cons by model</h2>" + \
card("Odyssey", "TRTL DB (double bend)", P("db", False),
     "The face-balanced model with 0° toe hang — the default choice for a straight-back, straight-through stroke.",
     ["Tied for most putts holed in The Club House test (43 of 60)", "The Club House: very stable through the stroke", "Heavier weight at the back (15) for a high-inertia setup"],
     ["Right-handed only on Odyssey's page", "May not suit a strong arc"],
     "Straight strokes, and golfers who miss short putts offline", ko=False) + \
card("Odyssey", "TRTL S (slant)", P("s", False) + "<br>" + P("gg", False),
     "30° toe hang for a slight arc. This is the model Golf Monthly and GolfWRX reviewed.",
     ["Golf Monthly: high MOI in a clean shape, easy to aim", "GolfWRX: easy distance control and stays online on mishits", "Tied for most putts holed in The Club House test"],
     ["Golf Monthly: wet grass and dirt collect in the face grooves", "Odyssey's page showed '2-3 Weeks' availability" + S("s", False), "Right-handed only"],
     "Slight-arc strokes, and blade players trying a mallet", ko=False) + \
card("Odyssey", "TRTL CH (crank hosel)", P("ch", False),
     "A crank neck with full-shaft offset and 20° toe hang, which helps set the hands ahead of the ball.",
     ["20° toe hang works for a slight arc", "Most offset of the four (Odyssey spec)"],
     ["Fewest putts holed in The Club House test (37)", "The Club House: the neck looks a bit chunky", "Right-handed only"],
     "Slight-arc players who like offset", ko=False) + \
card("Odyssey", "TRTL MAX S2S (zero torque)", P("mx", False) + "<br>" + P("dk", False),
     "A slightly larger zero-torque head with MOI closer to 6,000 (MyGolfSpy); Plugged In Golf says MOI is 20% higher than the other TRTLs.",
     ["Plugged In Golf: \"the easiest putter I have ever used,\" with mishits rolling the same distance", "Heaviest head of the four at 375 g", "Left-handed option at DICK'S"],
     ["Most expensive of the four", "The Club House didn't like the S2S reverse-taper grip", "The dense feel can take getting used to (Plugged In Golf)"],
     "Golfers who worry about face rotation, zero-torque fans, left-handers", ko=False) + \
"<h2>5. What senior golfers should check first</h2>" + \
B.check([
 "<b>Length:</b> all four come in 33, 34 and 35 inches. Rather than going long just to stand taller, check in a store that your eyes sit over or just inside the ball at address.",
 "<b>Grip:</b> the MAX S2S uses a reverse-taper grip meant to quiet the wrists. If your finger joints bother you, test the grip size too.",
 "<b>Weight:</b> heads run 355–375 g, on the heavy side. That can steady shaky hands on short putts, but roll a few on fast greens before you decide.",
 "<b>Keep the grooves clean:</b> Golf Monthly found wet grass in the face grooves can make putts come up short, so wipe the face on dewy mornings.",
 "<b>New to zero torque?</b> Our <a href='https://claude.ai/artifact/NWpmwJSA5cBGYK6q7ra3AY'>zero-torque putter comparison</a> covers L.A.B. and Spider ZT too."]) + \
"<h2>6. Who it suits — and who it doesn't</h2>" + \
TN(["If you...", "Try"], [
 ["are new to mallets but want a clean, blade-like look", "TRTL S"],
 ["have a straight stroke and miss 3–6 footers", "TRTL DB"],
 ["are curious about zero torque, or play left-handed", "TRTL MAX S2S"],
 ["have a strong arc (40°+ toe hang fits)", "Look at a toe-hang blade instead"],
 ["are on a tight budget", "TRTL is at full price — look at discounted or used earlier models"]]) + \
"<h3>Check prices on putters in this guide</h3>" + B.picks([
 ("Straight stroke", "Odyssey TRTL DB Putter", "0° toe hang, face-balanced."),
 ("Slight arc", "Odyssey TRTL S Putter", "30° toe hang, well reviewed."),
 ("Likes offset", "Odyssey TRTL CH Putter", "Crank neck, 20° toe hang."),
 ("Zero torque", "Odyssey Square 2 Square TRTL Max Putter", "375 g, highest MOI.")], ko=False) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price; no sale prices were shown when we checked. Test numbers are what each review reported, not a promise for your stroke.</p>"

P_ = dict(file="blog-odyssey-trtl-putters.html", bg="trtl", calc="putter", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="퍼터", cat_en="Putters",
 title_ko="Odyssey TRTL 퍼터 4종 비교: 내 스트로크엔 어떤 넥이 맞을까",
 title_en="Odyssey TRTL putters compared: which of the four fits your stroke?",
 desc_ko="Odyssey TRTL DB·S·CH·MAX S2S 퍼터의 토우행·무게·리뷰 장단점, 시니어 체크 포인트, 출처를 단 미국 가격.",
 desc_en="Odyssey's TRTL DB, S, CH and MAX S2S putters compared: toe hang, head weight, review pros and cons, senior tips and sourced US prices.",
 sub_ko="이름은 하나지만 토우행은 0°·20°·30°·제로토크. 내 스트로크에 맞는 TRTL을 골라 봅니다.",
 sub_en="One name, four toe-hang setups: 0°, 20°, 30° and zero torque. Here's how to pick yours.",
 cta_ko=("내 스트로크에 맞는 퍼터 찾기","스트로크 모양과 미스 방향을 넣으면 토우행·헤드 모양·길이를 추천합니다.","퍼터 계산기 열기"),
 cta_en=("Find the putter that fits your stroke","Enter your stroke shape and usual miss for toe hang, head shape and length.","Open the putter calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("Odyssey press release — Odyssey Golf announces new TRTL putters (retail from Nov. 6; checked 2026-12-28)", U["pr"]),
  ("Odyssey — TRTL DB putter (specs and price, checked 2026-12-28)", U["db"]),
  ("Odyssey — TRTL S (Slant) putter (specs and price, checked 2026-12-28)", U["s"]),
  ("Odyssey — TRTL CH putter (specs and price, checked 2026-12-28)", U["ch"]),
  ("Odyssey — Square 2 Square TRTL MAX putter (specs and price, checked 2026-12-28)", U["mx"]),
  ("Golf Galaxy — Odyssey TRTL S putter (price checked 2026-12-28)", U["gg"]),
  ("DICK'S Sporting Goods — Odyssey TRTL Max Square 2 Square putter (price checked 2026-12-28)", U["dk"]),
  ("MyGolfSpy — Odyssey Finally Let The TRTL Out Of Its Shell", "https://mygolfspy.com/news-opinion/odyssey-finally-let-the-trtl-out-of-its-shell/"),
  ("GOLF.com — Odyssey's new TRTL putters", "https://golf.com/gear/putters/odyssey-new-trtl-putters/"),
  ("Plugged In Golf — Odyssey Golf announces new TRTL putters", "https://pluggedingolf.com/odyssey-golf-announces-new-trtl-putters/"),
  ("GolfWRX — Odyssey TRTL putter review", "https://golfwrx.com/790879/odyssey-trtl-putter-review-customizable-stability-meets-the-new-ai-star-insert/"),
  ("Golf Monthly — Odyssey TRTL S putter review", "https://www.golfmonthly.com/reviews/putters/odyssey-trtl-s-putter-review"),
  ("Plugged In Golf — Odyssey Square 2 Square TRTL MAX putter review", "https://pluggedingolf.com/odyssey-square-2-square-trtl-max-putter-review/"),
  ("The Club House — Odyssey TRTL review: the four options compared", "https://www.theclubhouse.blog/p/odyssey-trtl-review")])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
