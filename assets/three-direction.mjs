// Renderer-neutral Three.js blocking helpers. Pass the project's own THREE namespace.
const rad = Math.PI / 180;
const clamp = v => Math.min(1, Math.max(0, v));

export function makeActor(T, {coat = 0x20686e, height = 1.6, skin = 0xba765a,
                              hair = 0x35282b, trousers = 0x283446} = {}) {
  if (!Number.isFinite(height) || height <= 0) throw Error("positive height required");
  const root = new T.Group(), joints = {}, eyes = [], brows = [];
  const mats = new Map(), geometries = new Set();
  function joint(name, parent, x, y, z) {
    const g = new T.Group();
    g.name = name;
    g.position.set(x, y, z);
    parent.add(g);
    joints[name] = g;
    return g;
  }
  function box(parent, color, dims, xyz) {
    if (!mats.has(color)) mats.set(color, new T.MeshStandardMaterial({color, roughness:0.76}));
    const mesh = new T.Mesh(new T.BoxGeometry(...dims), mats.get(color));
    geometries.add(mesh.geometry);
    mesh.position.set(...xyz);
    mesh.castShadow = mesh.receiveShadow = true;
    parent.add(mesh);
    return mesh;
  }
  // Grounded rest pose, +Z forward. Anatomical left is +X.
  const hips = joint("hips", root, 0, 0.8, 0);
  const chest = joint("chest", hips, 0, 0.02, 0);
  box(chest, coat, [0.50,0.54,0.30], [0,0.25,0]);
  const head = joint("head", chest, 0, 0.53, 0);
  box(head, skin, [0.48,0.43,0.42], [0,0.215,0]);
  box(head, hair, [0.51,0.12,0.45], [0,0.414,-0.014]);
  box(head, hair, [0.50,0.27,0.10], [0,0.245,-0.185]);
  const mouth = box(head, 0x732f39, [0.105,0.014,0.016], [0,0.115,0.213]);
  for (const s of [-1,1]) {
    const side = s > 0 ? "L" : "R";
    const arm = joint("shoulder"+side, chest, s*0.335, 0.455, 0);
    box(arm, coat, [0.16,0.32,0.205], [0,-0.115,0]);
    const elbow = joint("elbow"+side, arm, 0,-0.265,0);
    box(elbow, coat, [0.15,0.26,0.18], [0,-0.128,0]);
    const hand = joint("hand"+side, elbow, 0,-0.26,0);
    box(hand, skin, [0.145,0.15,0.16], [0,-0.067,0]);
    joint("grip"+side, hand, 0,-0.09,0.098);
    const leg = joint("hip"+side, hips, s*0.13,0,0);
    box(leg, trousers, [0.23,0.355,0.26],[0,-0.175,0]);
    const knee = joint("knee"+side, leg, 0,-0.35,0);
    box(knee, trousers, [0.213,0.355,0.23],[0,-0.175,0]);
    const foot = joint("foot"+side, knee, 0,-0.35,0);
    box(foot, 0x3c3331, [0.226,0.12,0.335],[0,-0.04,0.044]);
    box(head, 0xfff7e8, [0.104,0.085,0.014], [s*0.105,0.236,0.214]);
    const pupil = box(head, 0x251e22, [0.045,0.058,0.014], [s*0.105,0.236,0.226]);
    eyes.push({pupil,s});
    brows.push(box(head,hair,[0.104,0.021,0.02],[s*0.105,0.319,0.217]));
  }
  root.scale.setScalar(height/1.824);
  function gaze(x=0, y=0, worry=0, open=0) {
    eyes.forEach(({pupil,s},i)=>{
      pupil.position.x=s*0.105+0.024*Math.max(-1,Math.min(1,x));
      pupil.position.y=0.236+0.012*Math.max(-1,Math.min(1,y));
      brows[i].rotation.z=-s*0.32*clamp(worry);
    });
    mouth.scale.y=1+3*clamp(open);
  }
  function dispose() {
    geometries.forEach(g=>g.dispose());
    mats.forEach(m=>m.dispose());
    root.removeFromParent();
  }
  return {T, root, joints, gaze, dispose};
}

export function pose(actor, a, b, progress) {
  const {T,joints} = actor;
  const quat = v => new T.Quaternion().setFromEuler(
    new T.Euler(...(v ?? [0,0,0]).map(n=>n*rad), "XYZ"));
  for (const key of [...Object.keys(a),...Object.keys(b)]) {
    if (!Object.hasOwn(joints,key)) throw Error("unknown joint "+key);
  }
  for (const [key,g] of Object.entries(joints)) {
    g.quaternion.copy(quat(a[key])).slerp(quat(b[key]),clamp(progress));
  }
  actor.root.updateMatrixWorld(true);
}

export function cameraAt(s, f) {
  let p = clamp((f-s.in)/Math.max(1,s.out-s.in-1));
  if (s.ease==="smooth") p=p*p*(3-2*p);
  if (s.ease==="hold") p=0;
  return s.from.map((x,i)=>x+(s.to[i]-x)*p);
}

export function applyCamera(cam, shot, frame) {
  // Use an unparented perspective camera or an identity parent.
  const [x,y,z,tx,ty,tz,fov,roll] = cameraAt(shot,frame);
  cam.position.set(x,y,z);
  cam.up.set(0,1,0);
  cam.lookAt(tx,ty,tz);
  cam.rotateZ(roll*rad);
  cam.fov=fov;
  cam.updateProjectionMatrix();
  cam.updateMatrixWorld(true);
  return cam;
}

export function orbit(centre, r, degrees, lift=0) {
  const [x,y,z]=centre, a=degrees*rad;
  return [x+r*Math.sin(a),y+lift,z+r*Math.cos(a)];
}

export function reflectedPoint(point, planePoint, normal) {
  if (normal.lengthSq()===0) throw Error("nonzero plane normal required");
  const n=normal.clone().normalize();
  return point.clone().addScaledVector(n,-2*point.clone().sub(planePoint).dot(n));
}

export function scaleAt(object, anchorLocal, uniformScale) {
  // Hold a chosen local anchor in place while resizing.
  if (!(uniformScale>0)) throw Error("positive scale required");
  const before=object.localToWorld(anchorLocal.clone());
  object.scale.setScalar(uniformScale);
  const after=object.localToWorld(anchorLocal.clone());
  if(object.parent){
    object.parent.worldToLocal(before);
    object.parent.worldToLocal(after);
  }
  object.position.add(before.sub(after));
  object.updateMatrixWorld(true);
}
