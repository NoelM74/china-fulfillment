#!/usr/bin/env python3
"""Write the November 2026 infographics as HTML (rendered to 1200x1500 by render.mjs).

House style (IMAGE-STYLE-GUIDE.md section 6): flat vector, navy and orange, on white.
Every figure here is taken from the matching article, with its source and date.
"""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
NAVY, ORANGE, LINE, GREY = "#0d2144", "#d9650b", "#d5dbe6", "#4a6178"

BASE_CSS = """
<link rel="stylesheet" href="outfit-local.css">
<style>
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{width:1200px;height:1500px;background:#fff;font-family:'Outfit',sans-serif;color:NAVY;-webkit-font-smoothing:antialiased}
.wrap{width:1200px;height:1500px;padding:44px 48px;display:flex;flex-direction:column;gap:22px}
.fill{flex:1;display:flex;flex-direction:column;gap:22px}
.fill>.card{flex:1}
.title{background:NAVY;color:#fff;font-weight:800;font-size:62px;letter-spacing:.5px;text-transform:uppercase;text-align:center;padding:26px 18px;border-radius:8px;line-height:1.05}
.card{border:3px solid LINE;border-radius:10px;display:flex;align-items:center;gap:30px;padding:24px 30px;background:#fff}
.card svg{flex:0 0 auto}
.lbl{font-weight:800;font-size:50px;text-transform:uppercase;line-height:1.04;letter-spacing:.3px}
.sub{font-weight:700;font-size:37px;line-height:1.2;margin-top:6px}
.small{font-weight:600;font-size:26px;color:GREY;margin-top:6px;line-height:1.25}
.or{background:ORANGE;border-color:ORANGE;color:#fff}
.or .small{color:#fff;opacity:.92}
.nv{background:NAVY;border-color:NAVY;color:#fff}
.foot{border-radius:8px;text-align:center;font-weight:800;font-size:46px;text-transform:uppercase;padding:26px 18px;line-height:1.1;letter-spacing:.3px}
.foot .small{font-size:26px;text-transform:none;font-weight:600;margin-top:8px;color:#fff;opacity:.92}
.grow{flex:1}
.arrow{color:ORANGE;font-weight:800}
.nc{text-transform:none}
</style>
""".replace("NAVY", NAVY).replace("ORANGE", ORANGE).replace("LINE", LINE).replace("GREY", GREY)


def svg(body, size=96):
    return ('<svg width="%d" height="%d" viewBox="0 0 96 96" fill="none" stroke="%s" '
            'stroke-width="5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
            % (size, size, NAVY, body))


def white(s):
    return s.replace('stroke="%s"' % NAVY, 'stroke="#ffffff"')


ICON = {
    "box": svg('<path d="M48 10 82 28v40L48 86 14 68V28z"/><path d="M14 28l34 18 34-18M48 46v40"/><path d="M31 19l34 18"/>'),
    "doc": svg('<path d="M24 8h34l16 16v64H24z"/><path d="M58 8v16h16M34 44h30M34 56h30M34 68h20"/>'),
    "ship": svg('<path d="M8 60h80l-10 20H20z"/><rect x="22" y="40" width="16" height="20"/><rect x="40" y="40" width="16" height="20"/><rect x="58" y="40" width="16" height="20"/><rect x="40" y="22" width="16" height="18"/>'),
    "train": svg('<rect x="10" y="26" width="76" height="34" rx="3"/><path d="M24 26v34M38 26v34M52 26v34M66 26v34"/><path d="M6 66h84"/><circle cx="24" cy="76" r="7"/><circle cx="72" cy="76" r="7"/>'),
    "truck": svg('<rect x="6" y="26" width="54" height="40" rx="3"/><path d="M60 40h16l14 14v12H60z"/><circle cx="24" cy="74" r="8"/><circle cx="74" cy="74" r="8"/>'),
    "plane": svg('<path d="M48 8c5 0 7 6 7 12v16l31 18v9L55 54v16l11 8v7l-18-5-18 5v-7l11-8V54L10 63v-9l31-18V20c0-6 2-12 7-12z"/>'),
    "clear": svg('<rect x="14" y="22" width="68" height="56" rx="6"/><path d="M30 50l12 12 24-26"/>'),
    "shelf": svg('<path d="M12 84V14M84 84V14M12 36h72M12 60h72M12 84h72"/><rect x="22" y="40" width="18" height="16"/><rect x="46" y="16" width="18" height="16"/><rect x="50" y="64" width="22" height="16"/>'),
    "person": svg('<circle cx="48" cy="30" r="16"/><path d="M16 86c4-20 18-30 32-30s28 10 32 30"/>'),
    "van": svg('<path d="M6 30h52v38H6z"/><path d="M58 42h18l14 14v12H58z"/><circle cx="24" cy="74" r="8"/><circle cx="74" cy="74" r="8"/><path d="M16 44h30"/>'),
}


