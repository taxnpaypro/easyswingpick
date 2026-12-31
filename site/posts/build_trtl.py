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
LAB = {"gg": "Golf Galaxy", "dk": "DICK'S", "pr": ("오디세이 보도자료", "Odyssey press release")}
def S(k, ko):
    l = LAB.get(k, ("오디세이 공식", "Odyssey"))
    if isinstance(l, tuple): l = l[0 if ko else 1]
    return B.src(l, U[k], ko, D)
PRICE = {"db": "$349.99", "s": "$349.99", "ch": "$349.99", "mx": "$399.99", "gg": "$349.99", "dk": "$399.99"}
def P(k, ko=True): return PRICE[k] + S(k, ko)
RETAIL = lambda ko: ("미국 매장 판매 2026년 11월 6일 시작" if ko else "US retail since November 6, 2026") + S("pr", ko)

GLOSS = ("※ <b>'90° UP'은 무슨 뜻?</b> MAX S2S는 스트로크 중 페이스 회전을 최소화하도록 만든 제로토크 설계라(오디세이 설명, GOLF.com·Plugged In Golf 보도), 일반 퍼터처럼 '토우행 몇 도'로 표시하지 않고 오디세이가 '90° UP'으로 적었습니다(저희는 샤프트를 손가락에 올렸을 때 토우가 처지지 않고 위를 향한다는 표기로 읽었습니다). Plugged In Golf는 타감이 묵직해 일반 퍼터와 다르다고 했습니다. 페이스 밸런스(DB, 0°)와는 다른 개념입니다. 오프셋은 오디세이가 수치를 적지 않았습니다.",
         "<b>What does '90° UP' mean?</b> The MAX S2S is a zero-torque design built to minimize face rotation during the stroke (Odyssey's description, as reported by GOLF.com and Plugged In Golf), so Odyssey doesn't give it an ordinary toe-hang angle; its spec sheet says '90° UP' instead (our reading: balanced on a finger, the toe points up rather than hanging down). Plugged In Golf found its feel dense and different from a conventional putter, and it is not the same thing as face-balanced (the DB's 0°). Odyssey lists its offset as N/A.")

def spec_table(ko):
    H = ["", "TRTL DB", "TRTL S", "TRTL CH", "TRTL MAX S2S"]
    if ko:
        rows = [
         ["넥(호젤)", "더블 벤드", "슬랜트", "크랭크", "Square 2 Square (제로토크)"],
         ["토우행", "<b>0°</b> (페이스 밸런스)", "<b>30°</b>", "<b>20°</b>", "오디세이 표기 '90° UP' (아래 설명)"],
         ["오프셋", "샤프트 굵기의 3/4만큼", "샤프트 굵기의 반만큼", "샤프트 굵기 1개만큼", "오디세이 표기 없음"],
         ["헤드 무게", "355g", "355g", "360g", "<b>375g</b>"],
         ["코너 무게추 앞/뒤 (오디세이 표기, 단위 없음)", "5 / 15", "5 / 10", "2.5 / 10", "10 / 10"],
         ["길이", "33·34·35인치(약 84·86·89cm)", "33·34·35인치", "33·34·35인치", "33·34·35인치"],
         ["왼손", "오디세이 페이지엔 오른손만", "오디세이 페이지엔 오른손만", "오디세이 페이지엔 오른손만", "DICK'S에 왼손 선택지"],
        ]
        note = ("※ 스펙 출처: 각 모델의 오디세이 공식 제품 페이지(확인일 2026-12-28). 네 모델 모두 로프트 3°, 라이각 70°, SL 120 스틸 샤프트, Ai-Star 인서트입니다. "
                "그립은 DB·S·CH가 TRTL Pistol, MAX S2S는 전용 역테이퍼 그립(아래쪽이 더 굵은 그립, S2S TRTL Offset Reverse Taper 2.0)입니다. 관성모멘트(MOI)는 MyGolfSpy 기준 일반 모델이 5,000을 훌쩍 넘고, MAX는 6,000에 가깝습니다(단위 g·cm². Plugged In Golf는 MAX가 다른 TRTL보다 20% 높다고 적어, 두 매체 설명이 정확히 일치하지는 않습니다).<br>" + GLOSS[0])
    else:
        rows = [
         ["Neck (hosel)", "Double bend", "Slant", "Crank", "Square 2 Square (zero torque)"],
         ["Toe hang", "<b>0°</b> (face-balanced)", "<b>30°</b>", "<b>20°</b>", "Odyssey lists '90° UP' (see below)"],
         ["Offset (in shaft widths)", "3/4 shaft", "1/2 shaft", "Full shaft", "Odyssey lists N/A"],
         ["Head weight", "355 g", "355 g", "360 g", "<b>375 g</b>"],
         ["Corner weights front/back (Odyssey's numbers, no unit given)", "5 / 15", "5 / 10", "2.5 / 10", "10 / 10"],
         ["Lengths", "33, 34, 35 in", "33, 34, 35 in", "33, 34, 35 in", "33, 34, 35 in"],
         ["Left-handed", "Odyssey page: RH only", "Odyssey page: RH only", "Odyssey page: RH only", "LH option at DICK'S"],
        ]
        note = ("Specs: each model's Odyssey product page (checked 2026-12-28). All four have 3° loft, 70° lie, an SL 120 steel shaft and the Ai-Star insert. "
                "DB, S and CH come with the TRTL Pistol grip; the MAX S2S has its own reverse-taper grip (S2S TRTL Offset Reverse Taper 2.0). MyGolfSpy puts MOI at well over 5,000 for the standard heads and closer to 6,000 for the MAX (g·cm²; Plugged In Golf says the MAX is 20% higher than the other TRTLs, so the two sources describe it differently).<br>" + GLOSS[1])
    return TN(H, rows) + SM.format(note)

