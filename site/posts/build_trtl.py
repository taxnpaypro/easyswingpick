import os as _o; ROOT = _o.path.dirname(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))))
import sys
sys.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import build as B
b = lambda s: f"<b style='display:inline;color:#fff'>{s}</b> "

STY = """<style>
.mc{border:1px solid var(--line);border-radius:16px;padding:18px;margin:16px 0;box-shadow:0 1px 2px rgba(15,42,61,.05)}
.mc .top{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap}
.mc .br{font-size:.72rem;font-weight:700;letter-spacing:.8px;color:var(--muted);text-transform:uppercase}
.mc h3{margin:2px 0 4px;font-size:1.15rem}
.mc .pr{font-size:.85rem;font-weight:700;color:var(--navy);background:var(--bg);border-radius:8px;padding:3px 9px}
.mc .one{color:var(--muted);font-size:.92rem;margin:6px 0 12px}
.pcx{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.pcx div{border-radius:12px;padding:12px 14px;font-size:.9rem}
.pcx .p{background:var(--green-l)}.pcx .c{background:#fdecee}
.pcx b{display:block;font-size:.75rem;letter-spacing:.6px;margin-bottom:6px}
.pcx .p b{color:var(--green)}.pcx .c b{color:#b3261e}
.pcx ul{margin:0;padding-left:18px}.pcx li{margin-bottom:4px}
.mc .fit{margin-top:10px;font-size:.88rem}.mc .fit b{color:var(--green)}
@media (max-width:600px){.pcx{grid-template-columns:1fr}}
</style>"""

def card(brand, name, price, one, pros, cons, fit, ko=True):
    P = "장점" if ko else "PROS"; C = "단점" if ko else "CONS"; F = "추천 대상:" if ko else "Best for:"
    return (f'<div class="mc"><div class="top"><div><div class="br">{brand}</div><h3>{name}</h3></div><span class="pr">{price}</span></div>'
            f'<p class="one">{one}</p><div class="pcx"><div class="p"><b>✓ {P}</b><ul>' + "".join(f"<li>{x}</li>" for x in pros) +
            f'</ul></div><div class="c"><b>✗ {C}</b><ul>' + "".join(f"<li>{x}</li>" for x in cons) +
            f'</ul></div></div><p class="fit"><b>{F}</b> {fit}</p>{B.buy(ko)}</div>')

# ------------------------------------------------------------------ KOREAN
KO = STY + B.tldr("핵심 요약", [
 b("무엇:")+"Odyssey의 새 말렛 퍼터 TRTL(터틀) 4종. 일본에서 먼저 나와 판매 1~4위를 차지했고, 미국은 11월 6일 매장 출시",
 b("가격:")+"TRTL S·DB·CH $349.99, 제로토크 TRTL Max S2S $399.99",
 b("고르는 법:")+"넥(호젤)이 스트로크에 맞아야 합니다. 일자형은 DB 또는 Max S2S, 약한 아크는 S, 큰 아크는 CH"]) + \
"<p>요즘 퍼터 시장의 화두는 '제로토크'와 '고관성(high MOI) 말렛'입니다. 그 흐름에서 Odyssey가 새로 내놓은 라인이 <b>TRTL(터틀, 거북이)</b>입니다. 이름처럼 거북이 등껍질을 닮은 둥근 말렛 헤드로, GOLF.com에 따르면 올해 일본에서 먼저 출시됐고 <b>네 모델이 일본 판매 1~4위를 계속 지켰다</b>고 합니다(제조사 측 설명). Golf Monthly도 '일본에서 가장 많이 팔리는 퍼터 네 개'가 됐다고 전했습니다. 미국과 유럽에서는 10월 말 예약 판매를 시작해 <b>11월 6일 매장에 정식 출시</b>됐습니다.</p>" + \
"<p>투어에서도 반응이 있었습니다. Golf Monthly에 따르면 민우 리, <b>김시우</b>, 니콜라이 호이고르가 2026년에 TRTL을 사용했고, 니시무라 유나는 TRTL로 LPGA Walmart NW Arkansas Championship에서 우승했습니다. 한인 골퍼에게 익숙한 김시우 선수가 쓴 퍼터라 국내외 관심이 큰 모델입니다. 다만 투어 선수가 쓴다고 나에게 맞는 것은 아닙니다. 이 글에서는 네 모델의 차이와 <b>내 스트로크에 맞는 넥 고르는 법</b>을 정리했습니다.</p>" + \
"<h2>1. TRTL 4종 한눈에 비교</h2>" + \
"<p>네 모델 모두 같은 TRTL 헤드 계열이고, 가장 큰 차이는 <b>넥(호젤) 모양</b>입니다. 넥 모양이 바뀌면 페이스가 열리고 닫히는 성향(토우 행)이 달라지기 때문에, 스트로크 궤도에 맞춰 골라야 합니다. 아래 스트로크 설명은 Golf Monthly 기준입니다.</p>" + \
B.table(["모델", "넥 형태", "맞는 스트로크", "제로토크", "미국 가격"], [
 ["TRTL DB", "더블 벤드", "일자형(스트레이트 백·스루), 페이스 회전 적음", "아님", "$349.99"],
 ["TRTL S", "짧은 슬랜트(S넥)", "약한 아크, 페이스 회전 약간", "아님", "$349.99"],
 ["TRTL CH", "크랭크(플러머) 넥", "중간~큰 아크, 페이스 회전 많음", "아님", "$349.99"],
 ["TRTL Max S2S", "Square 2 Square", "일자형, 페이스 회전 최소화", "<b>예</b>", "$399.99"]]) + \
