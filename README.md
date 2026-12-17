# One Image: A Friendly Robot Trying to Bake Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/z1ef/robot-bakes-bread-one-image/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/z1ef/robot-bakes-bread-one-image/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

This repository holds my entry for the make.fun one-image contest named in the title above.

The picture shows a small, earnest kitchen robot dusted with flour, proudly presenting a comically lopsided sourdough loaf. It is built around one clear joke — the proud little baker and its wonky loaf — so the scene reads instantly and stays family-friendly.

## How the entry runs

- `main.py` is the entrypoint (Python 3, standard library only, no network access).
- It reads the shipped picture, `entry_image.jpg` (a 1024×1024 JPEG), checks that it is a complete JPEG, and copies its bytes unchanged to `entry.png` inside the output directory.
- The output directory comes from the `MAKEFUN_OUTPUT_DIR` environment variable when set, and otherwise defaults to `/output`. The program creates that directory if needed and writes byte-identical output on every run.

## Running it locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/smoke-robot python3 main.py
# writes /tmp/smoke-robot/entry.png
```

The contest gate accepts a complete PNG or JPEG of at most 1 MiB at 1024×1024 pixels; the shipped image sits within those limits.
