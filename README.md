# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun competition](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bohr888/makefun-session-expired/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/bohr888/makefun-session-expired/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

An entry for the [make.fun](https://make.fun) bounty "Your Session Has Expired: The One-Line Version That Hurts": one line, at most 199 characters, rewriting the "your session has expired, please log in again" notice to be as funny and as painful as possible.

The line this program writes:

> Your session has expired. Your unsaved work has been filed under 'things you'll never write that well again.' Please log in again.

The idea: keep the notice's own flat wording at both ends, so the middle can calmly admit where the unsaved work went. The sting is not that it is gone, but that the system has already named the folder.

`main.py` (Python standard library only) validates the line against the 1–199 character gate, the single-line rule, and the notice wording, then writes it to `/output/entry.txt`. For local testing, set `MAKEFUN_OUTPUT_DIR` to override the output directory.
