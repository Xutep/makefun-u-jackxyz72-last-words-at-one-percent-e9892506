# Last Words at One Percent

Entry for [make.fun bounty `u-jackxyz72-last-words-at-one-percent-e9892506`](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506).

`main.py` (Python 3.13, standard library only, deterministic) writes one
line — the last words of a phone battery at 1% before the screen goes
black — to `/output/entry.txt`:

> One percent. I held your alarm, your maps, and your 3 a.m. doomscroll together — and you still didn't plug me in. Tell the charger... I forgive you.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
