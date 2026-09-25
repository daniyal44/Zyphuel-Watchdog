# build_html.py
import re
import os

print("Assembling index.html...")

with open('prompt_full.md', 'r', encoding='utf-8') as f:
    full_prompt = f.read()

with open('scene_extracted.js', 'r', encoding='utf-8') as f:
    scene_js = f.read()

with open('temp_tier.js', 'r', encoding='utf-8') as f:
    tier_js = f.read()

def extract_string(text, name):
    target = f'export const {name} ='
    p = text.find(target)
    if p == -1: return ""
    q1 = text.find('"', p)
    if q1 == -1: return ""
    q2 = text.find('";', q1)
    if q2 == -1: return ""
    return text[q1+1:q2]

track_ribbon = extract_string(full_prompt, 'TRACK_RIBBON')
lap_centreline = extract_string(full_prompt, 'LAP_CENTRELINE')
flag_diamonds = extract_string(full_prompt, 'FLAG_DIAMONDS')

s = full_prompt.find('export const CIRCUIT_PATH')
e = full_prompt.find('export const CIRCUIT_MARKERS')
circuit_path_raw = full_prompt[s:e].strip()
circuit_path_clean = circuit_path_raw.replace('export const CIRCUIT_PATH: readonly CircuitPoint[] =', 'const CIRCUIT_PATH =')

# Replace export keywords
scene_js_clean = scene_js.replace('export const ', 'const ')
scene_js_clean = scene_js_clean.replace('export class HeroScene', 'class HeroScene')
scene_js_clean = scene_js_clean.replace('export default ', '')
tier_js_clean = tier_js.replace('export const ', 'const ')

# Procedural fallback load() replacement
p_load_start = scene_js_clean.find("async load() {")
p_build_head = scene_js_clean.find("buildHead(diffuse,", p_load_start)
p_load_end = scene_js_clean.rfind("}", 0, p_build_head) + 1