def page(name, inner):
    html = "<!doctype html><html><head><meta charset='utf-8'>%s</head><body><div class='wrap'>%s</div></body></html>" % (BASE_CSS, inner)
    path = os.path.join(OUT, name + ".html")
    open(path, "w", encoding="utf-8").write(html)
    print("wrote", path)


# 1. Sea freight to Amazon FBA: the run, step by step -----------------------
steps = [
    ("box", "Prep and label", "Before it sails: FNSKU labels, cartons to Amazon's limits"),
    ("doc", "Hand over and file ISF", "At least 24 hours before loading"),
    ("ship", "Ocean to US West Coast", "About 15&ndash;25 days port to port"),
    ("clear", "Customs and delivery", "Entry, duty, booked Amazon appointment"),
    ("shelf", "Checked in at Amazon", "About 25&ndash;35 days from sailing"),
]
rows = ""
for i, (ic, lbl, sub) in enumerate(steps, 1):
    rows += ("<div class='card' style='padding:20px 30px'>"
             "<div style='flex:0 0 112px;height:112px;border-radius:50%%;background:%s;color:#fff;font-weight:800;font-size:60px;"
             "display:flex;align-items:center;justify-content:center'>%d</div>%s"
             "<div><div class='lbl' style='font-size:48px'>%s</div><div class='sub'><span class='arrow'>&rarr;</span> %s</div></div></div>"
             % (NAVY, i, ICON[ic].replace('width="96" height="96"', 'width="104" height="104"'), lbl, sub))
page("infographic-sea-freight-fba-timeline",
     "<div class='title'>Shenzhen to Amazon by sea</div><div class='fill'>" + rows + "</div>"
     "<div class='foot or'>CNY 2027: sail in December<div class='small'>for stock you need selling through February. Chinese New Year is 6 February 2027.</div></div>")

# 2. LCL or FCL ---------------------------------------------------------------
def container(w, label, h=118):
    return ("<div style='display:flex;align-items:center;gap:22px'>"
            "<div style='width:%dpx;height:%dpx;border:4px solid %s;border-radius:6px;"
            "background:repeating-linear-gradient(90deg,#eef1f7 0 22px,#dfe4ee 22px 26px)'></div>"
            "<div class='lbl' style='font-size:42px;white-space:nowrap'>%s</div></div>" % (w, h, NAVY, label))

page("infographic-lcl-vs-fcl-break-even",
     "<div class='title'>LCL or FCL?</div>"
     "<div class='card' style='flex-direction:column;align-items:flex-start;gap:18px'>"
     "<div class='lbl' style='font-size:36px;color:%s'>Container space (internal)</div>" % GREY +
     container(290, "20ft &middot; <span class='nc'>~33 m&sup3;</span>") + container(592, "40ft &middot; <span class='nc'>~68 m&sup3;</span>") +
     container(592, "40ft HC &middot; <span class='nc'>~76 m&sup3;</span>", h=136) +
     "</div>"
     "<div class='card nv' style='flex-direction:column;align-items:flex-start;gap:4px;padding:38px 40px'>"
     "<div class='lbl' style='font-size:56px'>Break-even CBM =</div>"
     "<div class='sub' style='font-size:44px'>(FCL all-in price &minus; LCL fixed charges)</div>"
     "<div class='sub' style='font-size:44px'>&divide; LCL rate per CBM</div></div>"
     "<div style='display:flex;gap:14px'>"
     "<div class='card' style='flex:1;flex-direction:column;align-items:flex-start;gap:4px;padding:30px 24px'><div class='lbl' style='font-size:52px'>LCL</div><div class='sub' style='font-size:34px'>under ~12 CBM</div></div>"
     "<div class='card or' style='flex:1.25;flex-direction:column;align-items:flex-start;gap:4px;padding:30px 24px'><div class='lbl' style='font-size:52px'>Run the sum</div><div class='sub' style='font-size:34px'>~12&ndash;18 CBM</div></div>"
     "<div class='card nv' style='flex:1;flex-direction:column;align-items:flex-start;gap:4px;padding:30px 24px'><div class='lbl' style='font-size:52px'>FCL</div><div class='sub' style='font-size:34px'>over ~18 CBM</div></div>"
     "</div>"
     "<div class='small' style='font-size:28px;margin-top:-6px;text-align:center'>Typical 20ft crossover, China to US. It moves with rates, so compare same-day quotes.</div>"
     "<div class='grow'></div>"
     "<div class='foot or'>LCL closes first before CNY<div class='small'>Book all sea freight by mid-January 2027.</div></div>")

