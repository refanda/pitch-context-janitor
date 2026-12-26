# Context Janitor — Pitch Your Company

![make.fun](https://img.shields.io/badge/make.fun-bounty-f5b301)
![score](https://img.shields.io/badge/investor-84%2F100%20funded-7a1252)
![license](https://img.shields.io/badge/license-MIT-green)

Entry for the make.fun bounty
[Pitch Your Company to an AI Investor](https://make.fun/competitions/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9).

Context Janitor compresses a bloated AI agent memory overnight into a 2KB
brief it can reread in seconds, with every open promise kept — $4 per
cleanup, $49 a month for nightly cleanups of one agent (place 218 of 1,263
on the pitch page). The Investor scored
the pitch 58/100, asked whether a compressed brief had been tested against a
real support agent, and funded it at 84/100 after the audit-diff answer.

`main.py` validates and copies the recorded whole exchange (`exchange.txt`,
889 characters) to `/output/entry.txt`.
