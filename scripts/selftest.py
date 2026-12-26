"""Offline functional tests. No external files or network required."""
import json
import re
import tempfile
import unittest
from pathlib import Path
from board import BASE, camera, compile_board, levels, segments, timecode, validate
from bridge import match, normalize, anchors


def read(name="mirror"):
    return json.loads((BASE/"examples"/(name+".json")).read_text(encoding="utf-8"))


class Checks(unittest.TestCase):
    def test_contiguous(self):
        for name in ("mirror","kettle"):
            d=read(name)
            words,caps=validate(d)
            seq=list(segments(d,words,caps))
            self.assertEqual([f for s in seq for f in range(s["in"],s["out"])],list(range(d["frames"])))
            for a,b,code,*_ in words:
                self.assertEqual(sum(s["out"]-s["in"] for s in seq if s["word_id"]==code),b-a)
            self.assertTrue(any(s["token"]=="[pause]" for s in seq))
            self.assertTrue(all(s["in"]//d["fps"]==(s["out"]-1)//d["fps"] for s in seq))

    def test_cross_cut(self):
        d=read()
        d["shots"][0]["out"]=d["shots"][1]["in"]=51
        seq=list(segments(d,*validate(d)))
        self.assertEqual([s["shot"] for s in seq if s["word_id"]=="L2W1" and s["in"] in [46,51]],["A","B"])

    def test_camera_endpoints(self):
        for s in read()["shots"]:
            self.assertEqual(camera(s,s["in"]),s["from"])
            self.assertEqual(camera(s,s["out"]-1),s["to"])

    def test_camera_singular(self):
        d=read()
        d["shots"][0]["from"]=[0,1,0,0,0,0,52,0]
        with self.assertRaisesRegex(ValueError,"parallel"):
            validate(d)

    def test_bad_intervals(self):
        for delta in (-1,1):
            d=read()
            d["shots"][1]["in"]+=delta
            with self.assertRaisesRegex(ValueError,"gap/overlap"):
                validate(d)
        d=read()
        d["lines"][0]["words"][1][0]=0
        with self.assertRaisesRegex(ValueError,"speech"):
            validate(d)

    def test_quiet_and_effects(self):
        d=read()
        d["events"].append([210,218,245,"fx","tail spills over"])
        with self.assertRaisesRegex(ValueError,"tail overlaps"):
            validate(d)
        d=read()
        d["mix"][4][1]=-10
        with self.assertRaisesRegex(ValueError,"protected"):
            validate(d)
        self.assertEqual(levels([[0,None,-4,0],[10,0,-4,None]],5),[-6.02,-4.0,-6.02])

    def test_no_caption_spoiler(self):
        d=read()
        seq=list(segments(d,*validate(d)))
        self.assertEqual(min(s["in"] for s in seq if "माला" in s["caption"]),388)
        d["soundCaptions"]=[[3,16,"noise"]]
        with self.assertRaisesRegex(ValueError,"caption collision"):
            validate(d)

    def test_contacts_and_silence(self):
        d=read("kettle")
        seq=list(segments(d,*validate(d)))
        self.assertTrue({36,45,53,224,230}.issubset({s["in"] for s in seq if "act HIT" in s["event"]}))
        self.assertTrue(all(s["protected"] and not s["word_id"] for s in seq if s["in"]>=181))
        self.assertEqual(next(s for s in seq if s["in"]==151)["caption"],"[kettle boils]")

    def test_import_compare(self):
        d=read()
        lines=[[a/30,b/30,t] for l in d["lines"] for a,b,t,_,_ in l["words"]]
        w=normalize(lines,30,"mock","planned")
        self.assertTrue(all(s["shift"]==[0,0] for s in anchors(d,w)["changes"]))
        w["spans"][3]["word"]="other"
        with self.assertRaisesRegex(ValueError,"mismatch"):
            anchors(d,w)
        x=normalize({"words":[{"start":.05,"end":.15,"word":"yes"}]},30,"test","aligned")
        self.assertEqual(x["spans"][0]["in"],2)
        with self.assertRaises(ValueError):
            normalize([[0,.3,"a"],[.2,.6,"b"]],30,"test","estimated")

    def test_match(self):
        r=match(["mcp__host__vidiq_vidiq_channel_analytics",{"name":"google_drive_search"}])
        self.assertEqual(r["execution"],"none")
        self.assertEqual({x["id"] for x in r["routes"] if x["candidates"]},{"performance","brief"})
        self.assertTrue(all(x["state"]=="fallback" for x in match([])["routes"]))

    def test_export(self):
        self.assertEqual(timecode(108001,30),"01:00:00,033")
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/"a path with spaces"
            d=read()
            d["title"]="</script><script>example</script>"
            compile_board(d,out)
            page=(out/"review.html").read_text(encoding="utf-8")
            self.assertNotIn(d["title"],page)
            self.assertNotIn("__BOARD_JSON__",page)
            self.assertIn("ऐनाभित्र",(out/"captions.srt").read_text(encoding="utf-8"))
            with self.assertRaisesRegex(ValueError,"empty output"):
                compile_board(d,out)

    def test_links(self):
        for md in BASE.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)",md.read_text(encoding="utf-8")):
                if "://" not in target:
                    self.assertTrue((md.parent/target).is_file(),str(md)+" missing "+target)


if __name__=="__main__":
    unittest.main(verbosity=2)