# 3. China to Europe, four modes ---------------------------------------------
modes = [
    ("ship", "Sea", "30&ndash;45+ days", "$3,632 / 40ft", "Shanghai&ndash;Rotterdam, Drewry WCI, 22 Oct 2026"),
    ("train", "Rail", "14&ndash;25 days", "~$10,000 / 40ft", "China&ndash;Europe average, Index1520, Aug 2026"),
    ("truck", "Truck", "12&ndash;20 days", "Quoted per load", "To Poland and Germany"),
    ("plane", "Air", "4&ndash;7 days", "$4.80 / kg", "Hong Kong&ndash;Europe, TAC Index, Sep 2026"),
]
cards = ""
for ic, lbl, days, cost, src in modes:
    cards += ("<div class='card' style='padding:22px 32px'>%s"
              "<div style='flex:1'><div class='lbl' style='font-size:48px'>%s</div><div class='sub' style='font-size:56px;font-weight:800'>%s</div></div>"
              "<div style='text-align:right;max-width:440px'><div class='lbl' style='font-size:46px;color:%s;text-transform:none'>%s</div><div class='small' style='font-size:26px'>%s</div></div></div>"
              % (ICON[ic], lbl, days, ORANGE, cost, src))
page("infographic-china-europe-four-modes",
     "<div class='title'>China to Europe: 4 ways</div><div class='fill'>" + cards + "</div>"
     "<div class='foot nv'>Same EU customs, whichever mode<div class='small'>Duty, import VAT and the importer's obligations follow the goods, not the mode.</div></div>")

# 4. IEEPA refund: who gets paid ---------------------------------------------
page("infographic-ieepa-refund-who-gets-paid",
     "<div class='title'>Who gets the refund?</div>"
     "<div class='card nv' style='flex-direction:column;align-items:flex-start;gap:6px;padding:36px 40px'>"
     "<div class='small' style='color:#fff;font-size:30px;opacity:.9'>Check the US entry summary for each shipment</div>"
     "<div class='lbl' style='font-size:56px'>Whose name is on it as importer of record?</div></div>"
     "<div style='text-align:center;font-size:60px;line-height:.6;color:%s;font-weight:800'>&darr;</div>" % ORANGE +
     "<div class='fill'><div class='card or'>%s<div><div class='lbl'>You</div><div class='sub'>You or your broker file in CAPE. Paid to you by ACH.</div></div></div>" % white(ICON["person"]) +
     "<div class='card'>%s<div><div class='lbl'>A courier</div><div class='sub'>Refund goes to the carrier, then to whoever paid, under its policy.</div></div></div>" % ICON["van"] +
     "<div class='card'>%s<div><div class='lbl'>A DDP provider</div><div class='sub'>Refund goes to the shipping provider. Your contract decides what reaches you.</div></div></div></div>" % ICON["ship"] +
     ""
     "<div class='foot nv'>CAPE pays the importer of record only<div class='small'>Section 122 and Section 301 duties are not part of CAPE.</div></div>")


# ---------------------------------------------------------------------------
# Note (24 Oct 2026): infographics 1-3 above belong to posts now parked in
# data/content/parked/. They still render so those posts can be restored.
# The D2C and crowdfunding set below is the live November round.
# ---------------------------------------------------------------------------

