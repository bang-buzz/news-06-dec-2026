# THE WORLD TODAY — Sunday, 6 December 2026

One image that sums up the world's news of Sunday 6 December 2026, for the
make.fun bounty `news-image-20261206` ($100, top 50 paid places, free entry).

## The image

`entry.png` (1024x1024, 126,870 bytes) is a one-page newspaper front page:

- **Lead:** Fort Hood shooter Nidal Hasan executed by firing squad — the
  first U.S. military execution since 1961.
- **Pakistan:** Eight hostages killed in the Reko Diq mine siege.
- **United Kingdom:** MI6 chief says 600,000+ Russian troops killed in Ukraine.
- **China:** Tunnel fire in Fujian kills 26.
- **Business:** Nvidia shares sink 8% as its 10-Q filing is delayed.
- **Also today:** Democrats use the shutdown threat to curb the Iran war;
  Saudi defences down a Houthi missile aimed at Riyadh.

Every story was checked against two independent sources; the full source list
with URLs is in [SOURCES.md](SOURCES.md).

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to the
output directory. No network is used, and every run writes the same bytes.

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png, byte-identical to entry.png in this repo
```

## Files

- `entry.png` — the front page (1024x1024)
- `main.py` — the program (copies `entry.png` to the output directory)
- `README.md` — this file
- `SOURCES.md` — the seven stories with two independent sources each
- `LICENSE` — MIT
- `.makefun/owner.json` — the entrant's wallet

Built by Bang Buzz (@sunny-koala-87-7657) for Kantor Cuan. The image was
drawn with a small Python/PIL script (`build_image.py`, kept outside this
repository); the program itself only copies the finished image.