def stroke_table(ko):
    if ko:
        return TN(["내 스트로크", "맞는 토우행", "TRTL 모델"], [
         ["거의 일자로 왔다 갔다 (일자형)", "0° 안팎 (페이스 밸런스)", "<b>TRTL DB</b>"],
         ["살짝 원을 그림 (약한 아크)", "약 15~35°", "아크가 작으면 <b>TRTL CH</b>(20°), 조금 더 크면 <b>TRTL S</b>(30°). 애매하면 둘 다 굴려 보세요"],
         ["크게 원을 그림 (강한 아크)", "40° 이상", "기본 TRTL 중에는 맞는 모델이 없음 → 토우행이 큰 블레이드형"],
         ["스트로크와 관계없이 제로토크를 시도해 보고 싶음", "제로토크", "<b>TRTL MAX S2S</b>"]]) + SM.format(
         "※ 토우행 구간은 EasySwingPick 퍼터 계산기의 기준입니다(퍼터 피팅에서 흔히 쓰는 '스트로크 아크가 클수록 토우행을 크게' 원칙). 코너 무게추로는 토우행을 '미세 조정'할 수 있을 뿐이라(GOLF.com·Plugged In Golf), 강한 아크를 TRTL로 맞추기는 어렵습니다.")
    return TN(["Your stroke", "Toe hang that fits", "TRTL model"], [
     ["Nearly straight back and through", "About 0° (face-balanced)", "<b>TRTL DB</b>"],
     ["Slight arc", "About 15–35°", "Smaller arc: <b>TRTL CH</b> (20°); a bit more: <b>TRTL S</b> (30°). In between? Roll both"],
     ["Strong arc", "40°+", "No stock TRTL fits → look at a toe-hang blade"],
     ["Any stroke, but you want to try zero torque", "Zero torque", "<b>TRTL MAX S2S</b>"]]) + SM.format(
     "Toe-hang ranges follow the EasySwingPick putter calculator, which uses the common fitting rule: the more your stroke arcs, the more toe hang you need. The corner weights only fine-tune toe hang (GOLF.com, Plugged In Golf), so they won't turn a TRTL into a strong-arc putter.")

def test_table(ko):
    H = ["모델", "3~15피트(약 1~4.5m) 퍼트 60개 중 넣은 개수"] if ko else ["Model", "Holed from 3–15 ft, of 60"]
    return TN(H, [["TRTL DB", "43"], ["TRTL S", "43"], ["TRTL MAX S2S", "41"], ["TRTL CH (크랭크)" if ko else "TRTL CH (crank)", "37"]]) + SM.format(
     "※ 출처: The Club House 리뷰(영국, 2026-11-22). 리뷰어 한 명이 거리별 6개씩 두 번 친 소규모 테스트라 모델 간 차이를 일반화하기는 어렵습니다. 같은 리뷰에서 네 모델을 합쳐 롱퍼트 48개(거리는 리뷰에 명시 안 됨) 중 47개가 3피트(약 90cm) 안에 멈췄습니다."
     if ko else
     "Source: The Club House review (UK, 2026-11-22). One reviewer, two rounds of six putts per distance — a small test, so don't read too much into the gaps. In the same review, across all four models, 47 of 48 lag putts (distance not stated) finished within 3 feet.")

def method(ko):
    if ko:
        return ("<div class='note'><b>이 글은 이렇게 만들었습니다</b> 글: EasySwingPick 편집팀(퍼터 피팅 계산기 제작, <a href='/about'>편집팀 소개 보기</a>). "
                "<b>저희가 직접 쳐 보지는 않았습니다.</b> 네 모델의 오디세이 공식 스펙 페이지(2026-12-28 확인)와 실제로 쳐 본 매체 리뷰 4건(GolfWRX, Golf Monthly, The Club House, Plugged In Golf)과 MyGolfSpy·GOLF.com의 출시 기사를 비교했습니다. "
                "리뷰끼리 일치하는 점과 엇갈리는 점을 나눈 뒤, 저희 퍼터 계산기의 토우행 기준으로 스트로크별 모델을 골랐습니다. 가격은 모두 판매처 페이지를 직접 열어 확인일과 함께 적었습니다. "
                "'가격 보기'·'다른 매장 가격' 버튼은 모두 제휴 링크이며, 추천에는 영향을 주지 않습니다. 마지막 확인: 2026-12-30.</div>")
    return ("<div class='note'><b>How we made this guide</b> By the EasySwingPick editors, who build the site's putter-fitting calculator (<a href='/about'>about us</a>). "
            "<b>We did not hit these putters ourselves.</b> We compared Odyssey's spec pages for all four models (checked 2026-12-28) with four hands-on reviews (GolfWRX, Golf Monthly, The Club House, Plugged In Golf) plus launch coverage from MyGolfSpy and GOLF.com, "
            "separated where reviewers agree from where they don't, and matched models to strokes with our calculator's toe-hang rules. Every price comes from a store or maker page we opened, with its check date. "
            "'Check price' and 'Compare price' buttons are both affiliate links; they don't change our picks. Last updated 2026-12-30.</div>")

