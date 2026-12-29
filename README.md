# Five Hour Ping

**One automatic ping every five hours.** Set it up once, then close the chat.

[**Start in ChatGPT ↗**](https://chatgpt.com/?q=Set%20up%20an%20automatic%20task%20named%20Five%20Hour%20Ping%20in%20my%20account.%20Use%20my%20local%20time%20zone.%20Start%20in%20two%20minutes%20and%20repeat%20every%20five%20hours%2C%20including%20overnight.%20On%20each%20run%2C%20read%20UTC%20once%20with%20the%20clock%20tool%20and%20reply%20only%20with%20ping%20HH%3AMM%20UTC.%20If%20unavailable%2C%20reply%20only%20ping.%20No%20other%20tools%20or%20actions.%20Reuse%20an%20existing%20matching%20task%2C%20resuming%20it%20if%20paused.%20Do%20not%20create%20duplicates.%20Confirm%20the%20next%20run%20or%20tell%20me%20if%20scheduling%20is%20unavailable.)　·　[Get the Codex skill](https://github.com/Kirities/Five-hour-ping/releases/latest/download/five-hour-ping.zip)　·　[Read in Chinese](README.zh-CN.md)

<p align="center">
  <img src="docs/widget.png" width="720" alt="Schedule demo showing three hours and 45 minutes until the next ping at 11 AM">
</p>
<p align="center">
  <a href="https://github.com/Kirities/Five-hour-ping/releases/latest/download/preview.html">Download the offline demo</a> · Watch five hours go by in 15 seconds.
</p>

## Why five hours?

Imagine you start work at 9 AM. If your first qualifying request starts a five-hour usage window, sending it at 9 AM puts the next reset at 2 PM. A scheduled ping at 6 AM could move that reset to 11 AM, **if it counts toward the same window**.

Five Hour Ping schedules the message. Your plan and model determine what counts. It cannot raise your limit or guarantee an earlier reset. Some short replies do not count toward shared usage at all. See [OpenAI’s usage guide](https://developers.openai.com/codex/pricing/).

## Get started

### ChatGPT

1. Select **Start in ChatGPT** above. If the request is still in the message box, press **Send**.
2. Look for the next scheduled time. Once you see it, you’re done.

The link asks ChatGPT to start in two minutes, use your local time zone and reuse an existing five-hour ping if you have one. Some clients submit the request as soon as you open the link. You need an account that supports recurring tasks.

<details>
<summary>The link opened a blank chat</summary>

Copy this into ChatGPT once.

```text
Set up an automatic task named Five Hour Ping in my account. Use my local time zone. Start in two minutes and repeat every five hours, including overnight. On each run, read UTC once with the clock tool and reply only with ping HH:MM UTC. If unavailable, reply only ping. No other tools or actions. Reuse an existing matching task, resuming it if paused. Do not create duplicates. Confirm the next run or tell me if scheduling is unavailable.
```

If you only get a reply and no next run appears, check your scheduled tasks before trying again. A reply by itself does not confirm a saved schedule.

</details>

### Codex

**For a Codex five-hour window, start the task in Codex with the same subscription.** A regular ChatGPT reply can follow different usage rules.

If your dashboard says “resets at 11:00,” tell the skill “Start after my 11:00 reset.” It schedules 11:05, 16:05 and 21:05. A short buffer allows for early starts. An explicit “start at 11:00” still means 11:00. The buffer applies only when setting the first run and cannot eliminate variation between runs.

When a clock is available, the reply includes the UTC time, for example `ping 03:05 UTC`. This helps you compare the actual run with your dashboard. The clock cannot tell whether the ping counted.

Download [five-hour-ping.zip](https://github.com/Kirities/Five-hour-ping/releases/latest/download/five-hour-ping.zip), import the skill, and choose its start prompt. If an assistant is handling setup, ask it to install and start Five Hour Ping in one step. Importing files alone leaves scheduling off.

For a manual install, extract the folder into `~/.agents/skills/`. Check that the path ends in `five-hour-ping/SKILL.md`. The skill needs access to a compatible scheduler. You can still run the preview without one.

## What happens overnight?

The interval stays at five hours, so Monday’s 6 AM ping becomes a 7 AM ping on Tuesday. Here’s what a 6 AM start looks like in a time zone without a clock change.

| Day | Local ping times |
| --- | --- |
| Monday | 06:00 · 11:00 · 16:00 · 21:00 |
| Tuesday | 02:00 · 07:00 · 12:00 · 17:00 · 22:00 |
| Wednesday | 03:00 · 08:00 · 13:00 · 18:00 · 23:00 |

Runs may send notifications or use your allowance. **To stop, pause or delete Five Hour Ping in your scheduled tasks.** Removing the skill will leave the saved schedule running.

## Try it without scheduling anything

Download [preview.html](https://github.com/Kirities/Five-hour-ping/releases/latest/download/preview.html) and open it in a browser. Pick a first ping to see the next five local times. Press play to speed through the countdown. The demo runs offline and never touches your account. Its pause button controls the demo only.

## Common questions

<details>
<summary>How can I tell whether a ping started a new window?</summary>

Choose a time after your previous window ends. Compare the same product’s usage display before and after an isolated ping. If a new reset appears about five hours after the actual run, that supports the idea for this account. Other activity or a window already in progress makes the result hard to interpret. Codex users can check the [usage dashboard](https://chatgpt.com/codex/settings/usage).

</details>

<details>
<summary>Can I change the first ping or run just one test?</summary>

Yes. Specify a local date and time when asking the skill to start, or ask for a one-time test. To move an existing schedule, ask to change the next run. The skill checks for a matching task before creating one.

</details>

<details>
<summary>Why did a ping arrive late or twice?</summary>

Check the recorded start time, time zone and task list. A busy scheduler or a clock change can shift a run. If two tasks send the same ping, pause the extra one. Use the recorded run time when comparing it with your usage window.

</details>

<details>
<summary>Do I need an API key or a computer that stays on?</summary>

No API key is required. With ChatGPT’s hosted tasks, the service runs the schedule after you close the chat. A local scheduler may require the computer or app to stay running. The project does not collect credentials or read your usage dashboard.

</details>

## For developers

The [skill instructions](skills/five-hour-ping/SKILL.md) tell the host how to manage one task. The [Python helper](skills/five-hour-ping/scripts/preview.py) builds a request and prints three sample runs. Only the host scheduler creates a task.

```sh
python3 skills/five-hour-ping/scripts/preview.py --zone Asia/Singapore
python3 -m unittest discover -s tests -v
```

Use Python 3.9+ with IANA time zone data. Add `--once` to preview a test or `--start 2030-01-02T21:15` to set the first local time. Use `--reset 2030-01-02T21:15` instead to preview a first run at 21:20.

[Release notes](CHANGELOG.md) · [Contribute](CONTRIBUTING.md) · [Security and privacy](SECURITY.md) · [MIT license](LICENSE)

[![Checks](https://github.com/Kirities/Five-hour-ping/actions/workflows/ci.yml/badge.svg)](https://github.com/Kirities/Five-hour-ping/actions/workflows/ci.yml)
