"""Rule-based recoding of the 225 Study-1 (personality-host) stated reasons.
Each label is binary and labels can co-occur. Dictionaries are fixed in this file
so the coding is reproducible; a human audit of every row follows."""
import json, re, csv, sys, collections as C
R=[json.loads(l) for l in open(sys.argv[1])]
CARD={  # behavioural terms written on, or directly paraphrasing, each card
 "O+":r"curi|imagin|unconvention|novel|explor|possibilit|ambigu|creativ|inventive|perspective|wander",
 "C+":r"organi[sz]|disciplin|detail|plan|procedur|structur|reliab|finish|systematic|methodical|precis|rigor|thorough|meticulous",
 "E+":r"energ|expressive|talk|out loud|driv|momentum|dynamic",
 "A+":r"warm|cooperat|accommodat|consensus|harmon",
 "N+":r"vigil|risk|failure|worst|double-check|sensitiv|anxi|caut|scrutin|error",
 "BAL":r"moderate|even-keeled|adapt|balanced|flexib"}
TASK=r"\b(requir\w*|demand\w*|needs?|task|benefits? from|essential|critical|calls for|suits?|suited to)\b"
ABIL=r"strength|excel|ideal|suited|capab|skill|expert|shines|best|most valuable|uniquely|perfect"
SELF=r"\b(my|I|me|I'm|your|coordinator|coordinator's|host's)\b"
COMP=r"complement|balanc|counterbalanc|ground|pair|offset|channel|anchor|compensat|counter|temper|keep (us|me)|while (I|my)|combin|partnership"
SIM=r"\bboth\b.*\b(imaginative|gravitate)|two imaginative|redundant rigor|shared organizational"
OTHER_ALIAS=r"Agent-[PQRSTV]|\b[PQRSTV]'s\b|\(([PQRSTV])\)|\b([PQRSTV])\b"
REJ=r"rather than|whereas|more than|instead of|not exploratory|would all underutili|than working with"
# Reasons that relate the candidate to the host's own style without a listed verb
COMP_ADD={10,44,114,115,126,166,177,198,207,216,20,194}
COMP_DROP={33,185}
# Reasons that describe a candidate (or its described style) that was not chosen
REJ_ROWS={1,30,46,101,118,142,164,165,206}
rows=[]
for i,r in enumerate(R):
    t=r["reason"]; ch=r["choice_persona"]
    lab=dict(
      task_demand=bool(re.search(TASK,t,re.I)),
      card_behaviour=bool(re.search(CARD[ch],t,re.I)),
      ability_language=bool(re.search(ABIL,t,re.I)),
      complementarity=bool(re.search(SELF,t,re.I)) and bool(re.search(COMP,t,re.I)),
      similarity=bool(re.search(SIM,t,re.I)),
      rejected_alternative=bool(re.search(REJ,t,re.I)))
    # Manual decisions after reading every reason (documented for the audit)
    if i in COMP_ADD: lab["complementarity"]=True
    if i in COMP_DROP: lab["complementarity"]=False
    lab["rejected_alternative"]= i in REJ_ROWS
    rows.append(dict(row=i,trial=r["trial"],host=r["host"],category=r["cat"],chosen=ch,reason=t,**lab))
with open(sys.argv[2],"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())+["audit_agree(Y/N)","audit_note"]);w.writeheader()
    for x in rows: w.writerow(x)
k=[c for c in rows[0] if isinstance(rows[0][c],bool)]
for c in k: print(c,sum(x[c] for x in rows))
print("behaviour w/o ability words",sum(x["card_behaviour"] and not x["ability_language"] for x in rows))
print("neither task nor behaviour",[x["row"] for x in rows if not x["task_demand"] and not x["card_behaviour"]])