# 5. Christmas 2026 last dispatch dates -------------------------------------
# Cut-offs confirmed by Noel, 24 Oct 2026 (US, UK and express unchanged from the first draft).
dates = [
    ("EU ex. Germany", "6&ndash;14 days", "Sat 5 Dec"),
    ("Australia", "8&ndash;12 days", "Mon 7 Dec"),
    ("Germany", "5&ndash;9 days", "Wed 9 Dec"),
    ("US", "6&ndash;10 days", "Wed 9 Dec"),
    ("Canada", "9&ndash;12 days", "Wed 9 Dec"),
    ("UK", "5&ndash;8 days", "Fri 11 Dec"),
    ("Express", "2&ndash;5 business days", "Tue 15 Dec"),
]
rows = ""
for i, (mk, tt, dt) in enumerate(dates):
    cls = "card or" if mk == "Express" else "card"
    sm = "class='small' style='font-size:28px;color:#fff;opacity:.92'" if mk == "Express" else "class='small' style='font-size:28px'"
    rows += ("<div class='%s' style='padding:10px 32px;justify-content:space-between'>"
             "<div><div class='lbl' style='font-size:46px'>%s</div><div %s>Normal delivery %s</div></div>"
             "<div class='lbl nc' style='font-size:56px;color:%s;white-space:nowrap'>%s</div></div>"
             % (cls, mk, sm, tt, "#fff" if mk == "Express" else ORANGE, dt))
page("infographic-christmas-2026-dispatch-dates",
     "<div class='title'>Christmas 2026: ship by</div><div class='fill'>" + rows + "</div>"
     "<div class='foot nv'>For delivery by Thu 24 December<div class='small'>Last day for orders to leave our Shenzhen warehouse.</div></div>")

# 6. US D2C parcel from China: what it pays ----------------------------------
page("infographic-us-d2c-parcel-duty-2027",
     "<div class='title'>US parcel from China: what it pays</div>"
     "<div class='fill'>"
     "<div class='card or' style='flex-direction:column;justify-content:center;gap:2px'><div class='lbl' style='font-size:54px'>Forced labor duty 12.5%</div><div class='sub' style='color:#fff'>Section 301, China-origin goods, since 24 July 2026</div></div>"
     "<div class='card nv' style='flex-direction:column;justify-content:center;gap:2px'><div class='lbl' style='font-size:54px'>Section 301 list duty</div><div class='sub'>7.5% to 100%, if the product is on a list</div></div>"
     "<div class='card' style='flex-direction:column;justify-content:center;gap:2px;background:#e9edf4;border-color:#e9edf4'><div class='lbl' style='font-size:54px'>MFN duty</div><div class='sub'>The normal US rate for the HTS code</div></div>"
     "<div style='display:flex;gap:18px'>"
     "<div class='card' style='flex:1;flex-direction:column;align-items:flex-start;gap:2px'><div class='lbl' style='font-size:40px;text-decoration:line-through;text-decoration-thickness:5px;color:#4a6178'>IEEPA tariffs</div><div class='sub' style='font-size:32px'>Gone since 24 Feb 2026</div></div>"
     "<div class='card' style='flex:1;flex-direction:column;align-items:flex-start;gap:2px'><div class='lbl' style='font-size:40px'>De minimis</div><div class='sub' style='font-size:32px'>Still suspended; repealed in law from 1 July 2027</div></div>"
     "</div></div>"
     "<div class='foot or'>Mail: Entry Type 13 from 20 Jan 2027<div class='small'>For postal parcels subject to Section 301 duties, which covers goods from China.</div></div>")

# 7. Crowdfunding reward shipping by market ----------------------------------
markets = [
    ("United States", "No duty-free threshold", "Duty on every reward, plus 12.5% on China-made goods"),
    ("European Union", "&euro;3 per item category", "On low-value parcels since 1 July 2026, plus VAT"),
    ("United Kingdom", "&pound;135 or less", "VAT charged at sale; no doorstep bill"),
    ("Canada", "CAD$20 threshold", "Duty and GST on most rewards; ship DDP"),
    ("Australia", "A$1,000 or less", "GST collected at sale; no duty"),
]
cards = ""
for mk, rule, note in markets:
    cards += ("<div class='card' style='flex-direction:column;align-items:flex-start;justify-content:center;gap:0;padding:14px 32px'>"
              "<div class='small' style='font-size:28px;margin:0;text-transform:uppercase;font-weight:800;letter-spacing:.5px'>%s</div>"
              "<div class='lbl nc' style='font-size:50px;color:%s'>%s</div>"
              "<div class='sub' style='font-size:31px;margin-top:2px'>%s</div></div>" % (mk, ORANGE, rule, note))
page("infographic-crowdfunding-reward-shipping-2027",
     "<div class='title'>Shipping rewards in 2027</div><div class='fill'>" + cards + "</div>"
     "<div class='foot nv'>Ship DDP: nothing to pay at the door<div class='small'>Price duty, tax and platform fees in before you launch.</div></div>")


