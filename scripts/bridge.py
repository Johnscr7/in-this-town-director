"""Normalize project/connector word spans or match a host's tools. No network access."""
import argparse
import json
import sys
import unicodedata
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from board import BASE, dump, need, rows, string, validate


def match(data):
    if isinstance(data,dict):
        data=data.get("tools")
    names=[s.get("name") if isinstance(s,dict) else s for s in rows(data,"tool inventory",True)]
    need(all(string(s) for s in names),"supply only tool names or objects with a name")
    routes=json.loads((BASE/"assets"/"connectors.json").read_text(encoding="utf-8"))
    for r in routes:
        candidates=[]
        for key in r.pop("tools"):
            for name in names:
                if name==key or name.endswith("__"+key) or name.endswith("__vidiq_"+key):
                    candidates.append(name)
        r["candidates"]=list(dict.fromkeys(candidates))
        r["state"]="inspect live schema" if candidates else "fallback"
    return {"execution":"none","routes":routes}


def normalize(data,fps,source,status):
    need(1 <= fps <= 240,"fps must be 1..240")
    if isinstance(data,dict):
        data=data.get("words")
    prior=Decimal(0)
    result=[]
    for i,row in enumerate(rows(data,"word input"),1):
        if isinstance(row,dict):
            a,b,token=row["start"],row["end"],row["word"]
        else:
            need(isinstance(row,list) and len(row)>=3,"need start, end and word")
            a,b,token=row[:3]
        x,y=Decimal(str(a)),Decimal(str(b))
        need(x.is_finite() and y.is_finite() and prior <= x < y <= 3600,f"word {i} overlaps, out of order or invalid")
        need(string(token) and len(token.split())==1,f"word {i} must be one token")
        start,end=[int((v*fps).to_integral_value(rounding=ROUND_HALF_UP)) for v in (x,y)]
        need(start<end,f"word {i} collapses at this frame rate, review the recording")
        entry={"in":start,"out":end,"word":token.strip(),"seconds":[float(x),float(y)]}
        if isinstance(row,list) and len(row)>=5:
            entry["passage"],entry["phraseIndex"]=row[3],row[4]
        result.append(entry)
        prior=y
    return {"fps":fps,"timing":status,"source":source,"spans":result}


def anchors(d,wordmap):
    words,_=validate(d)
    need(d["fps"]==wordmap["fps"],"use matching frame rates")
    spans=wordmap["spans"]
    need(len(words)==len(spans),"different number of words, reconcile script and take")
    changes=[]
    for old,new in zip(words,spans):
        token=old[4]
        need(unicodedata.normalize("NFC",token)==unicodedata.normalize("NFC",new["word"]),
             "text mismatch at "+old[2]+", compare the take manually")
        changes.append({"id":old[2],"word":token,"old":[old[0],old[1]],"new":[new["in"],new["out"]],
                        "shift":[new["in"]-old[0],new["out"]-old[1]]})
    return {"source":wordmap["source"],"timing":wordmap["timing"],"changes":changes,
            "action":"Review these deltas and remap dependent picture, sound and silence before compiling. Board unchanged."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="mode",required=True)
    w=sub.add_parser("words",help="import seconds, optionally compare a board")
    w.add_argument("--fps",type=int,required=True)
    w.add_argument("--timing",choices=["planned","estimated","aligned","verified"],default="estimated")
    w.add_argument("--compare",type=Path)
    for task in (sub.add_parser("match",help="match disclosed tool names"),w):
        task.add_argument("input",type=Path)
        task.add_argument("--out",type=Path)
    a=p.parse_args()
    try:
        raw=json.loads(a.input.read_text(encoding="utf-8-sig"))
        if a.mode=="words":
            result=normalize(raw,a.fps,a.input.name,a.timing)
            if a.compare:
                doc=json.loads(a.compare.read_text(encoding="utf-8-sig"))
                result=anchors(doc,result)
        else:
            result=match(raw)
        if a.out:
            with a.out.open("x",encoding="utf-8") as stream:
                stream.write(dump(result)+"\n")
        else:
            sys.stdout.buffer.write((dump(result)+"\n").encode("utf-8"))
    except (OSError,ValueError,KeyError,TypeError,IndexError,InvalidOperation,OverflowError,AttributeError) as ex:
        print("Bridge error:",ex,file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    sys.exit(main())
