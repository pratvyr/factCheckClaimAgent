import re, json
STOP=set("the a an is are was were of to in on and or it this that".split())
NEG={"not","no","never","none","cannot","doesnt","isnt"}
def toks(s): return [w for w in re.findall(r"[a-z0-9.]+",s.lower().replace("'","")) if w not in STOP]
def numbers(s): return set(re.findall(r"\d+(?:\.\d+)?",s))
def check_claim(claim,evidence):
    if not claim.strip(): raise ValueError("empty claim")
    ct=set(toks(claim)); best=None
    for ev in evidence:
        et=set(toks(ev)); overlap=len(ct&et)/max(1,len(ct))
        if best is None or overlap>best[0]: best=(overlap,ev)
    overlap,ev=best
    neg_flip=bool(set(toks(claim))&NEG) != bool(set(toks(ev))&NEG)
    num_mismatch=bool(numbers(claim)) and numbers(claim)!=numbers(ev) and bool(numbers(ev))
    if overlap<0.35: verdict="insufficient_evidence"
    elif neg_flip or num_mismatch: verdict="contradicted"
    else: verdict="supported"
    return {"claim":claim,"verdict":verdict,"overlap":round(overlap,3),"evidence":ev,
            "negation_flip":neg_flip,"number_mismatch":num_mismatch,
            "audit":["mock corpus only","verdict is heuristic, human review advised"]}
EVIDENCE=["ESP32 deep sleep current is about 10 microamps",
          "The BME280 measures temperature humidity and pressure over I2C",
          "LoRa modules in India commonly use the 865 MHz band"]
def run_demo():
    return json.dumps([check_claim(c,EVIDENCE) for c in
      ["ESP32 deep sleep current is about 10 microamps",
       "ESP32 deep sleep current is about 500 microamps",
       "The moon landing was filmed in a studio"]],indent=2)
