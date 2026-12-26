"""Compile a single-narrator director's board. Standard library, offline."""
import argparse
import csv
import json
import math
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent.parent
FIELDS = "id frame focus action set light reflection cut".split()


def need(ok, why):
    if not ok:
        raise ValueError(why)


def string(v):
    return isinstance(v, str) and bool(v.strip())


def num(v):
    return type(v) in (float, int) and math.isfinite(v)


def rows(seq, label, optional=False):
    need(isinstance(seq, list) and (optional or len(seq)), label + " must be an array")
    return seq


def span(a, b, total, label):
    need(type(a) is int and type(b) is int and 0 <= a < b <= total, label + " invalid frame range")


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)


def gain(v):
    return 0 if v is None else 10 ** (v / 20)


def levels(mix, t):
    for left, right in zip(mix, mix[1:]):
        if left[0] <= t <= right[0]:
            k = (t - left[0]) / (right[0] - left[0])
            out = []
            for a, b in zip(left[1:], right[1:]):
                amp = gain(a) * (1 - k) + gain(b) * k
                out.append(None if not amp else round(20 * math.log10(amp), 2))
            return out
    raise ValueError("missing mix coverage")


def camera(s, f):
    p = min(1, max(0, (f-s["in"]) / max(1, s["out"]-s["in"]-1)))
    if s["ease"] == "smooth":
        p = p*p*(3-2*p)
    return [round(x+(y-x)*p, 5) for x, y in zip(s["from"], s["to"])]


def validate(d):
    need(isinstance(d, dict), "Expected an object")
    for k in ("title", "language", "source", "setPlan", "research"):
        need(string(d.get(k)), "missing " + k)
    need(isinstance(d.get("cast"), dict) and d["cast"] and all(string(x) for x in d["cast"].values()), "cast entries required")
    need(d["timing"] in ("planned", "estimated", "aligned", "verified"), "timing status unknown")
    fps, n = d["fps"], d["frames"]
    need(type(fps) is int and 1 <= fps <= 240 and type(n) is int and 0 < n <= fps*3600, "check fps and frames (integer fps, up to one hour)")
    end, ids = 0, set()
    for s in rows(d["shots"], "shots"):
        need(isinstance(s, dict) and all(string(s.get(k)) for k in FIELDS), "incomplete shot near frame %s" % end)
        name = s["id"]
        need(name not in ids, "repeated shot " + name)
        ids.add(name)
        span(s["in"], s["out"], n, name)
        need(s["in"] == end, name + " shot gap/overlap near frame %s" % end)
        end = s["out"]
        need(s["ease"] in ("linear", "smooth", "hold"), name + " ease")
        for k in ("from", "to"):
            v = s[k]
            need(isinstance(v, list) and len(v) == 8 and all(num(x) for x in v) and 0 < v[6] < 180, name + " camera vector")
        if s["ease"] == "hold" or s["out"]-s["in"] == 1:
            need(s["from"] == s["to"], name + " lock requires identical cameras")
        for f in range(s["in"], end):
            v = camera(s, f)
            need(math.hypot(v[0]-v[3], v[2]-v[5]) > .00001, f"{name} at {f} camera on target or parallel to world up")
    need(end == n, "shots must cover last frame")
    words, caps, prev = [], [], 0
    for i, line in enumerate(rows(d["lines"], "lines"), 1):
        who, intent = line["speaker"], line["intent"]
        need(string(who) and string(intent), f"line {i} needs speaker and intent")
        ww = rows(line["words"], "words")
        for j, w in enumerate(ww, 1):
            label = f"L{i}W{j}"
            need(isinstance(w, list) and len(w) == 5, label + " needs five fields")
            a, b, token, voice, act = w
            span(a,b,n,label)
            need(a >= prev, label + " speech overlaps or is out of order")
            need(all(string(q) for q in w[2:]) and len(token.split()) == 1, label + " needs one token, delivery and visible action")
            words.append([a,b,label,who,token,intent,voice,act])
            prev = b
        caps.append([ww[0][0],ww[-1][1]," ".join(w[2] for w in ww)])
    for a,b,tx in rows(d.get("soundCaptions", []), "soundCaptions", True):
        span(a,b,n,"sound caption")
        need(string(tx),"sound caption text")
        caps.append([a,b,tx])
    caps.sort()
    need(all(l[1] <= r[0] for l,r in zip(caps,caps[1:])), "caption collision, split the phrase or move the sound caption")
    mix = rows(d["mix"], "mix")
    last = -1
    for key in mix:
        need(isinstance(key,list) and len(key) == 4 and type(key[0]) is int and last < key[0] <= n, "mix keys need ascending frames")
        need(all(x is None or (num(x) and -120 <= x <= 24) for x in key[1:]), "gain outside supported range")
        last = key[0]
    need(mix[0][0] == 0 and last == n, "mix must cover 0 through total frames")
    for a,p,b,k,note in rows(d["events"], "events", True):
        span(a,b,n,"event")
        need(type(p) is int and a <= p < b and k in ("fx","act","focus","light") and string(note), "invalid event or peak")
        if k == "fx":
            need(levels(mix,p)[2] is not None, f"effect peaks on muted bus at {p}")
    for a,b,note in rows(d["quiet"], "quiet", True):
        span(a,b,n,"quiet")
        need(string(note), "explain protected interval")
        for f in range(a,b):
            music,_,fx = levels(mix,f)
            need(music is None and fx is None, f"protected frame {f} needs muted score and fx")
        for x,_,y,k,_ in d["events"]:
            need(k != "fx" or y <= a or x >= b, f"effect tail overlaps quiet {a}..{b}")
    return words, caps


