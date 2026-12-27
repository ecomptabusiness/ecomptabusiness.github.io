"""Voix off des vidéos explication (edge-tts, voix Microsoft).
Darija/arabe -> voix marocaine ar-MA-JamalNeural ; morceaux en français (lettres latines) -> fr-FR-HenriNeural.
Chaque étape peut avoir "voix" (texte lu) ; sinon on lit "texte" sans les balises.
Nécessite : pip install --break-system-packages edge-tts, et l'accès réseau à speech.platform.bing.com.
Usage direct (test) : python3 voix.py "نص بالدارجة مع des mots français" sortie.wav"""
import asyncio, os, re, subprocess, sys, tempfile
AR = os.environ.get('VOIX_AR', 'ar-MA-JamalNeural')
FR = os.environ.get('VOIX_FR', 'fr-FR-HenriNeural')
RATE = os.environ.get('VOIX_DEBIT', '+16%')
LAT = re.compile(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ0-9'’\-\.]*")

def nettoie(t):
    t = re.sub(r'<br\s*/?>', ' ', t); t = re.sub(r'<[^>]+>', '', t)
    t = t.replace('×', ' fois ').replace('≥', ' supérieur ou égal à ').replace('−', ' moins ').replace('=', ' égal ')
    return re.sub(r'\s+', ' ', t).strip()

def morceaux(t):
    """Découpe en runs arabe / français. Un nombre colle au run latin voisin (ex. '100 000 DH HT')."""
    toks = re.findall(r"\S+", t); runs = []
    def lang(w):
        if LAT.search(w) and not re.search(r'[\u0621-\u064A]', w): return 'fr'
        if re.search(r'[\u0621-\u064A]', w): return 'ar'
        return None  # chiffres / ponctuation
    cur, buf, pend = None, [], []
    for w in toks:
        l = lang(w)
        if l is None: pend.append(w); continue
        if cur is None: cur = l
        if l == cur: buf += pend + [w]; pend = []
        else:
            # chiffres en attente : avec le français s'il y en a d'un côté
            if l == 'fr': runs.append((cur, ' '.join(buf))); buf = pend + [w]
            else: buf += pend; runs.append((cur, ' '.join(buf))); buf = [w]
            pend = []; cur = l
    buf += pend
    if buf: runs.append((cur or 'ar', ' '.join(buf)))
    return [(l, s) for l, s in runs if s.strip()]

async def _tts(text, voice, path):
    import edge_tts
    kw = {'proxy': os.environ.get('HTTPS_PROXY')} if os.environ.get('HTTPS_PROXY') else {}
    await edge_tts.Communicate(text, voice, rate=RATE, **kw).save(path)

def dure(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).strip())

def _segment(texte, voix, mp3):
    """Un bloc de voix : 4 essais, silences coupés, niveau sonore égalisé entre les deux voix."""
    import time, numpy as np, soundfile as sf
    for essai in range(4):
        try: asyncio.run(_tts(texte, voix, mp3)); break
        except Exception:
            if essai == 3: raise
            time.sleep(2 * (essai + 1))
    wav = mp3[:-4] + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-ac', '1', '-ar', '44100', wav], check=True)
    x, sr = sf.read(wav); on = np.where(np.abs(x) > 0.012)[0]
    if len(on): x = x[max(0, on[0] - int(.02 * sr)): on[-1] + int(.05 * sr)]
    actif = x[np.abs(x) > 0.02]
    if len(actif): x = x * (0.12 / np.sqrt((actif ** 2).mean()))
    return np.clip(x, -1, 1), sr

def synth(text, out_wav):
    """Écrit out_wav (mono 44,1 kHz) et renvoie sa durée en secondes. VOIX_UNIQUE=nom : une seule voix pour tout."""
    import numpy as np, soundfile as sf
    d = tempfile.mkdtemp(); t = nettoie(text); unique = os.environ.get('VOIX_UNIQUE')
    blocs = [(unique, t)] if unique else [(AR if l == 'ar' else FR, s) for l, s in morceaux(t)]
    out = []; sr = 44100
    for k, (v, s) in enumerate(blocs):
        x, sr = _segment(s, v, os.path.join(d, f'{k}.mp3')); out.append(x)
        if k < len(blocs) - 1: out.append(np.zeros(int((.28 if re.search(r'[.؟?!،,:]\s*$', s) else .07) * sr)))
    x = np.concatenate(out); sf.write(out_wav, x, sr)
    return len(x) / sr

if __name__ == '__main__':
    print(morceaux(nettoie(sys.argv[1]))); print(round(synth(sys.argv[1], sys.argv[2]), 2), 's')