def disagree(ko):
    if ko:
        return ("<h2>5. 리뷰가 엇갈리는 지점 (EasySwingPick 정리)</h2>" + TN(["쟁점", "긍정 쪽", "부정·유보 쪽", "이렇게 확인하세요"], [
          ["Twin Track(두 줄) 정렬선", "GolfWRX: 바로 편하게 조준, Golf Monthly: 조준에 여러모로 도움", "The Club House: 확신이 덜함, 햇빛에 가운데 선이 그림자를 만들 수 있음", "매장에서 2m 거리 목표에 5번 조준해 보고, 선이 오히려 헷갈리면 다른 정렬선 모델로"],
          ["코너 무게추", "GolfWRX: 무거운 추를 앞으로 → 블레이드 같은 느낌, 아크 스트로크에 어울릴 수 있음 / 뒤로 → 일자 스트로크에 어울릴 수 있음", "MyGolfSpy: 무게 시스템에는 아직 확신이 덜함", "처음엔 기본 무게 그대로 쓰고, 바꿀 때는 GolfWRX의 앞/뒤 기준을 피팅 전문가와 확인"],
                    ["MAX S2S", "Plugged In Golf: 써 본 퍼터 중 가장 쉬움", "The Club House: 전용 그립이 불편 / Plugged In Golf: 묵직한 타감이 처음엔 낯섦", "그립을 쥐어 보고 불편하면 일반 TRTL 검토"]]))
    return ("<h2>5. Where the reviews disagree (our read)</h2>" + TN(["Issue", "For", "Against / unsure", "How to check"], [
      ["Twin Track alignment", "GolfWRX: comfortable lining up right away; Golf Monthly: comprehensive aim assist", "The Club House: less convinced; the raised center line can cast a shadow in sun", "In the store, aim five putts at a 6-ft target; if the lines confuse you, pick a different alignment style"],
      ["Corner weights", "GolfWRX: heavy weights forward feel more like a blade and may suit an arc; back may suit straight-back, straight-through", "MyGolfSpy: not yet sold on the weight system", "Start with stock weights; if you change them, check GolfWRX's front/back rule with a fitter"],
            ["MAX S2S", "Plugged In Golf: 'the easiest putter I have ever used'", "The Club House disliked the S2S grip; Plugged In Golf found the dense feel took getting used to", "Hold the grip in store; if it bothers you, try a standard TRTL"]]))

