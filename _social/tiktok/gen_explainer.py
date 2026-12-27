"""Vidéos TikTok « explication pas à pas » pour @excel.pro.max (1080x1920, 60-100 s, musique douce).
Format inspiré des vidéos éducatives : barre du haut (étape n/N + minuteur), titre, icône, liste qui se construit,
sous-titre « karaoké » mot par mot avec barre de progression. Pas de voix off.
Usage : python3 gen_explainer.py contenu.json dossier_sortie [--stills] [--voix]
--voix : voix off darija + français (voix.py, edge-tts) ; durée de chaque étape = durée de la voix + 1,3 s, musique à 10 %.
--audio voix.mp3 --mots mots.json : voix ElevenLabs (VOIX RETENUE : Houssam, NMWQDQipWXm8HlCLKapi, eleven_v4) ; sous-titre = champ "voix", calé au mot près.
Champ optionnel par étape : "voix" = texte à lire s'il doit différer du sous-titre (ex. chiffres écrits en toutes lettres).
contenu.json = liste de vidéos :
 {"id": "2027-01-03_tk", "steps": [
   {"label": "السؤال", "titre": "RAS TVA شنو هي؟", "sous": "sous-titre court (optionnel)", "icone": "❓", "ton": "v|k|r",
    "items": ["✓ texte court|emoji", "✗ texte court|emoji"],   # 0 à 3 lignes, ≤ 22 caractères
    "texte": "sous-titre lu par le spectateur (2-3 lignes, <b>mot</b> surligné, <span class='f'>20 000 × 75%</span>)",
    "duree": 7.0 (optionnel, sinon calculée)}, ...]}
Règles d'écriture : darija en écriture arabe, termes techniques en français ; chiffres et calculs dans <span class='f'>…</span> ;
pas de point juste après un mot latin. 10 à 13 étapes : accroche, explication, chiffres, exemple calculé, conclusion « تابع الصفحة ».
--stills : une image de contrôle par étape (<id>_eNN.jpg), sans vidéo."""
import asyncio, sys, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
async def one(b, p, out, stills):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto('file://' + HERE + '/explainer.html'); await pg.evaluate('document.fonts.ready')
    T = await pg.evaluate('p=>setup(p)', p); await pg.wait_for_timeout(200)
    # premier affichage à blanc : charge les polices avant de mesurer la mise en page
    await pg.evaluate('render(0)'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200); await pg.evaluate('cur=-1')
    base = os.path.join(out, p['id']); dur = T['dur']
    starts = [0] + T['hits']
    if stills:
        for k, s in enumerate(starts):
            e = (starts[k+1] if k+1 < len(starts) else dur)
            await pg.evaluate(f'render({e-0.05})'); await pg.screenshot(path=f'{base}_e{k+1:02d}.jpg', type='jpeg', quality=80)
        await pg.close(); print('durée', round(dur, 1), 's'); return
    tmp = base + '_tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(int(dur * 30)):
        await pg.evaluate(f'render({f/30})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=88))
    ff.stdin.close(); ff.wait(); await pg.close()
    subprocess.run(['python3', os.path.join(HERE, 'music.py'), str(dur), ','.join(str(round(h, 2)) for h in T['hits'])], cwd=out, check=True)
    mus = os.path.join(out, 'music.wav'); aud = mus
    if p.get('_audio'):
        import numpy as np, soundfile as sf
        m, sr = sf.read(mus); x, _ = sf.read(p['_audio']); v = np.zeros(len(m)); a = int(LEAD * sr); b = min(len(v), a + len(x)); v[a:b] = x[:b-a]
        mix = m * 0.10 + (v / max(1e-6, np.abs(v).max()) * 0.9)[:, None]
        aud = os.path.join(out, 'mix.wav'); sf.write(aud, np.clip(mix, -1, 1).astype(np.float32), sr)
    elif p.get('_voix'):
        import numpy as np, soundfile as sf
        m, sr = sf.read(mus); v = np.zeros(len(m)); starts = [0] + T['hits']
        for k, w in enumerate(p['_voix']):
            x, _ = sf.read(w); a = int((starts[k] + 0.5) * sr); b = min(len(v), a + len(x)); v[a:b] += x[:b-a]
        mix = m * 0.10 + (v / max(1e-6, np.abs(v).max()) * 0.9)[:, None]
        aud = os.path.join(out, 'mix.wav'); sf.write(aud, np.clip(mix, -1, 1).astype(np.float32), sr)
    vol = '1.0' if p.get('_voix') or p.get('_audio') else '0.18'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', aud, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'volume=' + vol, '-c:a', 'aac', '-b:a', '160k', '-shortest', base + '.mp4'], check=True)
    os.remove(tmp); os.remove(mus)
    if aud != mus: os.remove(aud)
LEAD = 0.5
def prepare_audio(p, audio, mots, out):
    """Audio ElevenLabs d'un seul bloc + liste words [{text,start,end}] : cale étapes et sous-titres sur la voix.
    Le texte envoyé à ElevenLabs = les champs "voix" des étapes, séparés par une ligne vide."""
    W = json.load(open(mots)); W = [w for w in W if w.get('type', 'word') == 'word']; i = 0; G = []
    for s in p['steps']:
        n = len(s['voix'].split()); g = W[i:i+n]; i += n
        assert [x['text'] for x in g] == s['voix'].split(), ('mots décalés', s['label'], [x['text'] for x in g]); G.append(g)
    assert i == len(W), ('mots en trop', len(W) - i)
    wav = os.path.join(out, 'voix_v00.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', audio, '-ac', '1', '-ar', '44100', wav], check=True)
    t0 = [0.0] + [max(G[k-1][-1]['end'], G[k][0]['start'] - 0.3) + LEAD for k in range(1, len(G))]; t0.append(G[-1][-1]['end'] + LEAD + 1.6)
    for k, s in enumerate(p['steps']):
        s['duree'] = t0[k+1] - t0[k]; s['texte'] = s['voix']
        s['mots'] = [round(w['start'] + LEAD - t0[k], 3) for w in G[k]]; s['fin'] = G[k][-1]['end'] + LEAD - t0[k]
    p['_audio'] = wav; print('voix ElevenLabs', round(t0[-1], 1), 's')
def prepare_voix(data, out):
    sys.path.insert(0, HERE); import voix
    for p in data:
        p['_voix'] = []
        for k, s in enumerate(p['steps']):
            w = os.path.join(out, f"{p['id']}_v{k+1:02d}.wav"); d = voix.synth(s.get('voix') or s['texte'], w)
            s['duree'] = round(d + 1.3, 2); p['_voix'].append(w)
        print('voix', p['id'], round(sum(s['duree'] for s in p['steps']), 1), 's')
async def main(data):
    from playwright.async_api import async_playwright
    out = sys.argv[2]; stills = '--stills' in sys.argv
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for p in data: await one(b, p, out, stills); print('ok', p['id'])
        await b.close()
data = json.load(open(sys.argv[1])); os.makedirs(sys.argv[2], exist_ok=True)
if '--audio' in sys.argv: prepare_audio(data[0], sys.argv[sys.argv.index('--audio') + 1], sys.argv[sys.argv.index('--mots') + 1], sys.argv[2])
elif '--voix' in sys.argv: prepare_voix(data, sys.argv[2])
asyncio.run(main(data))