# ---------------------------------------------------------------------------
# 8 Nov 2026 round: US market page and China to USA shipping post.
# ---------------------------------------------------------------------------

# 8. China to US fulfillment in 2027 ----------------------------------------
steps = [
    ("shelf", "Stock in Shenzhen", "Counted and inspected on arrival"),
    ("box", "Picked and packed", "$0.99 per order, your packaging"),
    ("clear", "Duty paid before delivery", "DDP: MFN + any Section 301 + 12.5%"),
    ("person", "Delivered in 6&ndash;10 days", "Our standard time to US customers"),
]
rows = ""
for i, (ic, lbl, sub) in enumerate(steps, 1):
    rows += ("<div class='card' style='padding:20px 30px'>"
             "<div style='flex:0 0 104px;height:104px;border-radius:50%%;background:%s;color:#fff;font-weight:800;font-size:56px;"
             "display:flex;align-items:center;justify-content:center'>%d</div>%s"
             "<div><div class='lbl' style='font-size:46px'>%s</div><div class='sub' style='font-size:34px'><span class='arrow'>&rarr;</span> %s</div></div></div>"
             % (NAVY, i, ICON[ic], lbl, sub))
page("infographic-china-to-us-fulfillment-2027",
     "<div class='title'>China to US fulfillment, 2027</div><div class='fill'>" + rows + "</div>"
     "<div class='card nv' style='flex-direction:column;align-items:flex-start;gap:4px;padding:26px 34px'>"
     "<div class='lbl' style='font-size:42px'>Heavy bestsellers?</div>"
     "<div class='sub' style='font-size:32px'>Bulk import pays duty on wholesale value, not each parcel's retail value</div></div>"
     "<div class='foot or'>No de minimis: repealed from 1 July 2027<div class='small'>Every US parcel from China pays duty. Ship DDP and price it in.</div></div>")

# 9. Shipping from China to the USA by method -------------------------------
methods = [
    ("plane", "Express courier", "3&ndash;5 business days", "Door to door"),
    ("van", "Standard DDP", "6&ndash;10 days", "Our D2C service"),
    ("doc", "Postal", "~10&ndash;20 days", "Entry Type 13 from 20 Jan 2027"),
    ("plane", "Air freight, bulk", "5&ndash;10 days", "To a US warehouse"),
    ("ship", "Sea freight, bulk", "14&ndash;16 days", "To a West Coast port, plus clearance"),
]
cards = ""
for ic, lbl, days, note in methods:
    cards += ("<div class='card' style='padding:14px 30px'>%s"
              "<div style='flex:1'><div class='lbl' style='font-size:42px'>%s</div><div class='small' style='font-size:27px'>%s</div></div>"
              "<div class='lbl nc' style='font-size:50px;color:%s;white-space:nowrap'>%s</div></div>"
              % (ICON[ic].replace('width="96" height="96"', 'width="84" height="84"'), lbl, note, ORANGE, days))
page("infographic-shipping-china-to-usa-2027",
     "<div class='title'>China to USA: how long?</div><div class='fill'>" + cards + "</div>"
     "<div class='foot nv'>Cost = chargeable weight + service<div class='small'>plus fuel and peak surcharges, and US duty on every parcel. We quote per shipment.</div></div>")


# ---------------------------------------------------------------------------
# 26 Nov 2026 round.
# ---------------------------------------------------------------------------

# 10. Valentine's Day 2027 last dispatch dates -------------------------------
# Counted back from Fri 12 Feb using the slow end of our standard delivery
# times (Noel, 26 Nov 2026: "calculate these dates by delivery times"; Canada
# 9-12 days, Australia 8-12 days). Warehouse closed 6-14 Feb (Noel).
vdates = [
    ("EU", "6&ndash;14 days", "Fri 29 Jan"),
    ("Canada", "9&ndash;12 days", "Sat 30 Jan"),
    ("Australia", "8&ndash;12 days", "Sat 30 Jan"),
    ("US", "6&ndash;10 days", "Tue 2 Feb"),
    ("UK", "5&ndash;8 days", "Thu 4 Feb"),
    ("Express", "2&ndash;5 business days", "Fri 5 Feb"),
]
rows = ""
for mk, tt, dt in vdates:
    cls = "card or" if mk == "Express" else "card"
    sm = "class='small' style='font-size:28px;color:#fff;opacity:.92'" if mk == "Express" else "class='small' style='font-size:28px'"
    rows += ("<div class='%s' style='padding:10px 32px;justify-content:space-between'>"
             "<div><div class='lbl' style='font-size:46px'>%s</div><div %s>%s delivery %s</div></div>"
             "<div class='lbl nc' style='font-size:56px;color:%s;white-space:nowrap'>%s</div></div>"
             % (cls, mk, sm, "Express" if mk == "Express" else "Standard", tt, "#fff" if mk == "Express" else ORANGE, dt))
