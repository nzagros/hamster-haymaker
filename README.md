![Hamster Haymaker](docs/banner.jpg)

# 🐹🥊 Hamster Haymaker

![Three.js](https://img.shields.io/badge/Three.js-0.170-000000?logo=threedotjs&logoColor=white) ![Claude Sonnet 5.6](https://img.shields.io/badge/Claude-Sonnet%205.6-d97757)

You are **Goldie**. Life has not been fair to you. You come from the very bottom, and boxing is your way out.

You have trained hard, and now you are about to face **Bruno**, the undefeated champion. With a big heart and plenty of courage, you get ready for the fight of your life. One more session in the gym, then the bell rings. 🥊

*A small 3D boxing game that runs in your browser.*

## ▶️ [Play it now](https://nzagros.github.io/hamster-haymaker/)

Works with keyboard and mouse, or with touch buttons on a phone (best in landscape). Turn your sound on. Have fun! 🧀

![Goldie fights Bruno and knocks him down](docs/fight.gif)

![The gym](docs/screenshot.jpg)

## Why this exists

I wanted to find out if **Claude Sonnet 5.6** on **Low** and **Medium** effort can build a 3D game. It can. This repo is the result.

| Question | Answer |
|---|---|
| Time spent | about 3 to 4 hours |
| Claude tokens | about 26 million in total (about 24 million were cache reads, about 360k were output) |
| 3D files used | none, every model is built in code with Three.js |

## Who did what

- 💡 **Idea:** Me
- 🐹 **Hamster model, rigging and animations:** Sonnet 5.6 **Low**
- 🏟️ **Gym, ring, game logic and everything around it:** mostly Sonnet 5.6 **Medium**
- 🎨 **Concept art, posters, cover and the detailed prompt:** Nano Banana 3
- 🎵 **Music:** Treblo AI
- 🔊 **Sound effects:** Sonnet 5.6, generated live in code with the Web Audio API
- 🗣️ **Voices:** Microsoft neural voices through [edge-tts](https://github.com/rany2/edge-tts), pitched and filtered with ffmpeg (Christopher is the announcer, Ana is Goldie, Eric is Bruno). See [make_voices.py](voices/make_voices.py).

## My workflow

**1. Generate the character**

<img src="docs/character.jpg" width="420" alt="Goldie concept art">

**2. Make a perspective sheet**

![Perspective sheet](docs/perspective-sheet.jpg)

**3. Make a material sheet**

![Material sheet](docs/material-sheet.jpg)

**4. Let Nano Banana 3 write a very detailed prompt as a Markdown file:** [docs/model-prompt.md](docs/model-prompt.md)

**5. Hand all of it to Sonnet 5.6 Low.** It built the hamster.

**6. Posters for the gym walls**

![Posters](docs/posters.jpg)

## 💡 What I learned

- **Write detailed prompts.** With Low or Medium effort this matters most. Give measurements, colors, materials and reference images.
- **Say exactly what you wish for.** I explicitly told Sonnet that the hamster needs facial expressions and idle animations: blinking with real eyelids, small eye movements, a sniffing nose, twitching whiskers and ears, visible breathing, looking around, tapping the gloves and a cute grumpy face when punching. The more precisely you describe your wishes, the better the result. Don't be afraid to be ambitious.
- Sonnet 5.6 is good at **fantasy characters** like this hamster. It is also good at modeling **objects and props**.
- For **realistic human characters** I would not recommend it.

## How the game works

**🏋️ Train in the gym.** Hit the punching bag. In TRAIN mode the bag fights back and calls out *Hit, Block, Duck, Dodge*. React in time to earn stars for Power, Stamina, Guard and Reflex. These stars make you stronger against Bruno.

**🥊 Fight Bruno.** Three rounds of 60 seconds. Mix your punches to build combos. Block, duck and dodge, then counter. Heavy hits can stun. If you get knocked down, mash **J K L U** to get up.

**🧀 Collect cheese.** Every win adds one to your cheese counter. Bruno also levels up after you beat him, up to level 5. Progress is saved in your browser.

## Controls

| Key | Action |
|---|---|
| W A S D or arrows | move (in a fight: D forward, A back) |
| Shift | run |
| J or left click | left jab |
| K or right click | right jab |
| L | hook |
| U | uppercut |
| Space | block |
| C | duck |
| Q / E | dodge |
| Enter / Esc | start fight / leave |
| ♪ button | music on or off |

## Run it on your computer

Download the repo and double click `index.html`. You need an internet connection because Three.js loads from a CDN.

## License and credits

- Code: [MIT](LICENSE). Fork it, change it, build your own hamster.
- Images, music and voices are AI generated. The terms of the tools named above apply to them.
- [Three.js](https://threejs.org) (MIT) and the Oswald font ([OFL](ui/OFL.txt)).
