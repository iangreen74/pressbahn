# pressbahn

**Autonomous PR & Reputation Monitor** — AI agents that scan media, craft pitches, and track coverage.

A multi-agent autonomous PR system. 6 specialized AI agents run continuously to monitor media, detect opportunities, generate press materials, and manage reputation. Built on the [bahn](https://github.com/iangreen74/bahn) autonomous organization engine.

## Agents

| Agent | Role | Schedule |
|---|---|---|
| Media Scanner | Monitors news sources, social media, and industry publications for mentions | Every cycle |
| Sentiment Analyst | Analyzes tone of mentions, tracks narrative trends, detects emerging crises | Every cycle |
| Opportunity Detector | Identifies PR opportunities — journalist queries, trending topics, competitor gaps | Every cycle |
| Pitch Writer | Crafts press releases, media pitches, thought leadership pieces | Every cycle |
| Distributor | Sends pitches to relevant journalists, manages media lists, tracks outreach | Every cycle |
| Coverage Tracker | Tracks pickup rates, measures earned media value, feeds back into strategy | Every cycle |

## Pipeline

```
Media Scanner → Sentiment Analyst → Opportunity Detector → Pitch Writer → Distributor → Coverage Tracker
      ↑                                                                                         |
      └─────────────────────────── Coverage Feedback Loop ────────────────────────────────────┘
```

## Quick Start

```bash
pip install -e ".[dev]"
cp .env.example .env
python3 -m pressbahn
```

## Part of the -bahn Family

Built on [bahn](https://github.com/iangreen74/bahn) | [ortobahn](https://github.com/iangreen74/ortobahn) | [rankbahn](https://github.com/iangreen74/rankbahn) | [hirebahn](https://github.com/iangreen74/hirebahn) | [ledgerbahn](https://github.com/iangreen74/ledgerbahn) | [complibahn](https://github.com/iangreen74/complibahn) | [lexbahn](https://github.com/iangreen74/lexbahn)

## License

MIT
