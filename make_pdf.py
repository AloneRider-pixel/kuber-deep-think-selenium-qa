from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
s=getSampleStyleSheet(); B=s['BodyText']; B.fontSize=9; B.leading=12
def P(t,st=B): return Paragraph(t,st)
def tbl(rows,w):
    t=Table([[P(c) for c in r] for r in rows],colWidths=w,repeatRows=1)
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.4,colors.grey),('BACKGROUND',(0,0),(-1,0),colors.lightgrey),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return t
E=[P("Simplify Money | QA Engineer | Himanshu Bisht",s['Title']),
P("Test cases, scenarios and suggestions (Manual QA + Automation)",s['Heading2']),
P("<b>Scope note.</b> The flows below (buy, sell, gift, SIP) are written as test cases with expected results and risk notes. They have <b>not</b> been executed with real money. Results columns are blank on purpose: no bug is claimed unless it is reproduced. Each flow's bug line should read either the observed defect (with steps and screenshot) or \"no bug found\" as the assignment allows."),
Spacer(1,6),P("1. Test cases by flow",s['Heading3'])]
H=["ID","Scenario","Steps","Expected","Result"]
rows={
"Buy (gold / mutual fund)":[
("B1","Minimum amount","Buy at the minimum allowed (e.g. Rs 10 gold)","Order accepted, units = amount / rate, no rounding loss shown as profit","TBD"),
("B2","Below minimum","Enter 9 / 0 / negative / blank","Clear validation, Pay disabled","TBD"),
("B3","Rate lock","Wait past the rate-lock timer, then pay","Price refreshes or order blocked, never silently at old rate","TBD"),
("B4","Double tap on Pay","Tap Pay twice quickly","One order only","TBD"),
("B5","Payment failure / back","Cancel in UPI app, return","Order marked failed, no units, no debit; status matches bank","TBD"),
("B6","Amount maths","Check GST, fees, units, total vs confirmation and statement","All figures match across screens","TBD")],
"Sell":[
("S1","Sell part","Sell 50% of holding","Balance and units update, proceeds amount correct","TBD"),
("S2","Sell all","Sell full holding","Holding removed, no negative units","TBD"),
("S3","Sell more than held","Enter above balance","Validation error","TBD"),
("S4","Lock-in / pending units","Sell units still in settlement","Blocked with reason","TBD"),
("S5","Payout details","Check payout account, timeline text","Matches actual credit","TBD")],
"Gift":[
("G1","Valid recipient","Gift to a valid phone/UPI","Recipient notified, sender debited once","TBD"),
("G2","Invalid recipient","Wrong or own number","Validation","TBD"),
("G3","Unclaimed gift","Recipient does not claim","Expiry/refund rule shown and honoured","TBD"),
("G4","Message field","Emoji, very long text, script tags","Sanitised, no crash or injection","TBD"),
("G5","Amount limits","Min, max, above max","Correct validation","TBD")],
"SIP":[
("P1","Create SIP","Pick amount, date, mandate","SIP listed with correct next date","TBD"),
("P2","Edit amount/date","Change values","Applied from next cycle, confirmation correct","TBD"),
("P3","Pause / cancel","Pause then resume, cancel","State consistent in list and reminders","TBD"),
("P4","Date edge","SIP on 29/30/31","Next date follows documented rule","TBD"),
("P5","Mandate failure","Insufficient funds","Failure notice, retry rule stated","TBD"),
("P6","Duplicate SIP","Create same SIP twice","Allowed with warning or blocked","TBD")]}
for k,v in rows.items():
    E+= [P(k,s['Heading4']),tbl([H]+[list(r) for r in v],[28,80,150,170,40]),Spacer(1,6)]
E+=[PageBreak(),P("2. Cross-cutting scenarios",s['Heading3']),
P("Network drop mid-payment; app killed mid-order and relaunch; session expiry; rotate / dark mode; small screens; Hindi/English text overflow; accessibility labels; notification accuracy; analytics of failed orders; KYC-incomplete user path."),
P("3. Kuber.AI Deep Think Mode QnA automation",s['Heading3']),
P("Python + Selenium + pytest (any stack allowed per employer mail 2:04 PM Nov 28). Five tests: toggle, end-to-end answer + correct option, wrong option flagged, empty input, default mode. See README for run steps. Validated only against a local mock page (5 passed); real selectors must be set via env vars."),
P("4. Suggestions (UX, not bugs)",s['Heading3']),
P("Show total payable with fees before Pay; show rate-lock countdown; explain gift expiry up front; show next SIP date after edits; give a visible Deep Think indicator and progress state."),
P("5. Approach, challenges, unresolved",s['Heading3']),
P("Approach: risk-based cases per flow, then automation for the chat QnA. Unresolved: real-flow execution needs a funded account or sandbox and the candidate's own approval for real transactions; Deep Think selectors unverified against the live product; bug findings pending real execution.")]
SimpleDocTemplate("Simplify_Money_QA_TestCases.pdf",pagesize=A4,leftMargin=36,rightMargin=36,topMargin=36,bottomMargin=36).build(E)