"<p style='font-size:.85rem;color:var(--muted)'>※ 출처: Golf Monthly, GOLF.com. 넥 이름은 매체마다 조금 다르게 표기됩니다(GOLF.com은 Crank Hosel·Double Bend·S Neck). 소매점 DallasGolf 기준 TRTL S는 33·34·35인치, 오른손용, 기본 샤프트 Black SL 120, 기본 그립 Tour Pistol입니다. 헤드 무게와 MOI 수치는 공개 자료에 나오지 않았습니다.</p>" + \
"<h2>2. 어떤 기술이 들어갔나</h2>" + \
B.check([
 "<b>무게를 바깥쪽으로:</b> 스틸 바디에 가벼운 ABS 쉘과 알루미늄 솔을 조합해, 남는 무게를 헤드 가장자리로 보냈습니다. Golf Monthly는 '더 안정적이고 관용성이 높다'고 설명합니다. Max S2S는 헤드가 조금 더 크고, Odyssey 엔지니어는 '개념적으로 MOI를 최대화한 모델'이라고 말했습니다.",
 "<b>솔 무게추 4개:</b> 네 모서리의 무게추로 무게중심을 앞·뒤·힐·토우 쪽으로 옮겨 토우 행까지 미세 조정할 수 있습니다. GOLF.com은 'Odyssey 말렛에서는 드문 기능'이라고 평했습니다. 무게 키트는 커스텀 주문으로 제공된다고 소매점이 안내합니다.",
 "<b>Ai-Star 인서트:</b> 알루미늄 안쪽 층 위에 더 단단한 우레탄 타면을 얹은 2중 구조입니다. 공이 굴러가기 시작하는 것을 돕는 Forward Roll 홈은 더 깊어지고 19° 경사로 바뀌었습니다. GOLF.com 리뷰어는 기존 White Hot보다 '더 단단하고 반응이 좋은' 타감이라고 했습니다.",
 "<b>정렬선:</b> 크라운에 굵은 흰 선과 검은 선을 함께 쓴 'Twin Track' 정렬선이 페이스 끝까지 이어져, 목표 방향에 맞추기 쉽게 만들었습니다."]) + \
"<h2>3. 모델별 장단점</h2>" + \
card("Odyssey", "TRTL DB (Double Bend)", "$349.99", "일자형 스트로크용 고관성 말렛. 가장 무난한 출발점입니다.",
     ["일자로 밀어 치는 스트로크에 맞는 넥", "제로토크 모델보다 $50 저렴", "무게추 4개로 느낌 조절 가능"],
     ["제로토크는 아님 — 짧은 퍼트에서 페이스가 돌아가는 고민이 크면 Max S2S가 나음", "헤드 무게·MOI 수치 미공개"],
     "스트로크가 거의 일자이고, 전통적인 말렛 느낌을 원하는 분") + \
card("Odyssey", "TRTL S (Slant)", "$349.99", "약한 아크 스트로크용. 민우 리가 프로토타입을 쓴 넥입니다.",
     ["약간 열고 닫히는 자연스러운 스트로크에 맞음", "포럼 사용자: '묵직하고 관용성이 매우 높다'", "33·34·35인치 선택(소매점 기준)"],
     ["일자형 스트로크에는 안 맞을 수 있음", "오른손용만 확인됨(왼손 여부 미표기)"],
     "블레이드에서 말렛으로 처음 넘어가는 분, 약한 아크 스트로크") + \
