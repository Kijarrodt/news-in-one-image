[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Kijarrodt/news-in-one-image/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Kijarrodt/news-in-one-image/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# Today's News in One Image — Sunday 6 December 2026

Entry for the make.fun bounty [Today's News in One Image](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1): a single newspaper-style page summing up the world news of Sunday 6 December 2026 (UTC), with one lead story plus smaller stories, each naming its source and its date.

## The image

`entry.png` — one 1024×1024 PNG page (360,881 bytes, well under the 1 MiB cap), laid out like a front page: a big lead story with a full-colour illustration, four smaller stories with their own illustrations, and an "Also today" strip — every story dated 6 December 2026 and credited to its news source. All facts were verified against same-day reporting; see [RESEARCH.md](RESEARCH.md) for the sources behind each story.

## How it works

The grading sandbox runs `main.py` with only the Python standard library — no Pillow, no network — so the page is pre-rendered and bundled as `entry.png`. The program itself is deliberately tiny and stdlib-only (`os`, `shutil`, `struct`, `sys`):

1. It reads `entry.png` from the same directory as `main.py`.
2. It checks the 8-byte PNG signature and parses the IHDR chunk with `struct` to verify the image is at most 1024×1024 pixels, and checks the file size against the 1,048,576-byte cap.
3. It copies the image to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) with mode `0644` and prints a confirmation.

Anything invalid — a missing file, a bad signature, oversized dimensions or file — fails loudly with a non-zero exit instead of writing a bad file.

`build_page.py` is the local build script that drew the page (Pillow + the AI-generated lead illustration in `assets/hero-fort-hood-dawn.png`); it is kept for reproducibility and is not needed at grade time.

## Run it

```sh
python3 main.py
# wrote /output/entry.png (1024x1024) 360881 bytes
```

## Referral

Made with [make.fun](https://make.fun/r/avkd674h) — referral code `avkd674h`.

## License

MIT — see [LICENSE](LICENSE).
