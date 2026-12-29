---
name: five-hour-ping
description: Set up or manage Five Hour Ping when a user wants an automatic ping every five hours. Use the native scheduler, infer the user's time zone and reuse an existing task. Also support previews, one-time tests, status checks, pauses, resumes and schedule adjustments.
---

# Five Hour Ping

## Start in one interaction

When the user chooses the start prompt, asks to enable automatic pings, or asks to install and start the skill, finish setup in that turn. Do not require another message, a test run or a choice of start time. Reply in the user's language.

A file import, a request to install only, an update, a preview, or a status question does not authorize a recurring task. Never schedule anything in response to a scheduled ping itself.

1. **Check existing tasks.** Use the native scheduler's private lookup, such as `automations.peek`. Match the title Five Hour Ping, five-hour cadence and ping-only purpose (with or without a timestamp). Accept equivalent wording in any language, including version 1.0. Skip one-time tests. If an active task matches, report its next run and stop unless the user explicitly requested a timing change. In that case update the existing task. If a matching task is paused and the user wants to start, resume it without changing its timing. Do not overwrite an unrelated task. Resolve conflicting candidates before writing. If lookup fails or a previous creation result is unknown, verify before retrying.
2. **Choose the start.** Use the account's IANA time zone and current time. For a new task with no specific start, truncate the current time to the minute and add two minutes. Avoid ambiguous local times near daylight saving transitions. Do not assume the server's time zone. Honor an explicit first run exactly. If the user wants to start after a known upcoming reset, add five minutes to the reset time once to allow for early starts. Keep subsequent runs five hours apart. Never infer a reset time from remaining percentages, a ping, or the host clock. If the user gives the previous window's start, add five hours to estimate the reset and label it as an estimate. Ask only for genuinely missing or ambiguous information.
3. **Schedule one task.** Use the native scheduler in the current account. For a Codex allowance, use a Codex task with the same subscription. Do not silently switch to ordinary ChatGPT text or assume a particular model ran. Use the request below with `automations.create` or its equivalent. Do not substitute an external API call for a subscription request. If the user requires a specific model or product the scheduler cannot target, explain that limitation before proceeding.
4. **Check the response.** Confirm the saved recurrence, enabled state and next run. Give the next run in local time, including the day if it falls after midnight. For example, “You’re all set. The next ping is tomorrow at 2 AM.” Include the task card or link when available. Briefly mention that the task runs overnight, may use allowance or send notifications, and cannot guarantee a usage reset. Do not show raw configuration unless asked.

## Scheduler request

- Title `Five Hour Ping`
- Mode `exact_schedule`
- Set `default_timezone` to the user's IANA zone. Prefer `thread_mode=existing_chat` when supported.
- Use this exact task prompt, with no skill invocation or scheduling instructions.

> Read UTC once with the clock tool and reply only with ping HH:MM UTC. If unavailable, reply only ping. No other tools or actions.

Use local time in the schedule. Replace both placeholders before submission.

```text
BEGIN:VEVENT
DTSTART;TZID=<IANA_ZONE>:<YYYYMMDDTHHMMSS>
RRULE:FREQ=HOURLY;INTERVAL=5
END:VEVENT
```

The optional offline helper builds the same request and previews its first three occurrences. Run it from the skill directory with the user's zone. Add `--start YYYY-MM-DDTHH:MM` for a custom start, `--reset YYYY-MM-DDTHH:MM` for a known upcoming reset (mutually exclusive with `--start`), or `--once` for a one-time test. Submit only the `request` object when creating a task. Never submit a preview.

```sh
python3 scripts/preview.py --zone Asia/Singapore
```

If the host cannot schedule an hourly interval of five, report that automatic pings are off. Fixed daily times break the interval across midnight. Do not wait in the conversation, start a background process, or create several tasks to simulate a scheduler.

## Manage an existing setup

- **Preview or status.** Show the next three projected times or the recorded run state. Distinguish scheduled, started, completed and failed runs. Do not infer success from the next scheduled time.
- **One-time test.** Title it `Five Hour Ping · Test`. For an absolute start omit RRULE. For a test now, use an empty schedule and `dtstart_offset_json` of `{"minutes":1}` with exact scheduling. Do not start a recurring task.
- **Pause or resume.** Update only `is_enabled` on the matching task ID. Preserve timing and content. Do not revive a finished test.
- **Adjust timing.** Update the existing schedule and preserve its enabled state. Do not duplicate a task after an error or retry rapidly after a usage limit.

## What a ping proves

A completed ping confirms execution. It does not prove that a particular usage window started. For an optional check, compare the same product's usage display before and after a ping when the old window has ended and no other requests intervene. A new reset time about five hours after the actual run supports the hypothesis. Missing data, other activity or an existing window make the result inconclusive. Never claim to increase limits or guarantee a reset.