card("Odyssey", "TRTL CH (Crank Hosel)", "$349.99", "아크가 큰 스트로크용. 블레이드 퍼터를 쓰던 느낌을 유지하기 좋습니다.",
     ["페이스 회전이 큰 스트로크에 맞는 넥", "말렛의 안정감 + 블레이드식 넥"],
     ["일자형 스트로크와는 반대 성향", "말렛 중에서는 비교적 특수한 선택"],
     "앤서형(블레이드) 퍼터에 익숙하고 아크가 큰 분") + \
card("Odyssey", "TRTL Max S2S", "$399.99", "TRTL 중 유일한 제로토크. 헤드가 조금 더 크고 MOI를 최대화했습니다.",
     ["스트로크 중 페이스가 돌아가지 않게 설계(Golf Monthly)", "가장 큰 헤드로 관용성 최우선", "짧은 퍼트가 불안한 분께 맞음"],
     ["네 모델 중 가장 비쌈", "제로토크 특유의 감각에 적응 시간이 필요할 수 있음"],
     "짧은 퍼트에서 당기거나 미는 실수가 잦은 분, 시니어") + \
"<h2>4. 시니어·한인 골퍼를 위한 선택법</h2>" + \
B.check([
 "<b>먼저 스트로크를 확인:</b> 퍼터는 비싼 모델보다 <b>내 스트로크에 맞는 넥</b>이 중요합니다. 우리 퍼터 계산기는 스트로크 유형과 미스 방향으로 토우 행·헤드 모양을 추천합니다.",
 "<b>짧은 퍼트가 불안하다면:</b> 제로토크인 Max S2S를 우선 고려하세요. 비슷한 제로토크 퍼터들은 <a href='/blog/zero-torque-putters'>제로토크 퍼터 비교</a>에 정리돼 있습니다.",
 "<b>길이:</b> 시니어는 상체가 숙여지기 어려워 긴 퍼터를 고르기 쉽지만, 너무 길면 손목이 들립니다. 33~35인치 중 어드레스 때 눈이 공 바로 위나 약간 안쪽에 오는 길이를 고르세요.",
 "<b>무게감:</b> TRTL은 무거운 SL 120 샤프트와 묵직한 헤드 느낌이 특징입니다. 빠른 그린에서 손이 떨리는 분께 유리할 수 있지만, 느린 그린에서 거리감이 짧다면 매장에서 꼭 굴려 보세요.",
 "<b>살까 기다릴까:</b> 갓 나온 모델이라 큰 할인은 아직 없습니다. 기존 Ai-Dual·Square 2 Square 모델은 할인 중인 경우가 많으니, 제로토크만 원한다면 함께 비교해 보세요."]) + \
"<h3>한눈에 보는 추천</h3>" + B.table(["이런 분이라면", "추천 모델"], [
 ["스트로크가 일자형", "TRTL DB"],
 ["짧은 퍼트에서 당기거나 민다", "TRTL Max S2S"],
 ["약간 아크가 있다", "TRTL S"],
 ["블레이드를 오래 썼고 아크가 크다", "TRTL CH"]]) + \
"<h3>이 글에서 다룬 모델 가격 보기</h3>" + B.picks([
 ("일자형 스트로크", "Odyssey TRTL Double Bend", "$349.99, 무게추 4개 고관성 말렛."),
 ("제로토크", "Odyssey TRTL Max Square 2 Square", "$399.99, 가장 큰 헤드."),
 ("약한 아크", "Odyssey TRTL S", "$349.99, 슬랜트 넥.")]) + \
"<div class='note'><b>내 스트로크에 맞는 퍼터는?</b> 퍼터 계산기에서 스트로크 유형과 주로 나오는 미스를 고르면 헤드 모양, 토우 행, 길이를 추천해 드립니다. 다른 2026 퍼터와 비교하려면 <a href='/blog/hot-putters-2026'>2026 핫한 퍼터 장단점</a>도 보세요.</div>"

# ------------------------------------------------------------------ ENGLISH
EN = STY + B.tldr("QUICK TAKE", [
 b("What:")+"Odyssey's new TRTL ('turtle') mallet putters — four models that became Japan's top four sellers before reaching US retail on November 6",
 b("Price:")+"TRTL S, DB and CH $349.99; zero-torque TRTL Max S2S $399.99",
 b("How to choose:")+"Match the neck to your stroke: straight stroke → DB or Max S2S, slight arc → S, strong arc → CH"]) + \