def samples(ko):
    # EasySwingPick putter calculator, run 2026-12-30 (deploy/putter, QA harness). Its model list doesn't include TRTL yet,
    # so the TRTL column is our mapping of its output onto the four TRTL specs.
    if ko:
        return ("<h2>3. 예시 골퍼 3명을 저희 계산기로 돌려 봤습니다</h2><p>EasySwingPick 퍼터 계산기에 시니어 골퍼 3명의 예시 입력을 넣어 봤습니다(2026-12-30). 계산기가 추천한 헤드 균형과 길이를 TRTL 스펙에 맞춰 보면 이렇습니다.</p>" +
          TN(["예시 골퍼", "계산기 결과", "맞는 TRTL과 이유"], [
           ["70세, 키 5'7\"(약 170cm), 일자형, 오른쪽으로 밀림", "제로토크, 말렛, 34인치(약 86cm), 여러 줄 정렬선", "<b>MAX S2S</b> 34인치(계산기 첫 추천) 또는 <b>DB</b> 34인치(페이스 밸런스, 더 저렴). 계산기 설명은 '일자형엔 페이스 밸런스나 제로토크가 맞고, 밀리는 미스에는 정렬이 쉬운 헤드를 우선'이었고, 첫 추천은 제로토크 말렛이었습니다. 둘 다 굴려 보고, 차이가 없으면 더 저렴한 DB"],
           ["66세, 키 5'10\"(약 178cm), 약한 아크, 왼쪽으로 당김", "약한 토우행(그래프상 약 25°, 15~35° 구간), 말렛, 34인치, 굵은 그립", "<b>TRTL S</b>(30°) 또는 <b>CH</b>(20°) 34인치. 계산기의 25°는 두 모델 사이라 둘 다 굴려 보세요. 오디세이 페이지에 굵은 그립 옵션은 없어, 그립 교체는 매장에 문의"],
           ["72세, 키 5'5\"(약 165cm), 스트로크 모름, 짧은 퍼트 불안", "제로토크, 말렛, 33인치(약 84cm), 굵은 그립", "<b>TRTL MAX S2S</b> 33인치. 스트로크를 모르면 계산기는 가장 흔한 약한 아크로 보지만, '짧은 퍼트가 불안하다'는 답이 있으면 계산기 규칙상 제로토크를 우선합니다. 굵은 그립은 무게가 달라 스윙웨이트와 느낌이 바뀌니 교체 전 시타해 보세요"]]) +
          SM.format("※ 계산기의 모델 목록에는 아직 TRTL이 없어, 오른쪽 열은 계산기 결과를 오디세이 스펙에 맞춰 본 저희의 판단입니다."))
    return ("<h2>3. Three sample golfers through our calculator</h2><p>We ran three sample senior golfers through the EasySwingPick putter calculator (2026-12-30). Here is how its head-balance and length output maps onto the TRTL specs.</p>" +
      TN(["Sample golfer", "Calculator output", "Matching TRTL and why"], [
       ["Age 70, 5'7\", straight stroke, pushes right", "Zero torque, mallet, 34\", multi-line alignment", "<b>MAX S2S</b> at 34\" (the calculator's first pick) or <b>DB</b> (face-balanced, costs less). The calculator's own explanation: a straight stroke suits face-balanced or zero-torque heads, and a push favors heads that are easy to align; its first pick was a zero-torque mallet. Roll both; if you can't tell them apart, the DB costs less"],
       ["Age 66, 5'10\", slight arc, pulls left", "Slight toe hang (about 25° on its chart, 15–35° band), mallet, 34\", oversize grip", "<b>TRTL S</b> (30°) or <b>CH</b> (20°) at 34\". The calculator's 25° sits between them, so roll both. Odyssey's pages list no oversize-grip option, so ask the store about a regrip"],
       ["Age 72, 5'5\", stroke unknown, nervous on short putts", "Zero torque, mallet, 33\", oversize grip", "<b>TRTL MAX S2S</b> at 33\". With the stroke unknown the calculator assumes the most common slight arc, but under its rules 'nervous on short putts' moves zero torque to the top. A heavier oversize grip changes swingweight and feel, so try it before you regrip"]]) +
      SM.format("The calculator's model list doesn't include the TRTL yet, so the right-hand column is our judgment, mapping its output onto Odyssey's specs."))

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("무엇:")+"오디세이(Odyssey)의 흔들림이 적은(고관성) 새 말렛 퍼터 TRTL(터틀). 헤드는 거의 같고 넥에 따라 토우행·오프셋이 다른 기본형 3종(DB·S·CH)과 제로토크 TRTL MAX S2S, 모두 4종입니다.",
 b("고르는 법:")+"일자형이면 DB(토우행 0°)부터, 밀리는 미스가 있으면 MAX S2S도 함께. 약한 아크라면 CH(20°)와 S(30°)를 나란히 굴려 보고 아크가 작으면 CH, 조금 크면 S. MAX S2S는 가장 비싸니 매장에서 제로토크 특유의 느낌이 마음에 들 때만. 모르겠다면 1번의 30초 확인부터.",
 b("가격·출시:")+"기본형 "+P("db")+", MAX S2S "+P("mx")+". "+RETAIL(True)+".", b("살까 말까:")+"지금 퍼터가 내 스트로크의 토우행과 이미 맞고 잘 들어간다면 바꿀 이유가 크지 않습니다. 살 때는 시타 → 구입할 길이 확인 → 매장 반품 조건 확인 순서로."]) + method(True) + \
