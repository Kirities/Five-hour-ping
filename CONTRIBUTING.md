# Contributing to Five Hour Ping

A good change makes the first run easier to understand or the next run easier to predict.

## Try it locally

Use Python 3.9 or newer with IANA time zone data. On systems without a time zone database, install the `tzdata` package in your Python environment. Run these commands from the repository root.

```sh
python3 -m unittest discover -s tests -v
python3 skills/five-hour-ping/scripts/preview.py --zone Asia/Singapore
python3 scripts/package.py
```

Open `docs/preview.html` locally to check the interactive demo. The tests, demo and build work without a ChatGPT account. Do not create a real recurring task as part of an automated test.

## Where to make a change

| Change | Files to review |
| --- | --- |
| Activation and task matching | [Skill](skills/five-hour-ping/SKILL.md) and [client metadata](skills/five-hour-ping/agents/openai.yaml) |
| Time calculations | [Python helper](skills/five-hour-ping/scripts/preview.py), [interactive preview](docs/preview.html) and [tests](tests/) |
| Setup or compatibility | [English guide](README.md) and [Chinese guide](README.zh-CN.md) |
| Packaging | [Builder](scripts/package.py) and [release workflow](.github/workflows/package.yml) |

## Before a pull request

- Keep changes focused. Add a regression test for a bug. Use fixed dates for time-sensitive tests.
- Preserve the single-task behavior. A preview, file import or status check must never schedule anything.
- Keep the default flow free of API keys, background daemons and mandatory local installs.
- Write project files in English. Keep Simplified Chinese content in `README.zh-CN.md`.
- Explain what you tested. Include a screenshot for visible changes and remove personal data.
- Report security-sensitive issues [privately](SECURITY.md).

By submitting a contribution, you agree to provide it under the project's [MIT license](LICENSE).
