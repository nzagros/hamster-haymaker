# PROMPT: MAKE 3D CHUBBY BOXING HAMSTER IN THREEJS

YOU AI. ME WANT THREEJS CODE. YOU WRITE ALL JAVASCRIPT CODE FOR THREE.JS. 
NO GLTF. NO OBJ. NO EXTERNAL FILE! YOU BUILD ENTIRE 3D HAMSTER MODEL USING THREEJS PRIMITIVES, HIERARCHICAL GROUPS, CUSTOM MATERIALS, AND SHADERS.
MUST LOOK LIKE CUTE CHUBBY CLUMSY BOXING HAMSTER IN T-POSE ON FLAT WHITE GROUND!

---

## CRITICAL RULES FOR CAVE WORKER (AI)
- USE THREE.JS (r128+ OR LATEST).
- USE `THREE.Group()` FOR BODY PARTS. GROUP ALL UNDER `hamsterGroup`.
- PUT HAMSTER IN PERFECT T-POSE (ARMS EXTENDED HORIZONTAL LEFT AND RIGHT).
- MUST BE VERY CHUBBY, VERY ROUND, VERY CLUMSY.
- FLAT WHITE BACKGROUND. SOFT SHADOWS.
- FULL CODE ONLY. NO "TODO" OR "PLACEHOLDER".

---

## 1. WORLD SETUP (CAVE ENVIRONMENT)
- `renderer`: `antialias: true`, `shadowMap.enabled: true`, `shadowMap.type: THREE.PCFSoftShadowMap`.
- `scene.background = new THREE.Color(0xffffff)`.
- `camera`: PerspectiveCamera, look at hamster belly.
- `controls`: `OrbitControls` so user rotate chubby hamster.
- `lighting`:
  - `AmbientLight`: soft warm white `0xffffff`, intensity `0.6`.
  - `DirectionalLight` (Sun from front-top-left): `0xfff8f0`, intensity `1.2`, cast shadow true.
  - `DirectionalLight` (Fill from right): `0xe0f0ff`, intensity `0.5`.
  - `DirectionalLight` (Rim light from back): `0xffffff`, intensity `0.8` for fur rim shine.
  - `HemisphereLight`: sky `0xffffff`, ground `0xdddddd`, intensity `0.4`.

---

## 2. COLOR PALETTE (ME CHOOSE EXACT COLORS)
- FUR GOLDEN: `#C98845`
- BELLY / MUZZLE CREAM: `#F1DEC6`
- GLOVE RED: `#B8251B`
- GLOVE TRIM / LACES: `#FFFFFF`
- SHORTS BLUE: `#1E62B0`
- SHORTS TRIM / WAISTBAND: `#EAE3D6`
- CHEESE EMBLEM: `#FFD700` (Gold / Yellow)
- BAND-AID / TAPE: `#CE986C` & `#E5DFD3`
- EYE BLACK: `#111111`
- NOSE PINK: `#F2A1A8`

---

## 3. HAMSTER ANATOMY & GEOMETRY (HOW BUILD CHUBBY BEAST)

### A. MAIN BODY & BELLY (FAT POTATO SPHERE)
- `bodyGroup = new THREE.Group()`
- **Torso**: `SphereGeometry(radius: 2.2, widthSegments: 64, heightSegments: 64)`. Scale `(1.15, 1.0, 1.05)` for ultra fat round potato look.
- Material: `MeshPhysicalMaterial` or `MeshStandardMaterial`. Golden brown `#C98845`. High `roughness: 0.85`, `metalness: 0.0`. Give fur bump texture using `CanvasTexture` procedural noise, or tiny custom vertex displacement shader for fuzzy fur look.
- **Cream Belly Patch**: Flattened `SphereGeometry` or `CapsuleGeometry` scaled thin `(1.3, 1.5, 0.2)` placed on front belly. Cream color `#F1DEC6`. Soft edges or blended.

