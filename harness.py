import hashlib

RANGES = {
    "tel": (-399, -300),
    "tem": (-299, -200),
    "tef": (-199, -100),
    "ter": (-99, -1),
    "tes": (0, 0),
    "tec": (100, 255),
}
CODES = {
    "telLOCAL_ERROR": -399,
    "temMALFORMED": -299,
    "tefFAILURE": -199,
    "terRETRY": -99,
    "tesSUCCESS": 0,
    "tecCLAIM": 100,
}
def classify(v):
    for name, (lo, hi) in RANGES.items():
        if lo <= v <= hi:
            return name
    return "none"
def is_tel(v): return -399 <= v <= -300
def is_tem(v): return -299 <= v <= -200
def is_tef(v): return -199 <= v <= -100
def is_ter(v): return -99 <= v <= -1
def is_tes(v): return v == 0
def is_tec(v): return v >= 100

cases = []
def case(cid, desc, got, expected):
    cases.append((cid, desc, got, expected))

case("tel-low", "tel low boundary -399", classify(-399), "tel")
case("tel-high", "tel high boundary -300", classify(-300), "tel")
case("tem-low", "tem low boundary -299", classify(-299), "tem")
case("tem-high", "tem high boundary -200", classify(-200), "tem")
case("tef-low", "tef low boundary -199", classify(-199), "tef")
case("tef-high", "tef high boundary -100", classify(-100), "tef")
case("ter-low", "ter low boundary -99", classify(-99), "ter")
case("ter-high", "ter high boundary -1", classify(-1), "ter")
case("tes-zero", "tes is zero", classify(0), "tes")
case("tec-low", "tec low boundary 100", classify(100), "tec")
case("tec-high", "tec high boundary 255", classify(255), "tec")
case("gap-1-99", "values 1 to 99 unclassified", classify(50), "none")
case("below-tel", "below tel unclassified", classify(-400), "none")
case("above-tec-model", "above 255 unclassified in model range", classify(256), "none")
case("code-tel", "telLOCAL_ERROR value", CODES["telLOCAL_ERROR"], -399)
case("code-tem", "temMALFORMED value", CODES["temMALFORMED"], -299)
case("code-tef", "tefFAILURE value", CODES["tefFAILURE"], -199)
case("code-ter", "terRETRY value", CODES["terRETRY"], -99)
case("code-tes", "tesSUCCESS value", CODES["tesSUCCESS"], 0)
case("code-tec", "tecCLAIM value", CODES["tecCLAIM"], 100)
case("pred-tel", "is_tel predicate", is_tel(-350), True)
case("pred-tem", "is_tem predicate", is_tem(-250), True)
case("pred-tef", "is_tef predicate", is_tef(-150), True)
case("pred-ter", "is_ter predicate", is_ter(-50), True)
case("pred-tes", "is_tes predicate", is_tes(0), True)
case("pred-tec", "is_tec predicate", is_tec(150), True)
case("pred-exclusive", "classes are exclusive at -100", [is_tel(-100), is_tem(-100), is_tef(-100), is_ter(-100), is_tes(-100), is_tec(-100)].count(True), 1)
case("range-widths", "tel tem tef ter widths 100 100 100 99", [RANGES[k][1]-RANGES[k][0]+1 for k in ("tel", "tem", "tef", "ter")], [100, 100, 100, 99])
case("negative-not-success", "negative is not tes", is_tes(-1), False)
case("tec-predicate-open", "is_tec predicate is open above 100", is_tec(300), True)

lines = []
passed = 0
for cid, desc, got, expected in cases:
    ok = got == expected
    passed += 1 if ok else 0
    lines.append(f"case {cid} {'PASS' if ok else 'FAIL'} {desc}")
lines.append(f"cases={len(cases)} passed={passed} failed={len(cases)-passed}")
body = "\n".join(lines) + "\n"
print(body, end="")
print("results_sha256=" + hashlib.sha256(body.encode()).hexdigest())
print("HARNESS OK" if passed == len(cases) else "HARNESS FAIL")