procedural_load_code = """
  async load() {
    const textureLoader = new TextureLoader();
    const loadTexture = (file, srgb = false, forGltf = false) =>
      new Promise((resolve, reject) => {
        textureLoader.load(
          `${ASSETS}/${file}`,
          (texture) => {
            if (srgb) texture.colorSpace = SRGBColorSpace;
            if (forGltf) texture.flipY = false;
            texture.minFilter = LinearMipmapLinearFilter;
            texture.generateMipmaps = true;
            resolve(texture);
          },
          undefined,
          reject
        );
      });

    const dracoLoader = new DRACOLoader();
    dracoLoader.setDecoderPath("https://cdn.jsdelivr.net/npm/three@0.185.0/examples/jsm/libs/draco/gltf/");
    const gltfLoader = new GLTFLoader();
    gltfLoader.setDRACOLoader(dracoLoader);

    let env = null;
    let headMaps = null;
    let helmetGltf = null;
    let noise = null;

    // Quick probe for external assets with short timeout
    const assetsAvailable = await new Promise((resolve) => {
      const img = new Image();
      const timer = setTimeout(() => resolve(false), 150);
      img.onload = () => { clearTimeout(timer); resolve(true); };
      img.onerror = () => { clearTimeout(timer); resolve(false); };
      img.src = `${ASSETS}/noise.webp`;
    });

    try {
      if (!assetsAvailable) throw new Error("Assets not hosted locally");
      [env, headMaps, helmetGltf, noise] = await Promise.all([
        new RGBELoader().loadAsync(`${ASSETS}/studio-light.hdr`),
        Promise.all([
          loadTexture("person-diffuse.webp", true),
          loadTexture("person-depth.webp"),
          loadTexture("person-alpha.webp"),
          loadTexture("person-normal.webp"),
        ]),
        gltfLoader.loadAsync(`${ASSETS}/helmet3.glb`),
        loadTexture("noise.webp"),
      ]);
    } catch (err) {
      console.warn("External 3D assets not present at ASSETS, generating self-contained procedural assets:", err);
      
      // 1. Procedural Noise Texture (256x256)
      const nCanvas = document.createElement("canvas");
      nCanvas.width = 256; nCanvas.height = 256;
      const nCtx = nCanvas.getContext("2d");
      const nImg = nCtx.createImageData(256, 256);
      for (let y = 0; y < 256; y++) {
        for (let x = 0; x < 256; x++) {
          let v = 0;
          let amp = 0.5, freq = 0.04;
          for (let o = 0; o < 4; o++) {
            v += (Math.sin(x * freq) * Math.cos(y * freq) * 0.5 + 0.5) * amp;
            amp *= 0.5; freq *= 2.1;
          }
          const c = Math.floor(v * 255);
          const idx = (y * 256 + x) * 4;
          nImg.data[idx] = c; nImg.data[idx + 1] = c; nImg.data[idx + 2] = c; nImg.data[idx + 3] = 255;
        }
      }
      nCtx.putImageData(nImg, 0, 0);
      noise = new CanvasTexture(nCanvas);
      noise.wrapS = RepeatWrapping; noise.wrapT = RepeatWrapping;
      noise.minFilter = LinearMipmapLinearFilter; noise.generateMipmaps = true;

      // 2. Procedural Studio Environment
      const eCanvas = document.createElement("canvas");
      eCanvas.width = 512; eCanvas.height = 256;
      const eCtx = eCanvas.getContext("2d");
      const eGrad = eCtx.createLinearGradient(0, 0, 0, 256);
      eGrad.addColorStop(0, "#ffffff");
      eGrad.addColorStop(0.25, "#d0e4f0");
      eGrad.addColorStop(0.7, "#1c2026");
      eGrad.addColorStop(1, "#090a0b");
      eCtx.fillStyle = eGrad;
      eCtx.fillRect(0, 0, 512, 256);
      eCtx.fillStyle = "rgba(255,255,255,0.85)";
      eCtx.beginPath(); eCtx.ellipse(200, 60, 100, 45, 0, 0, Math.PI * 2); eCtx.fill();
      eCtx.beginPath(); eCtx.ellipse(380, 80, 80, 35, 0, 0, Math.PI * 2); eCtx.fill();
      const envTex = new CanvasTexture(eCanvas);
      const pmrem = new PMREMGenerator(this.renderer);
      this.scene.environment = pmrem.fromEquirectangular(envTex).texture;
      pmrem.dispose();
      envTex.dispose();

      // 3. Procedural Driver Portrait Maps
      const pSize = 1024;
      const dCanvas = document.createElement("canvas"); dCanvas.width = pSize; dCanvas.height = pSize;
      const dpCanvas = document.createElement("canvas"); dpCanvas.width = pSize; dpCanvas.height = pSize;
      const aCanvas = document.createElement("canvas"); aCanvas.width = pSize; aCanvas.height = pSize;
      const normCanvas = document.createElement("canvas"); normCanvas.width = pSize; normCanvas.height = pSize;

      const dCtx = dCanvas.getContext("2d");
      const dpCtx = dpCanvas.getContext("2d");
      const aCtx = aCanvas.getContext("2d");
      const normCtx = normCanvas.getContext("2d");

      dCtx.clearRect(0, 0, pSize, pSize);
      // Racing suit shoulders
      dCtx.fillStyle = "#111419";
      dCtx.beginPath();
      dCtx.moveTo(220, 1024);
      dCtx.bezierCurveTo(220, 720, 340, 640, 512, 640);
      dCtx.bezierCurveTo(684, 640, 804, 720, 804, 1024);
      dCtx.closePath();
      dCtx.fill();

      // Collar accent
      dCtx.strokeStyle = "#02d2e3"; dCtx.lineWidth = 14;
      dCtx.beginPath();
      dCtx.moveTo(430, 640); dCtx.lineTo(512, 730); dCtx.lineTo(594, 640);
      dCtx.stroke();

      // Italian flag piping on collar
      dCtx.fillStyle = "#009246"; dCtx.fillRect(495, 680, 10, 35);
      dCtx.fillStyle = "#ffffff"; dCtx.fillRect(505, 680, 10, 35);
      dCtx.fillStyle = "#ce2b37"; dCtx.fillRect(515, 680, 10, 35);

      // Neck & head
      dCtx.fillStyle = "#e0b498";
      dCtx.beginPath(); dCtx.ellipse(512, 580, 85, 100, 0, 0, Math.PI * 2); dCtx.fill();
      dCtx.beginPath(); dCtx.ellipse(512, 420, 150, 190, 0, 0, Math.PI * 2); dCtx.fill();

      // Cheeks & shadows
      dCtx.fillStyle = "rgba(190, 130, 105, 0.4)";
      dCtx.beginPath(); dCtx.ellipse(440, 450, 45, 65, 0.2, 0, Math.PI * 2); dCtx.fill();
      dCtx.beginPath(); dCtx.ellipse(584, 450, 45, 65, -0.2, 0, Math.PI * 2); dCtx.fill();

      // Eyes
      dCtx.fillStyle = "#1e2229";
      dCtx.beginPath(); dCtx.ellipse(455, 385, 22, 12, 0, 0, Math.PI * 2); dCtx.fill();
      dCtx.beginPath(); dCtx.ellipse(569, 385, 22, 12, 0, 0, Math.PI * 2); dCtx.fill();

      // Eyebrows
      dCtx.lineWidth = 9; dCtx.strokeStyle = "#4a3525";
      dCtx.beginPath(); dCtx.moveTo(430, 365); dCtx.quadraticCurveTo(460, 355, 485, 370); dCtx.stroke();
      dCtx.beginPath(); dCtx.moveTo(539, 370); dCtx.quadraticCurveTo(564, 355, 594, 365); dCtx.stroke();

      // Mouth
      dCtx.strokeStyle = "rgba(160, 80, 70, 0.7)"; dCtx.lineWidth = 6;
      dCtx.beginPath(); dCtx.moveTo(475, 495); dCtx.quadraticCurveTo(512, 510, 549, 495); dCtx.stroke();

      // Hair
      dCtx.fillStyle = "#3d2a1d";
      dCtx.beginPath();
      dCtx.moveTo(350, 400);
      dCtx.bezierCurveTo(340, 240, 430, 210, 512, 210);
      dCtx.bezierCurveTo(600, 210, 680, 240, 674, 400);
      dCtx.bezierCurveTo(620, 310, 410, 300, 350, 400);
      dCtx.fill();

      // Depth map
      dpCtx.fillStyle = "#000000"; dpCtx.fillRect(0, 0, pSize, pSize);
      const dpGrad = dpCtx.createRadialGradient(512, 420, 20, 512, 450, 380);
      dpGrad.addColorStop(0, "#ffffff");
      dpGrad.addColorStop(0.3, "#c8c8c8");
      dpGrad.addColorStop(0.65, "#707070");
      dpGrad.addColorStop(1, "#000000");
      dpCtx.fillStyle = dpGrad;
      dpCtx.beginPath(); dpCtx.ellipse(512, 520, 260, 360, 0, 0, Math.PI * 2); dpCtx.fill();

      // Alpha map
      aCtx.fillStyle = "#000000"; aCtx.fillRect(0, 0, pSize, pSize);
      aCtx.fillStyle = "#ffffff";
      aCtx.beginPath();
      aCtx.moveTo(220, 1024);
      aCtx.bezierCurveTo(220, 720, 340, 640, 512, 640);
      aCtx.bezierCurveTo(684, 640, 804, 720, 804, 1024);
      aCtx.lineTo(804, 1024); aCtx.lineTo(220, 1024);
      aCtx.fill();
      aCtx.beginPath(); aCtx.ellipse(512, 430, 185, 230, 0, 0, Math.PI * 2); aCtx.fill();

      // Normal map
      const normImg = normCtx.createImageData(pSize, pSize);
      for (let y = 0; y < pSize; y++) {
        for (let x = 0; x < pSize; x++) {
          const dx = (x - 512) / 300;
          const dy = (y - 420) / 300;
          const len = Math.sqrt(dx * dx + dy * dy);
          const nz = Math.max(0.2, 1.0 - Math.min(1.0, len));
          const nx = -dx * 0.8;
          const ny = dy * 0.8;
          const inv = 1.0 / Math.hypot(nx, ny, nz);
          const r = Math.floor((nx * inv * 0.5 + 0.5) * 255);
          const g = Math.floor((ny * inv * 0.5 + 0.5) * 255);
          const b = Math.floor((nz * inv * 0.5 + 0.5) * 255);
          const idx = (y * pSize + x) * 4;
          normImg.data[idx] = r; normImg.data[idx + 1] = g; normImg.data[idx + 2] = b; normImg.data[idx + 3] = 255;
        }
      }
      normCtx.putImageData(normImg, 0, 0);

      const pDiffuse = new CanvasTexture(dCanvas); pDiffuse.colorSpace = SRGBColorSpace;
      const pDepth = new CanvasTexture(dpCanvas);
      const pAlpha = new CanvasTexture(aCanvas);
      const pNormal = new CanvasTexture(normCanvas);

      for (const t of [pDiffuse, pDepth, pAlpha, pNormal]) {
        t.minFilter = LinearMipmapLinearFilter;
        t.generateMipmaps = true;
      }
      headMaps = [pDiffuse, pDepth, pAlpha, pNormal];

      // 4. Procedural 3D Helmet Mesh
      const hGroup = new Group();
      const shellGeo = new SphereGeometry(1.4, 48, 32, 0, Math.PI * 2, 0, Math.PI * 0.76);
      const pAttr = shellGeo.attributes.position;
      for (let i = 0; i < pAttr.count; i++) {
        let x = pAttr.getX(i);
        let y = pAttr.getY(i);
        let z = pAttr.getZ(i);
        z *= 1.18;
        x *= (0.94 + y * 0.04);
        pAttr.setXYZ(i, x, y, z);
      }
      shellGeo.computeVertexNormals();

      const shellMat = new MeshStandardMaterial({
        color: new Color(0xd9b244),
        metalness: 0.9,
        roughness: 0.22,
        envMapIntensity: 1.3,
        side: FrontSide,
        transparent: true,
        depthWrite: false
      });
      const shellMesh = new Mesh(shellGeo, shellMat);
      hGroup.add(shellMesh);

      const visorGeo = new CylinderGeometry(1.39, 1.39, 0.52, 36, 1, true, -Math.PI * 0.36, Math.PI * 0.72);
      visorGeo.rotateY(Math.PI);
      visorGeo.translate(0, -0.06, 0.16);
      const visorMat = new MeshStandardMaterial({
        color: new Color(0x10151c),
        metalness: 0.95,
        roughness: 0.08,
        envMapIntensity: 1.6,
        side: FrontSide,
        transparent: true,
        depthWrite: false
      });
      const visorMesh = new Mesh(visorGeo, visorMat);
      hGroup.add(visorMesh);

      helmetGltf = { scene: hGroup };
    }

    if (this.disposed) return;

    if (env) {
      const pmrem = new PMREMGenerator(this.renderer);
      this.scene.environment = pmrem.fromEquirectangular(env).texture;
      env.dispose();
      pmrem.dispose();
    }

    this.buildHead(headMaps[0], headMaps[1], headMaps[2], headMaps[3]);
    this.buildHelmet(helmetGltf.scene, noise);
    this.buildBackdrop(noise);

    this.reveal = 1;

    for (const texture of [...headMaps, noise, ...this.helmetTextures]) {
      if (texture) this.renderer.initTexture(texture);
    }
    await this.renderer.compileAsync(this.scene, this.camera);
    if (this.disposed) return;
    this.renderer.render(this.scene, this.camera);

    this.ready = true;
    this.onReady?.();
  }
"""

scene_js_final = scene_js_clean[:p_load_start] + procedural_load_code.strip() + "\n  " + scene_js_clean[p_load_end:]

print("Completed HeroScene preparation. Now generating complete index.html...")