def segments(d, words, caps):
    n, fps = d["frames"], d["fps"]
    edges = set(range(0,n,fps)) | {n}
    for s in d["shots"]:
        edges.update([s["in"],s["out"]])
    for item in words + caps + d["quiet"]:
        edges.update(item[:2])
    for a,p,b,_,_ in d["events"]:
        edges.update([a,p,p+1,b])
    edges.update(k[0] for k in d["mix"])
    seq = sorted(edges)
    wi = ci = si = 0
    for a,b in zip(seq,seq[1:]):
        while a >= d["shots"][si]["out"]:
            si += 1
        shot = d["shots"][si]
        while wi < len(words) and a >= words[wi][1]:
            wi += 1
        while ci < len(caps) and a >= caps[ci][1]:
            ci += 1
        cap = caps[ci][2] if ci < len(caps) and caps[ci][0] <= a else ""
        vo = words[wi][2:] if wi < len(words) and words[wi][0] <= a else ["","","[pause]","Leave space","No speech","Continue shot action"]
        q = " / ".join(t for x,y,t in d["quiet"] if x <= a < y)
        cues = " / ".join(k + (" HIT " if a == p else " ") + t for x,p,y,k,t in d["events"] if x <= a < y)
        yield {"in":a,"out":b,"start_s":round(a/fps,5),"end_s":round(b/fps,5),"shot":shot["id"],
               **dict(zip(["word_id","speaker","token","intent","delivery","gesture"],vo)),
               "caption":cap,"view":shot["frame"],"camera_in":camera(shot,a),"camera_last":camera(shot,b-1),
               "focus":shot["focus"],"blocking":shot["action"],"set":shot["set"],"light":shot["light"],
               "reflection":shot["reflection"],"cut":shot["cut"],"mix_in_dB":levels(d["mix"],a),
               "mix_last_dB":levels(d["mix"],b-1),"event":cues,"protected":q,"timing":d["timing"]}


def timecode(frame,fps):
    ms = (frame*1000+fps//2)//fps
    sec, ms = divmod(ms,1000)
    minute, sec = divmod(sec,60)
    hour, minute = divmod(minute,60)
    return f"{hour:02}:{minute:02}:{sec:02},{ms:03}"


def table(path, header, data):
    def cell(v):
        if isinstance(v,(list,dict)):
            return json.dumps(v,ensure_ascii=False)
        if isinstance(v,str) and v.lstrip().startswith(("=","+","-","@")):
            return "'" + v
        return v
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        wr = csv.writer(f)
        wr.writerow(header)
        wr.writerows([cell(v) for v in row] for row in data)


def compile_board(d,out):
    words,caps = validate(d)
    seq = list(segments(d,words,caps))
    n,fps = d["frames"],d["fps"]
    need(sum(r["out"]-r["in"] for r in seq) == n,"timeline coverage")
    report = {"status":"checked","timing":d["timing"],"fps":fps,"frames":n,
              "shots":len(d["shots"]),"tokens":len(words),"intervals":len(seq),
              "unverified":["spoken sync","visual staging","actual sound levels","audience response"]}
    if not out:
        return report
    need(not out.exists() or (out.is_dir() and not any(out.iterdir())), "use a new or empty output folder")
    out.mkdir(exist_ok=True,parents=True)
    def save(name,content):
        (out/name).write_text(content,encoding="utf-8")
    table(out/"timeline.csv",list(seq[0]),[row.values() for row in seq])
    table(out/"words.csv",["in","out","id","speaker","token","intent","delivery","gesture"],words)
    keys = ["id","in","out","frame","from","to","ease"] + FIELDS[2:]
    table(out/"shots.csv",keys,([s[k] for k in keys] for s in d["shots"]))
    save("captions.srt","".join(f"{i}\n{timecode(a,fps)} --> {timecode(b,fps)}\n{tx}\n\n" for i,(a,b,tx) in enumerate(caps,1)))
    script = [" ".join(w[2] for w in l["words"]) for l in d["lines"]]
    save("recording.txt","\n".join(script)+"\n")
    requests = {"status":"prepared locally, no calls made","timing":d["timing"],"fps":fps,
        "speech":[{"line":i+1,"speaker":l["speaker"],"text":script[i],"direction":l["intent"],
                   "word_notes":[[w[2],w[3]] for w in l["words"]]} for i,l in enumerate(d["lines"])],
        "sound":{"mix":d["mix"],"quiet":d["quiet"],"effects":[e for e in d["events"] if e[3]=="fx"]},
        "panels":[{"shot":s["id"],"first":s["in"],"last":s["out"]-1,"brief":" · ".join(s[k] for k in FIELDS[1:-1])} for s in d["shots"]],
        "cast":d["cast"],"floor":d["setPlan"],"files":["timeline.csv","words.csv","shots.csv","captions.srt","recording.txt","board.json"]}
    save("handoff.json",dump(requests))
    save("board.json",dump(d))
    save("report.json",dump(report))
    page=(BASE/"assets"/"review.html").read_text(encoding="utf-8")
    data=json.dumps({"board":d,"segments":seq},ensure_ascii=False,allow_nan=False).replace("<","\\u003c")
    save("review.html",page.replace("__BOARD_JSON__",data))
    return report


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("board",type=Path)
    group=ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--check",action="store_true")
    group.add_argument("--out",type=Path)
    args=ap.parse_args()
    try:
        board=json.loads(args.board.read_text(encoding="utf-8-sig"))
        print(dump(compile_board(board,args.out)))
    except (OSError,ValueError,KeyError,IndexError,TypeError,AttributeError,OverflowError) as ex:
        print("Board error:",ex,file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    sys.exit(main())
