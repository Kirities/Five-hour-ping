# Changelog

## [1.3.0](https://github.com/Kirities/Five-hour-ping/releases/tag/v1.3.0) · 2026-12-29

- Start five minutes after a known reset when requested. Explicit start times stay exact in the schedule.
- Include the UTC time in a ping when the host offers a clock. This shows when a task ran, without inferring quota usage.
- Keep one five-hour schedule. No additional service, polling or account access.

## [1.2.0](https://github.com/Kirities/Five-hour-ping/releases/tag/v1.2.0) · 2026-12-29

- Open [preview.html](https://github.com/Kirities/Five-hour-ping/releases/download/v1.2.0/preview.html) offline to see five local ping times. Press play to watch five hours pass in 15 seconds.
- Find setup, overnight schedules, troubleshooting and stop instructions in the English and Simplified Chinese guides.
- Include the MIT license in the skill ZIP. Release builds now produce the same bytes from the same files and include checksums for both downloads.
- Test the schedule and package on Python 3.9, 3.12 and 3.14. Add contribution guidelines, security reporting instructions and issue forms.

Existing tasks keep their schedule. There is no need to start a second one.

## [1.1.0](https://github.com/Kirities/Five-hour-ping/releases/tag/v1.1.0) · 2026-12-29

- Add a ChatGPT setup link, automatic start selection and instructions for reusing an existing task.
- Make English the primary language and provide a separate Chinese guide.
- Handle clock changes when choosing a default start time.

## [1.0.0](https://github.com/Kirities/Five-hour-ping/releases/tag/v1.0.0) · 2026-12-29

- Introduce recurring five-hour schedules, one-time tests, schedule adjustments, pause and resume controls.
- Add a Python script to preview the next three pings offline.
