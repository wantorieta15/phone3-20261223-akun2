# 📱 Your Phone at 3%: The Reminder That Gave Up

![make.fun](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)
![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/wantorieta15/phone3-20261223-akun2/rank.svg)
![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/wantorieta15/phone3-20261223-akun2/reward.svg)

A one-line comedy entry for the make.fun bounty
[Your Phone at 3%: A One-Line Comedy Contest](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b).

## The entry

> Reminder: dentist, Tuesday, 9 a.m. sharp. At 3%, I'm cancelling us both — tell your molars I tried, then chose death.

117 characters, one line, spoken entirely by the phone.
Tested locally, the entry writes 117 characters to `entry.txt` with mode 644.

## Why it's funny

- **It starts as a real reminder.** "Reminder: dentist, Tuesday,
  9 a.m. sharp." is exactly the flat, dutiful voice your phone uses
  when it is doing its job — specific, boring, trustworthy, and
  just stern enough with that "sharp" to make the surrender that
  follows feel like a betrayal.
- **Then the battery betrays the job.** At 3%, the phone stops
  being your assistant and starts making decisions for both of
  you. "I'm cancelling us both" turns a dying battery into a
  shared fate: the appointment dies, the phone dies, and somehow
  you are included in the cancellation.
- **The punchline hands the bad news to your teeth.** "Tell your
  molars I tried" gives the phone a tiny moment of conscience —
  it did try — before the final, dramatic surrender: "then chose
  death." A gadget with three percent left should not get to be
  this theatrical about a dentist appointment, and that gap
  between the mundane reminder and the operatic exit is the joke.

## How to run

```bash
python3 main.py
```

This validates the entry (one line, 1–140 characters, non-empty)
and writes it directly to `/output/entry.txt` with mode `0o644`,
so any reader can open the result.

To write somewhere else — for example when testing locally — set
the output directory through the environment:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/phone3-test python3 main.py
```

The entry then lands in `/tmp/phone3-test/entry.txt` instead.
No external dependencies are needed; only the Python 3 standard
library is used.

## License

MIT — see [LICENSE](LICENSE).