"" + \
"<p style='font-size:.9rem'><b>용어 정리</b> · <b>넥(호젤)</b>: 샤프트와 헤드를 잇는 목 부분 · <b>토우행</b>: 퍼터 샤프트를 손가락에 수평으로 올렸을 때 헤드 앞끝(토우)이 아래로 처지는 각도 · <b>아크</b>: 스트로크 때 퍼터 헤드가 몸 안쪽으로 그리는 원 · <b>오프셋</b>: 샤프트가 페이스보다 앞에 있는 정도 · <b>페이스 밸런스</b>: 토우행 0°, 페이스가 하늘을 보는 상태 · <b>제로토크</b>: 스트로크 중 헤드가 스스로 열리거나 닫히려는 힘이 거의 없도록 만든 설계 · <b>말렛</b>: 뒤쪽이 크고 넓은 퍼터 헤드</p>" + \
"<h2>1. 내 스트로크에 맞는 모델 고르기</h2>" + stroke_table(True) + \
"<p><b>집에서 30초 확인법:</b> 바닥에 클럽 하나를 목표 방향으로 놓고, 그 위에서 평소처럼 퍼팅 동작을 해 보세요. 퍼터 헤드가 백스윙 때 클럽 선을 따라 거의 그대로 움직이면 일자형, 몸 안쪽으로 살짝 들어왔다 나가면 약한 아크, 눈에 띄게 크게 돌면 강한 아크입니다. 휴대폰으로 위에서 찍어 보면 더 정확합니다. 1m(3피트) 퍼트 10개를 쳐서 공이 홀 왼쪽이나 오른쪽으로 자주 빗나간다면, 먼저 7번의 눈 위치 확인으로 조준 문제가 아닌지 보고 나서 매장에서 제로토크(MAX S2S)도 비교해 보세요. 페이스 회전이 줄어드는지 직접 측정한 출처는 없고, Plugged In Golf 리뷰어가 빗맞아도 거리가 일정했다고 전했을 뿐입니다. 그래도 헷갈리면 아래 퍼터 계산기에 스트로크 모양과 미스 방향을 넣어 보세요. 토우행·헤드 모양·길이를 추천해 줍니다.</p>" + \
"<h2>2. TRTL 4종 한눈에 비교</h2>" + spec_table(True) + \
"<p>네 모델 모두 헤드 네 모서리에 <b>교체식 무게추</b>가 있습니다. MyGolfSpy에 따르면 기본형은 두 개가 가볍고 두 개가 무거우며(MAX S2S는 오디세이 표기상 앞뒤 모두 10), 위치를 바꾸면 무게중심이 앞·뒤·힐·토우 쪽으로 움직이고 토우행도 조금 달라집니다(GOLF.com).</p>" + \
samples(True) + \
"<h2>4. 리뷰에서 나온 실제 사용감</h2>" + \
"<p>새 <b>Ai-Star 인서트</b>는 알루미늄 안쪽 층 위에 더 단단한 우레탄을 얹은 2중 구조입니다(GOLF.com·Golf Monthly). GolfWRX는 이전 Ai-Dual보다 공이 맞는 느낌이 손에 더 잘 전해진다고 했고, The Club House는 거칠지 않으면서 더 단단하고 확실한 타감이라고 평가했습니다. Golf Monthly는 타감 반응이 아주 좋고 공이 빨리 굴러 나간다고 했고, GolfWRX(리뷰어가 쓴 모델은 TRTL S)는 토우나 힐에 맞아도 공이 크게 벗어나지 않는다고 했습니다. 영국 The Club House는 네 모델을 모두 비교했습니다.</p>" + test_table(True) + \
disagree(True) + \
"<h3>근거는 얼마나 탄탄한가 (저희 종합)</h3>" + TN(["모델", "직접 쳐 본 리뷰", "근거 요약"], [
 ["TRTL S", "3건 (Golf Monthly, GolfWRX, The Club House)", "가장 많이 검증됨, 대체로 긍정적"],
 ["TRTL MAX S2S", "2건 (Plugged In Golf, The Club House)", "'가장 쉬운 퍼터' 평 vs 그립 불만, 페이스 회전 감소는 측정된 적 없음"],
 ["TRTL DB", "1건 (The Club House)", "안정적이라는 평, 소규모 테스트 공동 1위"],
 ["TRTL CH", "1건 (The Club House)", "소규모 테스트 최하위, 넥이 투박하다는 평"]]) + SM.format("※ 한 모델만 시타할 수 있다면, 약한 아크인 분은 근거가 가장 많은 S부터 보세요.") + \
"<h2>6. 모델별 장단점</h2>" + \
card("", "Odyssey TRTL DB (더블 벤드)", P("db"),
     "토우행 0°의 페이스 밸런스 모델. 일자형 스트로크의 기본 선택이며, 3번 표 첫 번째 예시 골퍼의 두 후보 중 하나입니다.",
     ["The Club House: 스트로크 내내 매우 안정적", "MAX S2S와 스트로크 적합도가 같을 때 더 저렴한 선택"],
     ["아크가 있는 스트로크에는 토우행이 맞지 않음"],
     "일자형 스트로크인 분") + \
card("", "Odyssey TRTL S (슬랜트)", P("s") + "<br>" + P("gg"),
     "토우행 30°, 오프셋 샤프트 굵기의 반만큼. 리뷰가 가장 많은 모델(Golf Monthly·GolfWRX·The Club House)입니다.",
     ["Golf Monthly: 깔끔한 모양에 높은 MOI, 정렬이 쉬움", "GolfWRX: 거리 조절이 쉽고 빗맞아도 방향 유지"],
     ["Golf Monthly: 페이스 홈에 젖은 잔디·흙이 잘 낌", "오디세이 공식몰 재고 표시 '2-3 Weeks'(2~3주 소요)" + S("s", True)],
     "약한 아크 스트로크, 블레이드에서 말렛으로 넘어오는 분") + \
card("", "Odyssey TRTL CH (크랭크)", P("ch"),
     "토우행 20°, 오프셋 샤프트 굵기 1개만큼(기본형 3종 중 가장 큼). 아크가 작은 편인 골퍼용입니다.",
     ["4종 중 유일한 토우행 20°라 아크가 작은 골퍼에게 맞음", "기본형 중 오프셋이 가장 커서(샤프트 굵기 1개) 손이 공보다 앞에 오는 셋업을 좋아하는 분께 익숙함"],
     ["The Club House: 넥 부분이 다소 투박해 보임", "오프셋이 큰 모양이 어색하게 보이는 분에게는 맞지 않음"],
     "아크가 작은 편이고 오프셋 있는 모양이 익숙한 분") + \
