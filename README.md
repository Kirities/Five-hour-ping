# Five Hour Ping

**One ping. Every five hours.** · [Read in Chinese](README.zh-CN.md)

[**Start automatic pings in ChatGPT ↗**](https://chatgpt.com/?q=Set%20up%20an%20automatic%20task%20named%20Five%20Hour%20Ping%20in%20my%20account.%20Use%20my%20local%20time%20zone.%20Start%20in%20two%20minutes%20and%20repeat%20every%20five%20hours%2C%20including%20overnight.%20Each%20run%20should%20reply%20only%20with%20the%20word%20ping%2C%20without%20tools%20or%20explanations.%20Reuse%20an%20existing%20matching%20task%2C%20resuming%20it%20if%20paused.%20Do%20not%20create%20duplicates.%20Confirm%20the%20next%20run%20or%20tell%20me%20if%20scheduling%20is%20unavailable.) · [Download the Codex skill](https://github.com/Kirities/Five-hour-ping/releases/latest/download/five-hour-ping.zip)

The first link opens ChatGPT with a request to set up a recurring task. Depending on your client, it may send immediately or wait for you to press **Send**. Look for a confirmed next run. Once scheduled, you can close the chat.

![A five-hour schedule starting at 06:00 continues at 11:00, 16:00, 21:00 and 02:00 the next day.](docs/timeline.svg)

## How it works

ChatGPT runs a short request on your schedule. Each run replies with one word, `ping`. The setup request asks ChatGPT to reuse an existing task and use your local time zone. You can pause it in your scheduled tasks.

A day is 24 hours long, so the times shift each day. A 06:00 start leads to a 02:00 ping the next morning. Runs can send notifications and use your allowance, including overnight.

**Does it start a usage window?** That depends on your plan, product and model. For example, if a qualifying request at 06:00 starts a five-hour window, the next reset could be at 11:00 even if you start work at 09:00. Some text replies do not count toward shared usage. A successful ping confirms the task ran. Only your usage display can show whether the reset time changed. See [OpenAI's usage guidance](https://developers.openai.com/codex/pricing/).

## Pick your setup

| Where you work | What to do |
| --- | --- |
| ChatGPT with scheduled tasks | Use the start link above. No ZIP or API key needed. |
| Codex with skills and native scheduling | [Download the skill](https://github.com/Kirities/Five-hour-ping/releases/latest/download/five-hour-ping.zip). Import it and choose its start prompt. If an assistant handles installation, ask it to install and start in the same request. |
| A client without a scheduler | Use the offline preview below. Background runs require a scheduler that supports a five-hour interval. |

If the link opens an empty chat or your client has no start prompt, copy this request once.

```text
Set up an automatic task named Five Hour Ping in my account. Use my local time zone. Start in two minutes and repeat every five hours, including overnight. Each run should reply only with the word ping, without tools or explanations. Reuse an existing matching task, resuming it if paused. Do not create duplicates. Confirm the next run or tell me if scheduling is unavailable.
```

For a local Codex install, extract the ZIP into `~/.agents/skills/` so that `five-hour-ping/SKILL.md` sits directly inside that directory. Importing files alone does not schedule a task. Removing them does not stop an existing one.

## Manage the task

Use the task controls to pause or resume. If you use the skill, you can also ask it to preview the next three times, check the last run, schedule a single test or move the next ping. To adjust for a delayed run, use the time shown by your usage dashboard.

<details>
<summary>Offline preview and tests</summary>

The optional helper uses Python 3.9+ and the IANA time zone database. It prints a scheduler request and the next three local times. It makes no network calls and never creates a task.

```sh
python3 skills/five-hour-ping/scripts/preview.py --zone Asia/Singapore
python3 -m unittest discover -s tests -v
```

Omit `--start` to begin at the next full minute at least a minute away. Use `--start 2030-01-02T21:15` to choose a local start or `--once` for a single test. A clock change can affect the scheduler's actual times.

</details>

[Skill instructions](skills/five-hour-ping/SKILL.md) · [Releases and checksums](https://github.com/Kirities/Five-hour-ping/releases)
