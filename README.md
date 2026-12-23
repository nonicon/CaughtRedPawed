# Caught Red-Pawed

[![make.fun competition](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/nonicon/CaughtRedPawed/rank.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/nonicon/CaughtRedPawed/reward.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

One funny picture for the make.fun contest "Caught Red-Pawed: The Guilty Dog
Christmas Picture Contest": a golden retriever caught red-handed beside a
wrecked Christmas dinner, trying its best to look innocent.

## The picture

The dog sits upright at the wrecked table, frozen mid-crime and staring at
the camera with huge pleading eyes and a tight guilty grimace. Every prop
tells the story at a glance:

- Both front paws are bright red with cranberry sauce - literally red-pawed.
- The stripped turkey carcass sits on its head like a ridiculous crown, with
  a single Brussels sprout stuck to its forehead.
- A string of sausages hangs around its neck like a scarf, and gravy is
  smeared across its muzzle and chest.
- The table is total chaos: toppled glasses and candlesticks, a spilled
  gravy boat, smashed Christmas pudding, and scattered roast potatoes.
- A spotless cat on the next chair points one paw accusingly at the dog.
- A place card in front of the dog reads "INNOCENT".

## How it runs

`main.py` is standard-library only. It verifies the shipped `picture.png`
(PNG signature, dimensions, and the 1 MiB size limit), clears the contents
of the output directory, and copies the picture to `/output/entry.png`
(or `$OUTPUT_DIR/entry.png` when that variable is set).

```sh
python3 main.py
```

## License

MIT - see [LICENSE](LICENSE).
