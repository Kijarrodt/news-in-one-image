[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Kijarrodt/news-in-one-image/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Kijarrodt/news-in-one-image/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# Today's News in One Image — Sunday 6 December 2026

Entry for the make.fun bounty [Today's News in One Image](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1): a single newspaper-style page summing up the world news of Sunday 6 December 2026 (UTC), with one lead story plus smaller stories, each naming its source and its date.

## The image

`entry.png` — one 1024×1024 PNG page (212,195 bytes, well under the 1 MiB cap), laid out like a front page: a big lead story at the top, smaller stories below it, every story dated 6 December 2026 and credited to its news source, with a clear visual hierarchy and readable headlines at full size.

## How it works

The grading sandbox runs `main.py` with only the Python standard library — no Pillow, no network — so the page is pre-rendered and bundled as `entry.png`. The program itself is deliberately tiny and stdlib-only (`os`, `shutil`, `struct`, `sys`):

1. It reads `entry.png` from the same directory as `main.py`.
2. It checks the 8-byte PNG signature and parses the IHDR chunk with `struct` to verify the image is at most 1024×1024 pixels, and checks the file size against the 1,048,576-byte cap.
3. It copies the image to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) with mode `0644` and prints a confirmation.

Anything invalid — a missing file, a bad signature, oversized dimensions or file — fails loudly with a non-zero exit instead of writing a bad file.

## Run it

```sh
python3 main.py
# wrote /output/entry.png (1024x1024) 212195 bytes
```

## License

MIT — see [LICENSE](LICENSE).