card("", "Odyssey TRTL MAX S2S (제로토크)", P("mx") + "<br>" + P("dk"),
     "기본형보다 조금 큰(MyGolfSpy·GOLF.com) 제로토크 헤드(375g), MOI는 6,000(g·cm²)에 가깝습니다(MyGolfSpy). 3번 표의 세 번째 예시 골퍼에게 맞습니다.",
     ["Plugged In Golf: '써 본 퍼터 중 가장 쉬운 퍼터', 빗맞아도 같은 거리", "DICK'S에서 왼손 선택 가능"],
     ["4종 중 가장 비쌈", "그립·타감에 대한 엇갈린 평은 5번 표 참고"],
     "제로토크 설계를 시도해 보고 싶은 분, 왼손잡이인 분") + \
"<h2>7. 시니어 골퍼라면 이것부터 확인하세요</h2>" + \
B.check([
 "<b>길이:</b> 기본 길이는 33·34·35인치이며 35인치가 가장 깁니다. 팔을 편하게 늘어뜨렸을 때 손이 어깨 바로 아래에 오고, 퍼터 바닥(솔)이 땅에 평평하게 닿는 길이를 고르세요. 구입할 길이로 직접 굴려 본 뒤 결정하세요.",
 "<b>눈 위치(일반적인 피팅 방법):</b> 셋업 자세에서 주로 쓰는 눈 높이에서 공을 떨어뜨려 보세요. 바닥의 공 바로 위나 조금 안쪽에 떨어지면 눈 위치가 좋은 것이고, 많이 벗어나면 자세나 길이를 피팅 전문가와 조정하세요.",
 "<b>라이각:</b> 네 모델 모두 라이각 70°입니다. 손을 높이 들고 서면 토우가, 손을 낮추고 많이 숙이면 힐이 들릴 수 있습니다. 라이각 조정은 피팅 전문가와 상의하세요. 오디세이 페이지에는 33·34·35인치와 70°만 나와 있어 맞춤 라이각 제공 여부는 확인하지 못했습니다. Golf Galaxy·DICK'S 같은 매장에 시타와 라이각 점검이 가능한지 미리 물어보세요.",
 "<b>그립:</b> MAX S2S는 전용 역테이퍼 그립입니다. 손가락 관절이 불편하다면 시타 때 그립 두께가 맞는지 함께 보세요. 굵은 그립은 보통 더 무거워서 헤드가 가볍게 느껴질 수 있습니다(일반적인 피팅 지식).",
 "<b>무게:</b> 헤드는 355~375g입니다(오디세이 스펙). 지금 쓰는 퍼터와 무게 차이가 느껴지는지, 빠른 그린에서 거리감은 어떤지 직접 굴려 보세요.",
 "<b>홈 청소:</b> 페이스 홈에 젖은 잔디가 끼면 짧게 굴러갈 수 있다는 지적이 있으니(Golf Monthly), 이슬 내린 아침 라운드에선 타월로 페이스를 한 번 닦아 주세요.",
 "<b>제로토크가 처음이라면:</b> L.A.B.·Spider ZT까지 비교한 <a href='https://claude.ai/artifact/NWpmwJSA5cBGYK6q7ra3AY'>제로토크 퍼터 글</a>을 참고하세요."]) + \
"<h2>8. TRTL이 맞지 않는 경우</h2>" + \
TN(["이런 분이라면", "대신 볼 것"], [
 ["강한 아크 스트로크(토우행 40° 이상이 맞음)", "토우행이 큰 블레이드형. 계산기에 '강한 아크'를 넣으면 PING PLD Anser 같은 블레이드를 추천합니다"],
 ["왼손잡이인데 DB·S·CH를 원함", "오디세이 페이지 기준 오른손만 — 왼손은 MAX S2S(DICK'S)"],
 ["예산이 빠듯함", "TRTL은 정가 판매 중. 이전 오디세이 Ai-DUAL·S2S 모델은 저희 '<a href='https://claude.ai/artifact/JcP6M1R2JwKM38jouZpLhy'>2026 인기 퍼터</a>'와 '<a href='https://claude.ai/artifact/NWpmwJSA5cBGYK6q7ra3AY'>제로토크 퍼터 비교</a>' 글에 정리했습니다"]]) + \
"<p style='font-size:.85rem;color:var(--muted)'>가격은 판매처와 시점에 따라 다르고, 각 가격 옆 확인일 이후 바뀔 수 있습니다. 확인 시점에 할인가는 없었습니다. 테스트 숫자는 각 리뷰에 나온 값이며 내 스트로크에서 똑같이 나온다는 뜻은 아닙니다.</p>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("What:")+"Odyssey's new high-MOI TRTL (\"turtle\") mallet: three nearly identical standard heads whose neck sets toe hang and offset (DB, S, CH), plus the zero-torque TRTL MAX S2S.",
 b("How to choose:")+"Straight stroke: DB (0° toe hang) first; if you also push putts, roll the MAX S2S too. Slight arc: roll the CH (20°) and S (30°) side by side, CH if your arc is smaller, S if a bit bigger. The MAX S2S costs the most, so pick it only if you like the zero-torque feel in the store. Not sure? Start with the 30-second check in section 1.",
 b("Price and release:")+"Standard models "+P("db", False)+", MAX S2S "+P("mx", False)+". "+RETAIL(False)+".", b("Buy or keep?")+"If your current putter already matches your stroke's toe hang and you hole putts with it, there's little reason to switch. If you buy: demo it, confirm the length, and check the store's return policy."]) + method(False) + \