page("infographic-valentines-2027-dispatch-dates",
     "<div class='title'>Valentine's Day 2027: ship by</div><div class='fill'>" + rows + "</div>"
     "<div class='foot nv'>Warehouse closed 6&ndash;14 Feb<div class='small'>Chinese New Year. Orders placed then ship from Mon 15 February.</div></div>")


# ---------------------------------------------------------------------------
# January 2027 round (30 Dec 2026).
# ---------------------------------------------------------------------------

# 11. China tariff rate, January 2027 ---------------------------------------
# $40 customs value, 0% MFN. Now: China list rate + 12.5% forced labor duty.
# Proposed (USTR, 3 Dec 2026): up to 20%, net of the 12.5%, so list rate + 20%.
trows = [
    ("No China list", "12.5%", "$5", "$8"),
    ("List 4A", "7.5% + 12.5% = 20%", "$8", "$11"),
    ("Lists 1 to 3", "25% + 12.5% = 37.5%", "$15", "$18"),
]
rows = ""
for lbl, rate, now, prop in trows:
    rows += ("<div class='card' style='padding:18px 32px;justify-content:space-between'>"
             "<div style='flex:1'><div class='lbl' style='font-size:46px'>%s</div><div class='small' style='font-size:30px'>%s</div></div>"
             "<div style='text-align:center;width:190px'><div class='small' style='margin:0'>Now</div><div class='lbl' style='font-size:78px'>%s</div></div>"
             "<div style='text-align:center;width:210px'><div class='small' style='margin:0'>If adopted</div><div class='lbl' style='font-size:78px;color:%s'>%s</div></div></div>"
             % (lbl, rate, now, ORANGE, prop))
page("infographic-china-tariff-rate-2027",
     "<div class='title'>US duty on a $40 product from China</div><div class='fill'>" + rows + "</div>"
     "<div class='card or' style='flex-direction:column;align-items:flex-start;gap:4px;padding:26px 34px'>"
     "<div class='lbl' style='font-size:42px'>Proposed, not in force</div>"
     "<div class='sub' style='font-size:32px'>Up to 20%, with the 12.5% duty counted inside it. Hearings start 25 January 2027.</div></div>"
     "<div class='foot nv'>No duty-free parcels<div class='small'>Assumes a 0% MFN rate; add your product's own. Rates as at 30 December 2026.</div></div>")

# 12. Pledge manager fees, worked example -----------------------------------
# $50,000 raised, $10,000 collected afterwards. Kickstarter 5%, PledgeBox 3%
# (own pages, Dec 2026). BackerKit 3.5% (own page) + 2% campaign fee (reported).
frows = [
    ("PledgeBox", "0% on funds raised + 3% on extras", "$300"),
    ("Kickstarter", "Pledge Manager: 5% on extras", "$500"),
    ("BackerKit", "About 2% on funds raised* + 3.5% on extras", "~$1,350"),
]
rows = ""
for lbl, note, fee in frows:
    rows += ("<div class='card' style='padding:18px 32px;justify-content:space-between'>"
             "<div style='flex:1'><div class='lbl nc' style='font-size:54px'>%s</div><div class='small' style='font-size:30px'>%s</div></div>"
             "<div class='lbl nc' style='font-size:84px;color:%s;white-space:nowrap'>%s</div></div>" % (lbl, note, ORANGE, fee))
page("infographic-pledge-manager-fees-2027",
     "<div class='title'>Pledge manager fees compared</div>"
     "<div class='card nv' style='padding:24px 34px'><div class='sub' style='font-size:36px;margin:0'>Example: $50,000 raised, then $10,000 more in add-ons and shipping</div></div>"
     "<div class='fill'>" + rows + "</div>"
     "<div class='foot or'>Card processing is extra<div class='small'>*Campaign fee reported by an independent guide; ask BackerKit for a quote. December 2026.</div></div>")
