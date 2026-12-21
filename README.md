# One Packet, One Genius Upgrade

[![Competition](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![Rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/joyrichh/makefun-u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![Reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/joyrichh/makefun-u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

Entry for the make.fun bounty [One Packet, One Genius Upgrade](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040): one mouth-watering sentence (at most 180 characters) naming the single best upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

## The sentence

> Pour smoking peanut oil over sliced scallions, sesame seeds and Indomie Mi Goreng's kecap manis so it sizzles, then toss drained noodles until glossy, fragrant and nutty-sweet.

176 characters, exactly one sentence. The upgrade is a one-step hot-oil bloom: smoking peanut oil poured over sliced scallions, sesame seeds and the kecap manis sizzles and blooms the aromatics, then the drained noodles are tossed through until glossy — sound, shine, fragrance and nutty sweetness in a single cheap move any home cook can do tonight.

## Run

```sh
python3 main.py
```

Writes the sentence plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set, otherwise to `/output/entry.txt`. Standard library only, deterministic, no network.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-packet python3 main.py
cat /tmp/out-packet/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