"<p>Zero torque and high-MOI mallets are the big putter stories of 2026, and Odyssey's newest answer is <b>TRTL</b>, a rounded mallet named for its turtle-shell shape. According to GOLF.com it launched first in Japan this year, where <b>the four models held the top four spots in sales</b> (per the company); Golf Monthly also calls them the four best-selling putters in that country. Pre-orders opened in the US and Europe in late October, and the line hit <b>retail on November 6</b>.</p>" + \
"<p>It has tour credibility too. Golf Monthly reports that Min Woo Lee, <b>Si Woo Kim</b> and Nicolai Hojgaard have used a TRTL in 2026, and Yuna Nishimura won the LPGA's Walmart NW Arkansas Championship with one. Still, a tour pro's putter isn't automatically yours. Below we break down the four models and, more importantly, <b>how to pick the neck that matches your stroke</b>.</p>" + \
"<h2>1. The four TRTL models compared</h2>" + \
"<p>All four share the TRTL head family; the main difference is the <b>neck (hosel)</b>. The neck changes how the face wants to open and close (toe hang), so it should match your stroke path. Stroke descriptions follow Golf Monthly.</p>" + \
B.table(["Model", "Neck", "Best stroke", "Zero torque", "US price"], [
 ["TRTL DB", "Double bend", "Straight back and through, little face rotation", "No", "$349.99"],
 ["TRTL S", "Short slant (S neck)", "Slight arc, some face rotation", "No", "$349.99"],
 ["TRTL CH", "Crank (plumber's) neck", "Moderate to strong arc and rotation", "No", "$349.99"],
 ["TRTL Max S2S", "Square 2 Square", "Straight, minimal face rotation", "<b>Yes</b>", "$399.99"]]) + \
"<p style='font-size:.85rem;color:var(--muted)'>Sources: Golf Monthly, GOLF.com. Neck names vary slightly by outlet (GOLF.com uses Crank Hosel, Double Bend and S Neck). Retailer DallasGolf lists the TRTL S in 33, 34 and 35 inches, right-handed, with a Black SL 120 shaft and Tour Pistol grip. Head weight and MOI figures were not published in the sources we read.</p>" + \
"<h2>2. What's inside</h2>" + \
B.check([
 "<b>Weight pushed outward:</b> a steel body with a light ABS shell and aluminum sole frees weight for the perimeter, which Golf Monthly says adds stability and forgiveness. The Max S2S is slightly larger; Odyssey engineer Eric Stubben says it \"conceptually maximizes MOI.\"",
 "<b>Four sole weights:</b> corner weights shift the CG front, rear, heel or toe and fine-tune toe hang — \"unusual for an Odyssey mallet,\" says GOLF.com. A retailer notes weight kits are available through custom orders.",
 "<b>Ai-Star insert:</b> an aluminum inner layer under a firmer urethane striking surface. The Forward Roll groove is deeper, with a 19° slope. GOLF.com's reviewer found it \"firmer, more responsive\" than White Hot.",
 "<b>Alignment:</b> a 'Twin Track' design with a bold white line and a dark line running all the way to the face."]) + \
"<h2>3. Pros and cons by model</h2>" + \
card("Odyssey", "TRTL DB (Double Bend)", "$349.99", "A high-MOI mallet for straight strokes — the safest starting point.",
     ["Neck suits a straight-back, straight-through stroke", "$50 less than the zero-torque model", "Four weights let you tune the feel"],
     ["Not zero torque — if the face twists on short putts, the Max S2S is the better bet", "No published head weight or MOI"],
     "Straight strokers who want a traditional mallet feel", ko=False) + \
card("Odyssey", "TRTL S (Slant)", "$349.99", "For a slight arc; the neck Min Woo Lee used as a prototype.",
     ["Fits a natural, slightly opening and closing stroke", "Forum owner: \"I like how heavy it feels\" and \"very forgiving\"", "33, 34 or 35 inches (retailer listing)"],
     ["May not suit a straight stroke", "Only right-handed listed (lefty not stated)"],
     "Blade users moving to a mallet, slight-arc strokes", ko=False) + \
card("Odyssey", "TRTL CH (Crank Hosel)", "$349.99", "For a strong arc; keeps a blade-like neck on a stable mallet.",
     ["Neck suits lots of face rotation", "Mallet stability with a blade-style hosel"],
     ["Opposite of what straight strokers need", "A niche choice among mallets"],
     "Long-time Anser-style users with an arcing stroke", ko=False) + \