"" + \
"<p style='font-size:.9rem'><b>Quick terms</b> · <b>Neck (hosel)</b>: the part joining shaft and head · <b>Toe hang</b>: how far the toe drops when you balance the shaft on a finger · <b>Arc</b>: how much the putter head swings inside during the stroke · <b>Offset</b>: how far the shaft sits ahead of the face · <b>Face-balanced</b>: 0° toe hang, the face points at the sky · <b>Zero torque</b>: a head built to have almost no tendency to twist open or closed · <b>Mallet</b>: a head with a large, deep back</p>" + \
"<h2>1. Match the model to your stroke</h2>" + stroke_table(False) + \
"<p><b>A 30-second home check:</b> lay a club on the floor pointing at your target and make your normal stroke over it. If the putter head tracks the club line almost the whole way, your stroke is straight; if it drifts a little inside on the way back, it's a slight arc; if it swings well inside, it's a strong arc. Filming from above with your phone makes it easier to see. If 10 three-foot putts often start left or right of the hole, add the zero-torque MAX S2S to your store test list; but first rule out aim with the eye-position check in section 7. No source measured the reduced face rotation itself; one reviewer (Plugged In Golf) reported consistent distance on mishits. Still unsure? Enter your stroke shape and usual miss in our putter calculator below for toe hang, head shape and length.</p>" + \
"<h2>2. The four TRTL models at a glance</h2>" + spec_table(False) + \
"<p>Every TRTL has <b>four swappable corner weights</b>. On the standard heads MyGolfSpy says two are light and two heavy (Odyssey lists the MAX S2S as 10 front and 10 back); moving them shifts the center of gravity front, back, heel or toe and changes toe hang slightly (GOLF.com).</p>" + \
samples(False) + \
"<h2>4. What the reviewers found</h2>" + \
"<p>The new <b>Ai-Star insert</b> puts a firmer urethane face over an aluminum inner layer (GOLF.com, Golf Monthly). GolfWRX found it gives more feedback than the Ai-Dual it replaces, and The Club House called it firmer and more positive at impact without becoming harsh. Golf Monthly praised an \"incredibly responsive\" feel and quick roll; GolfWRX (whose reviewer played the TRTL S) said putts don't travel far offline on heel or toe misses. The Club House in the UK tested all four side by side.</p>" + test_table(False) + \
disagree(False) + \
"<h3>How strong is the evidence? (our summary)</h3>" + TN(["Model", "Hands-on reviews", "Evidence"], [
 ["TRTL S", "3 (Golf Monthly, GolfWRX, The Club House)", "Most tested, mostly positive"],
 ["TRTL MAX S2S", "2 (Plugged In Golf, The Club House)", "'Easiest putter' vs. grip complaints; reduced face rotation never measured"],
 ["TRTL DB", "1 (The Club House)", "Called very stable; tied best in a small test"],
 ["TRTL CH", "1 (The Club House)", "Lowest in a small test; neck called chunky"]]) + SM.format("If you can demo only one and your stroke has a slight arc, start with the S, which has the most evidence behind it.") + \
"<h2>6. Pros and cons by model</h2>" + \
card("", "Odyssey TRTL DB (double bend)", P("db", False),
     "The face-balanced model with 0° toe hang: the default for a straight stroke, and one of two options for the first sample golfer in section 3.",
     ["The Club House: very stable through the stroke", "The cheaper pick when it suits your stroke as well as the MAX S2S"],
     ["Wrong toe hang for an arcing stroke"],
     "Golfers with a straight stroke", ko=False) + \
card("", "Odyssey TRTL S (slant)", P("s", False) + "<br>" + P("gg", False),
     "30° toe hang and half-shaft offset. The most-reviewed model (Golf Monthly, GolfWRX, The Club House).",
     ["Golf Monthly: high MOI in a clean shape, easy to aim", "GolfWRX: easy distance control and stays online on mishits"],
     ["Golf Monthly: wet grass and dirt collect in the face grooves", "Odyssey's page showed '2-3 Weeks' availability" + S("s", False)],
     "Slight-arc strokes, and blade players trying a mallet", ko=False) + \
card("", "Odyssey TRTL CH (crank hosel)", P("ch", False),
     "20° toe hang and full-shaft offset, the most of the three standard models. For golfers with a smaller arc.",
     ["The only 20° option of the four, for a smaller arc", "The most offset of the standard models (full shaft), familiar if you like your hands ahead of the ball"],
     ["The Club House: the neck looks a bit chunky", "Not for golfers who dislike seeing lots of offset at address"],
     "Smaller-arc golfers who like an offset look", ko=False) + \
card("", "Odyssey TRTL MAX S2S (zero torque)", P("mx", False) + "<br>" + P("dk", False),
     "A zero-torque head slightly larger than the standard ones (MyGolfSpy, GOLF.com), 375 g with MOI closer to 6,000 g·cm² (MyGolfSpy). A fit for the third sample golfer in section 3.",
     ["Plugged In Golf: \"the easiest putter I have ever used,\" with mishits rolling the same distance", "Left-handed option at DICK'S"],
     ["Most expensive of the four", "Mixed views on its grip and feel: see section 5"],
     "Golfers who want to try a zero-torque design, left-handers", ko=False) + \
