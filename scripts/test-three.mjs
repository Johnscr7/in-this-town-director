// Optional. Run with Node 18+ in a project where the three package is installed.
import * as T from "three";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {applyCamera,cameraAt,makeActor,orbit,pose,reflectedPoint,scaleAt} from "../assets/three-direction.mjs";

const d=JSON.parse(readFileSync(new URL("../examples/mirror.json",import.meta.url),"utf8"));
const a=makeActor(T,{height:1.55});
const bounds=new T.Box3().setFromObject(a.root);
assert(Math.abs(bounds.min.y)<1e-6);
assert(Math.abs(bounds.max.y-1.55)<1e-6);
const hand=()=>a.joints.gripR.getWorldPosition(new T.Vector3());
const rest=hand(), end={shoulderR:[-60,0,5],elbowR:[-20,0,0]};
pose(a,{},end,1);
assert(hand().distanceTo(rest)>.3);
pose(a,{},end,0);
assert(hand().distanceTo(rest)<1e-8);
assert.throws(()=>pose(a,{}, {spareArm:[0,0,0]},.5));
a.gaze(1,.2,.6,.1);
const parent=new T.Group();
parent.rotation.y=.35;
parent.add(a.root);
a.root.rotation.y=-.67;
const pivot=new T.Vector3(.1,.23,.1);
const before=a.root.localToWorld(pivot.clone());
scaleAt(a.root,pivot,2);
assert(before.distanceTo(a.root.localToWorld(pivot.clone()))<1e-7);
const n=new T.Vector3(0,0,2), base=new T.Vector3(0,0,1), eye=new T.Vector3(-1,1,4);
const img=reflectedPoint(eye,base,n);
assert.equal(img.z,-2);
assert(eye.distanceTo(reflectedPoint(img,base,n))<1e-7);
assert(Math.abs(orbit([0,0,0],3,90)[0]-3)<1e-7);
const cam=new T.PerspectiveCamera(48,9/16,.01,100);
// Approximate blocking marks for the proposed scene. No occlusion test.
const marks={hair:[0,1.12,.92], braid:[0,1.13,-1.10], bangle:[-.16,1.27,-1.25],
  portrait:[1.44,1.27,.12], stool:[0,.92,.92], sister:[0,1.42,1.4], hands:[0,1,1.09]};
const checks={A:["hair","braid","bangle"],C:["braid","bangle"],E:["portrait"],
  F:["portrait"],H:["stool","sister"],I:["hands"]};
for (const s of d.shots){
  for(let f=s.in;f<s.out;f++){
    const v=cameraAt(s,f);
    applyCamera(cam,s,f);
    const aim=new T.Vector3(...v.slice(3,6)).project(cam);
    assert(Math.hypot(aim.x,aim.y)<1e-7 && aim.z>-1 && aim.z<1);
    for(const label of checks[s.id]??[]){
      const m=new T.Vector3(...marks[label]).project(cam);
      assert(Math.max(Math.abs(m.x),Math.abs(m.y))<.9 && Math.abs(m.z)<1,
             label+" out of frame at "+f);
    }
    if(s.id==="A") assert(new T.Vector3(...marks.portrait).project(cam).x>1.1);
  }
}
const rolled={...d.shots[0],from:[1,1,5,0,1,0,52,12],to:[1,1,5,0,1,0,52,12]};
applyCamera(cam,rolled,2);
const rotation=cam.quaternion.clone();
applyCamera(cam,rolled,2);
assert(rotation.angleTo(cam.quaternion)<1e-6);
a.dispose();
console.log("OK — rig bounds, reset, pivot, mirror, orbit and "+d.frames+" camera frames");