card("Odyssey", "TRTL Max S2S", "$399.99", "The only zero-torque TRTL, slightly larger and built for maximum MOI.",
     ["Designed to keep the face square through impact (Golf Monthly)", "Largest head, most forgiveness", "Good for nervous short putters"],
     ["Most expensive of the four", "Zero-torque feel can take time to get used to"],
     "Golfers who pull or push short putts, seniors", ko=False) + \
"<h2>4. How seniors and Korean-American golfers should choose</h2>" + \
B.check([
 "<b>Know your stroke first:</b> the right neck matters more than the price. Our putter calculator recommends toe hang and head shape from your stroke type and common miss.",
 "<b>Nervous on short putts?</b> Start with the zero-torque Max S2S, and compare similar models in our <a href='/blog/zero-torque-putters'>zero-torque putter guide</a>.",
 "<b>Length:</b> seniors often go longer for comfort, but too long lifts the wrists. Pick the length (33–35\") that puts your eyes over or just inside the ball.",
 "<b>Weight:</b> TRTL pairs a heavier SL 120 shaft with a hefty head feel. That can calm the hands on fast greens; on slow greens, roll one in a store to check distance control.",
 "<b>Buy now or wait?</b> It's brand new, so big discounts aren't here yet. Older Ai-Dual and Square 2 Square models are often on sale if zero torque is all you need."]) + \
"<h3>Quick picks</h3>" + B.table(["If you...", "Try"], [
 ["have a straight stroke", "TRTL DB"],
 ["pull or push short putts", "TRTL Max S2S"],
 ["have a slight arc", "TRTL S"],
 ["used a blade for years with a big arc", "TRTL CH"]]) + \
"<h3>Check prices on models in this guide</h3>" + B.picks([
 ("Straight stroke", "Odyssey TRTL Double Bend", "$349.99, four-weight high-MOI mallet."),
 ("Zero torque", "Odyssey TRTL Max Square 2 Square", "$399.99, the largest head."),
 ("Slight arc", "Odyssey TRTL S", "$349.99, slant neck.")], ko=False) + \
"<div class='note'><b>Which putter fits your stroke?</b> Pick your stroke type and usual miss in the putter calculator for head shape, toe hang and length. To compare with other 2026 putters, see <a href='/blog/hot-putters-2026'>2026's hottest putters</a>.</div>"

P = dict(file="blog-odyssey-trtl-putters.html", bg="putter", calc="putter",
 cat_ko="퍼터 · 신제품", cat_en="Putters · new release",
 title_ko="Odyssey TRTL 퍼터 4종 비교: 일본 판매 1위, 내 스트로크엔 어떤 넥?",
 title_en="Odyssey TRTL putters compared: which of the 4 necks fits your stroke?",
 desc_ko="11월 6일 미국 출시된 Odyssey TRTL 퍼터 4종(S, DB, CH, Max S2S)의 넥 차이, 가격, 장단점과 내 스트로크에 맞는 모델 고르는 법을 정리했습니다.",
 sub_ko="일본에서 판매 1~4위를 차지한 Odyssey의 새 말렛 퍼터가 미국에 나왔습니다. 네 모델의 차이와 고르는 법을 정리했습니다.",
 sub_en="Odyssey's new mallet, a top seller in Japan, just hit US stores. Here's how the four models differ and how to choose.",
 cta_ko=("내 스트로크에 맞는 퍼터 찾기","스트로크 유형과 미스 방향으로 헤드 모양·토우 행·길이를 추천합니다.","퍼터 계산기 열기"),
 cta_en=("Find the putter that fits your stroke","Stroke type and usual miss give you head shape, toe hang and length.","Open the putter calculator"),
 body_ko=KO, body_en=EN,
 sources=[
  ("Golf Monthly — Need More Help On The Greens? The New Odyssey TRTL Putters Could Be The Answer","https://www.golfmonthly.com/news/need-more-help-on-the-greens-the-new-odyssey-trtl-putters-could-be-the-answer"),
  ("GOLF.com — Odyssey's new TRTL putters","https://golf.com/gear/putters/odyssey-new-trtl-putters/"),
  ("GolfWRX — Is the Odyssey TRTL the next big thing? GolfWRXers discuss","https://golfwrx.com/788929/is-the-odyssey-trtl-the-next-big-thing-golfwrxers-discuss/"),
  ("Callaway — Odyssey Golf announces new TRTL putters","https://www.callawaygolf.com/press/odyssey-golf-announces-new-trtl-putters"),
  ("DallasGolf — Odyssey TRTL S Putter (specs)","https://www.dallasgolf.com/odyssey-trtl-s-putter-2027/")])
open(ROOT + '/site/' + P["file"], 'w').write(B.page(P))
print("ok")