"<h2>7. What senior golfers should check first</h2>" + \
B.check([
 "<b>Length:</b> stock lengths are 33, 34 and 35 inches, so 35 is the longest. Pick the length where your arms hang relaxed with your hands under your shoulders and the sole sits flat. Roll the exact length you'll buy before deciding.",
 "<b>Eye position (a standard fitting check):</b> at address, drop a ball from your dominant eye. It should land on or just inside the ball on the ground; if it lands well off, adjust posture or length with a fitter.",
 "<b>Lie angle:</b> all four are 70°. With your hands high the toe can sit up; with your hands low and a lot of bend, the heel can. Ask a fitter before any lie adjustment. Odyssey's pages list only 33/34/35 in and 70°, so we couldn't confirm custom lie. Ask a store such as Golf Galaxy or DICK'S whether they can demo it and check the lie.",
 "<b>Grip:</b> the MAX S2S has its own reverse-taper grip. If your finger joints bother you, check the grip size when you test it. Oversize grips are usually heavier, which can make the head feel lighter (general fitting knowledge).",
 "<b>Weight:</b> heads are 355–375 g (Odyssey spec). Compare with your current putter and roll a few on fast greens before deciding.",
 "<b>Keep the grooves clean:</b> Golf Monthly found wet grass in the face grooves can make putts come up short, so wipe the face on dewy mornings.",
 "<b>New to zero torque?</b> Our <a href='https://claude.ai/artifact/NWpmwJSA5cBGYK6q7ra3AY'>zero-torque putter comparison</a> covers L.A.B. and Spider ZT too."]) + \
"<h2>8. When to skip the TRTL</h2>" + \
TN(["If you...", "Look at instead"], [
 ["have a strong arc (40°+ toe hang fits)", "A toe-hang blade; with 'strong arc' entered, our calculator suggested blades such as the PING PLD Anser"],
 ["are left-handed and want the DB, S or CH", "Odyssey lists them right-handed only; lefties can get the MAX S2S (DICK'S)"],
 ["are on a tight budget", "TRTL is at full price. Earlier Odyssey Ai-DUAL and S2S models are covered in our <a href='https://claude.ai/artifact/JcP6M1R2JwKM38jouZpLhy'>2026 hottest putters</a> and <a href='https://claude.ai/artifact/NWpmwJSA5cBGYK6q7ra3AY'>zero-torque putter</a> guides"]]) + \
"<p style='font-size:.85rem;color:var(--muted)'>Prices vary by store and may have changed since the check date shown next to each price; no sale prices were shown when we checked. Test numbers are what each review reported, not a promise for your stroke.</p>"

P_ = dict(file="blog-odyssey-trtl-putters.html", bg="trtl", calc="putter", en_first=True, mko="2026년 12월", men="December 2026",
 cat_ko="퍼터", cat_en="Putters",
 title_ko="오디세이 TRTL 퍼터 4종 비교: 내 스트로크엔 어떤 넥?",
 title_en="Odyssey TRTL putters compared: which neck fits your stroke?",
 desc_ko="Odyssey TRTL DB·S·CH·MAX S2S 퍼터의 토우행·무게·리뷰 장단점, 시니어 체크 포인트, 출처를 단 미국 가격.",
 desc_en="TRTL DB vs S vs CH vs MAX S2S by toe hang, with review evidence and US prices. 내 스트로크에 맞는 TRTL 넥과 미국 가격 정리.",
 sub_ko="헤드는 거의 같고 넥이 다릅니다. 내 스트로크로 고르세요.",
 sub_en="Nearly the same head, different necks: pick by your stroke.",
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
  ("MyGolfSpy — Odyssey Finally Let The TRTL Out Of Its Shell (2026-10-28)", "https://mygolfspy.com/news-opinion/odyssey-finally-let-the-trtl-out-of-its-shell/"),
  ("GOLF.com — Odyssey's new TRTL putters (2026-10-29)", "https://golf.com/gear/putters/odyssey-new-trtl-putters/"),
  ("Plugged In Golf — Odyssey Golf announces new TRTL putters (2026-10-28)", "https://pluggedingolf.com/odyssey-golf-announces-new-trtl-putters/"),
  ("GolfWRX — Odyssey TRTL putter review (2026-12-07)", "https://golfwrx.com/790879/odyssey-trtl-putter-review-customizable-stability-meets-the-new-ai-star-insert/"),
  ("Golf Monthly — Odyssey TRTL S putter review (2026-10-28)", "https://www.golfmonthly.com/reviews/putters/odyssey-trtl-s-putter-review"),
  ("Plugged In Golf — Odyssey Square 2 Square TRTL MAX putter review (2026-12-14)", "https://pluggedingolf.com/odyssey-square-2-square-trtl-max-putter-review/"),
  ("The Club House — Odyssey TRTL review: the four options compared (2026-11-22)", "https://www.theclubhouse.blog/p/odyssey-trtl-review")])
open(ROOT + '/site/' + P_["file"], 'w').write(B.page(P_))
print("ok")
