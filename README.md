# Undervisited Radar Forecaster

[![Competition](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/wizzy-bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/wizzy-bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

A deterministic forecaster for the make.fun Undervisited Radar bounty. It reads one
snapshot of simulated game records and ranks the eligible games (under 25,000 visits)
most likely to pass 100,000 visits within 30 days.

The model projects each game's next 30 days from its sustained daily-visit trend,
discounts one-day spikes that are already fading, weights staying power from the
favorites share and average session length, and sizes the shortlist to the week's
regime as read from the platform-wide drift. Weeks with no credible candidate get an
empty list.

Run: `python3 main.py` reads `/input/<id>.in` and writes `/output/<id>.out`.
