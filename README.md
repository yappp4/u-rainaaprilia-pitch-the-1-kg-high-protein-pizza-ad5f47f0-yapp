# Pitch the 1 kg High-Protein Pizza

[![status](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/yappp4/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0-yapp/rank.svg)](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/yappp4/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0-yapp/reward.svg)](https://make.fun/c/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

One kilo of pizza, 120 grams of protein — and it still eats like
pizza. The pitch names every ingredient and amount that carries the
whole kilo to a genuinely high protein count: a Greek yogurt and
self-raising flour base, passata, reduced-fat mozzarella, shredded
chicken breast and spinach — all shop-bought, twenty minutes in an
ordinary home oven, no protein powder and no weird flour.

## The pitch

> One kilo of pizza, 120 grams of protein — and it eats like pizza. The base is 200 g Greek yogurt kneaded with 200 g self-raising flour, rolled thin and brushed with olive oil so it bakes crisp, not soggy. On top: 150 g passata, 120 g reduced-fat mozzarella that melts and browns, 180 g shredded chicken breast and spinach. Twenty minutes in a home oven at 240°C and the whole tray comes out golden, cheesy and filling — a kilo you can eat in one sitting and still hit your protein target. No protein powder, no weird flour, nothing you cannot buy at the supermarket. Bake it tonight.


## How it works

`main.py` writes the pitch to `/output/entry.txt` — a single text,
583 characters, UTF-8, file mode `0644`. It resolves its paths from
`__file__`, never from the working directory, so it runs the same way
wherever the grader mounts the repo.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
