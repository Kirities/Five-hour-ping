# Security and privacy

## Report a security issue

Contact the maintainer privately using the public email on [Kirities’ GitHub profile](https://github.com/Kirities). Use the subject “Five Hour Ping security report” and include the release version, affected client, steps to reproduce, and potential impact. If there is no contact address, open an issue asking for a private contact channel without describing the vulnerability.

Please keep sensitive details out of public issues and pull requests. Remove account IDs, private conversations, tokens and screenshots of account settings. Security fixes target the latest stable release.

## What runs where

| Component | What it can do |
| --- | --- |
| ChatGPT setup link | Sends the visible setup request to ChatGPT when opened or submitted, depending on your client. A recurring task can run overnight, consume allowance and send notifications. |
| Codex skill | Instructs the host to look for a matching task, then create or update it on request. The host controls permissions and scheduling. |
| Python preview and HTML demo | Calculate example times locally. Neither component signs in, makes network requests or creates a task. |

No part of this project requires a password, API key, browser cookie or session token. A scheduled run requests one UTC clock reading and replies with a timestamp, or just `ping` if the clock is unavailable. It never needs your files or account settings. If you see unexpected actions, pause the task in your scheduler and inspect its saved prompt. Deleting the skill alone leaves the task in place.

## Verify a release

Save `SHA256SUMS` and the files it lists in one folder. Get them from the [same release](https://github.com/Kirities/Five-hour-ping/releases). Open a terminal in that folder.

| System | Command |
| --- | --- |
| Linux | `sha256sum -c SHA256SUMS` |
| macOS | `shasum -a 256 -c SHA256SUMS` |
| Windows PowerShell | `Get-FileHash .\five-hour-ping.zip -Algorithm SHA256` |

On Windows, compare the hash with the ZIP entry in `SHA256SUMS`. If a hash differs, discard the download. A matching hash detects corruption but cannot independently verify the publisher.