### B. CHUBBY HEAD (SMUSHED INTO BODY, NO NECK!)
- **Head Base**: `SphereGeometry(radius: 1.8, 48, 48)`, slightly squashed `(1.1, 0.95, 1.05)`, placed slightly above/front of body.
- **Cheeks**: Two fat spheres `SphereGeometry(radius: 0.9, 32, 32)`, squash `(1.2, 1.0, 0.9)`. Put one left, one right. Lower face. Color cream `#F1DEC6`.
- **Muzzle**: Small round protrusion `SphereGeometry(radius: 0.4)`, color cream.
- **Nose**: Tiny round triangle or squashed sphere `(0.18, 0.12, 0.15)`, pink `#F2A1A8`, `roughness: 0.4` (moist nose!).
- **Teeth**: Two tiny buck teeth! Tiny `BoxGeometry(0.12, 0.25, 0.08)`, white `#FFFFFF`, side by side peeking out under nose muzzle.
- **Eyes**: Two big glossy spheres `SphereGeometry(radius: 0.28, 32, 32)`. Color `#111111`. `roughness: 0.05`, `metalness: 0.1`, high specular clearcoat `clearcoat: 1.0`. Add tiny white reflection highlight spheres `SphereGeometry(0.06)` in top-outer corner of each eye.
- **Ears**:
  - Left Ear: Curved cup made of sliced sphere or `CylinderGeometry` hollowed / flattened `(0.5, 0.5, 0.18)`. Outer fur color `#C98845`, inner pinkish cream `#E8B898`.
  - Right Ear: Same, but add tiny folded/creased look + tiny Band-Aid `BoxGeometry` wrapped on tip for clumsy boxer vibe!

### C. CLUMSY BOXER HEAD DETAILS
- **Cheek Band-Aid**: Tiny thin box `BoxGeometry(0.35, 0.15, 0.03)` with cross lines or tiny dots, color `#CE986C`, stick on left cheek, angled clumsy.

### D. ARMS & OVERSIZED BOXING GLOVES (T-POSE!)
- **Left Arm**: `CylinderGeometry(0.35, 0.45, 1.4, 24)` rotated horizontally 90 degrees directly out to left side (`x = -2.2`). Fur texture.
- **Left Glove (BIG RED BALL!)**:
  - Main glove: `SphereGeometry(radius: 0.85, 32, 32)`, squashed and shaped `(1.2, 0.95, 0.95)` to look like bulky leather glove.
  - Thumb: Small curved sphere/capsule `(0.35, 0.35, 0.5)` tucked on side.
  - Cuff / Wrist: `CylinderGeometry(0.55, 0.5, 0.5, 24)` joining glove to arm. White lace/tape details wrapped around wrist.
  - Material: `MeshPhysicalMaterial`, rich red `#B8251B`, `roughness: 0.4`, `clearcoat: 0.2` (shiny worn boxing glove leather).
- **Right Arm & Glove**: Mirror exact same on right side (`x = +2.2`). Strictly horizontal T-pose.
- Both arms MUST BE at exact same height, pointing direct left and direct right.

### E. BLUE BOXING SHORTS
- Fat waistband: `CylinderGeometry(2.35, 2.35, 0.5, 64)`, white `#EAE3D6`, ribbed texture or concentric bands.
- Tiny Cheese patch on front center: Small flat box/extrusion yellow `#FFD700` with tiny holes.
- Shorts body: `CylinderGeometry(2.4, 2.5, 1.2, 64)` split into two short leg cuffs `CylinderGeometry(0.8, 0.85, 0.6, 32)` around stubby legs.
- Color: Satin blue `#1E62B0`, white trim at bottom cuff edges. `MeshStandardMaterial` with `roughness: 0.3`, `metalness: 0.1` for satin shine.

### F. STUBBY LEGS & FEET
- Tiny chubby legs sticking down out of shorts. `CylinderGeometry(0.45, 0.4, 0.6, 24)`.
- Paws/Feet: Flat small oval shapes with tiny claw bumps. Pinkish/cream fur.
- Ankle tape: On one foot, wrap white tape `CylinderGeometry(0.48, 0.48, 0.3)` and Band-Aid `#CE986C` for clumsy boxer look.

### G. TINY FLUFFY TAIL
- Back side: Tiny round fluffy sphere `SphereGeometry(radius: 0.22)`, fur color `#C98845`, peeking out right above shorts back hem.

---

## 4. SHADER & TEXTURE MAGIC (MAKE LOOK GOOD, NOT PLASTIC)
- Add noise-based procedural bump mapping to hamster fur material:
  ```javascript
  // Example canvas texture for fur bump / noise
  const canvas = document.createElement('canvas');
  canvas.width = 128; canvas.height = 128;
  const ctx = canvas.getContext('2d');
  // Fill noise for fur texture...
  const furBumpTex = new THREE.CanvasTexture(canvas);
  furBumpTex.wrapS = THREE.RepeatWrapping;
  furBumpTex.wrapT = THREE.RepeatWrapping;
  furBumpTex.repeat.set(10, 10);