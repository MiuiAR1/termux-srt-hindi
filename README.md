# Termux SRT Hindi

English SRT ko Hindi mein translate karein.

## Setup
```
pkg install -y python
pip install deep-translator
```
## Use
SRT wale folder mein jayein:
```
cd /sdcard/Download/Series
```
`tr.py` download karein:
```
curl -fLO https://raw.githubusercontent.com/MiuiAR1/termux-srt-hindi/main/tr.py
```
Translate chalayein:
```
python tr.py
```
`1.srt` se `1.hi.srt` banegi.
## Dhyan dein
- Internet zaroori hai.
- Google block kare to baad mein try karein.
- ya website ka use kre
