import glob, os, re, time
from deep_translator import GoogleTranslator

tr = GoogleTranslator(source="en", target="hi")


def send(text):
    for wait in (30, 60, 120):
        try:
            time.sleep(2)
            return tr.translate(text)
        except Exception:
            print("Ruk rahe hain", wait, "sec")
            time.sleep(wait)
    raise SystemExit("Abhi block hai, baad mein chalao")


for f in sorted(glob.glob("*.srt")):
    new = f[:-4] + ".hi.srt"
    if f.endswith(".hi.srt") or os.path.exists(new):
        continue
    print("Shuru:", f)
    text = open(f, encoding="utf-8-sig").read().strip()
    blocks = [b.splitlines() for b in re.split(r"\n\s*\n", text)]
    blocks = [b for b in blocks if len(b) >= 3]
    lines = [re.sub(r"<[^>]+>|\{[^}]+\}", "", " ".join(b[2:])).strip() or "..." for b in blocks]
    done = []
    for i in range(0, len(lines), 30):
        part = lines[i:i+30]
        res = (send("\n".join(part)) or "").split("\n")
        if len(res) != len(part):
            res = [send(x) or x for x in part]
        done += res
        print(len(done), "/", len(lines))
    with open(new, "w", encoding="utf-8") as g:
        for b, h in zip(blocks, done):
            g.write(b[0] + "\n" + b[1] + "\n" + h + "\n\n")
    print("Ho gaya:", new)
