# Erzeugt voices.js: Ansager, Goldie und Bruno als eingebettete MP3-Daten.
# Aufruf: uv run --no-cache --with edge-tts python voices/make_voices.py
import asyncio, base64, pathlib, subprocess, tempfile
import edge_tts

def pitch(factor, tempo=1.0):
    # Tonhöhe samt Klangfarbe verschieben, Sprechtempo danach ausgleichen
    return f"aresample=24000,asetrate={int(24000*factor)},aresample=24000,atempo={tempo/factor:.4f}"

SPEAKERS = {
    # Ansager: tiefe Männerstimme mit etwas Hallenecho
    'ann': ('en-US-ChristopherNeural', '-6%', pitch(.86, .96) + ",bass=g=5,aecho=0.8:0.7:60|110:0.22|0.12,loudnorm=I=-15"),
    # Goldie: hochgepitcht wie ein Streifenhörnchen
    'goldie': ('en-US-AnaNeural', '+0%', pitch(1.38, 1.12) + ",loudnorm=I=-15"),
    # Bruno: tief und rau
    'bruno': ('en-US-EricNeural', '-10%', pitch(.74, .9) + ",bass=g=6,acrusher=bits=10:mix=0.25,loudnorm=I=-15"),
}
LINES = {
    'round1': ('ann', 'Round one!'), 'round2': ('ann', 'Round two!'), 'round3': ('ann', 'Final round!'),
    'fight': ('ann', 'Fight!'), 'ko': ('ann', 'Knock out!'), 'tko': ('ann', 'Technical knock out!'), 'time': ('ann', "Time!"),
    'down': ('ann', "Down he goes!"), 'back': ('ann', "He is back on his feet!"),
    **{f'n{i}': ('ann', w + '!') for i, w in enumerate(['One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten'], 1)},
    'trainstart': ('ann', 'Training time!'), 'traindone': ('ann', 'Good work!'),
    'cmd_hit': ('ann', 'Hit!'), 'cmd_block': ('ann', 'Block!'), 'cmd_duck': ('ann', 'Duck!'), 'cmd_dodge': ('ann', 'Dodge!'),
    'winGoldie': ('ann', 'The winner is... Goldie!'), 'winBruno': ('ann', 'The winner is... Bruno!'),
    'goldieWin1': ('goldie', 'Yeah! Nobody out-squeaks the champ!'),
    'goldieWin2': ('goldie', 'Tiny paws, big punch!'),
    'goldieWin3': ('goldie', 'Cheese for everyone, I am the champion!'),
    'goldiePain1': ('goldie', 'Ouch!'),
    'goldiePain2': ('goldie', 'Ugh!'),
    'goldiePain3': ('goldie', 'Owie!'),
    'goldieDizzy1': ('goldie', 'Why are there three of you?'),
    'goldieDizzy2': ('goldie', 'So many sunflower seeds...'),
    'goldieDizzy3': ('goldie', 'The ring is spinning!'),
    'goldieUp': ('goldie', 'Is that all you got?'),
    'brunoWin1': ('bruno', 'Go back to your wheel, little fuzzball.'),
    'brunoWin2': ('bruno', 'Bruno crushes. Bruno always crushes.'),
    'brunoWin3': ('bruno', 'Nap time, pipsqueak.'),
    'brunoPain1': ('bruno', 'Ugh!'),
    'brunoPain2': ('bruno', 'Ohh!'),
    'brunoPain3': ('bruno', 'Argh!'),
    'brunoDizzy1': ('bruno', 'Who turned off the lights?'),
    'brunoDizzy2': ('bruno', 'I am not dizzy. The floor is.'),
    'brunoDizzy3': ('bruno', 'Which one of you do I hit?'),
    'brunoUp': ('bruno', 'You will pay for that.'),
}

async def main():
    out = pathlib.Path(__file__).with_name('voices.js'); parts = []
    with tempfile.TemporaryDirectory() as tmp:
        for key, (who, text) in LINES.items():
            voice, rate, fx = SPEAKERS[who]
            raw, done = f'{tmp}/{key}.raw.mp3', f'{tmp}/{key}.mp3'
            await edge_tts.Communicate(text, voice, rate=rate).save(raw)
            trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'{trim},{fx}', '-ac', '1', '-ar', '24000', '-b:a', '48k', done], check=True)
            parts.append(f"{key}:'{base64.b64encode(pathlib.Path(done).read_bytes()).decode()}'")
    out.write_text('// Sprachzeilen (Microsoft-Neural-Stimmen über edge-tts, mit ffmpeg verfremdet)\nwindow.VOICES={' + ',\n'.join(parts) + '};\n', encoding='utf-8')
    print(len(parts), out.stat().st_size)

asyncio.run(main())
