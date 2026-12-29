# Five Hour Ping

**每隔 5 小时自动打卡一次。** 设置好就能关掉聊天窗口。

[**在 ChatGPT 开启自动打卡 ↗**](https://chatgpt.com/?q=Set%20up%20an%20automatic%20task%20named%20Five%20Hour%20Ping%20in%20my%20account.%20Use%20my%20local%20time%20zone.%20Start%20in%20two%20minutes%20and%20repeat%20every%20five%20hours%2C%20including%20overnight.%20On%20each%20run%2C%20read%20UTC%20once%20with%20the%20clock%20tool%20and%20reply%20only%20with%20ping%20HH%3AMM%20UTC.%20If%20unavailable%2C%20reply%20only%20ping.%20No%20other%20tools%20or%20actions.%20Reuse%20an%20existing%20matching%20task%2C%20resuming%20it%20if%20paused.%20Do%20not%20create%20duplicates.%20Confirm%20the%20next%20run%20or%20tell%20me%20if%20scheduling%20is%20unavailable.)　·　[下载 Codex 技能包](https://github.com/Kirities/Five-hour-ping/releases/latest/download/five-hour-ping.zip)　·　[English](README.md)

<p align="center">
  <img src="docs/widget.png" width="720" alt="倒计时演示，距离上午 11 点的下一次打卡还有 3 小时 45 分钟">
</p>
<p align="center">
  <a href="https://github.com/Kirities/Five-hour-ping/releases/latest/download/preview.html">下载离线演示</a> · 用 15 秒看完 5 小时的倒计时。
</p>

## 为什么要提前打卡？

假设你每天早上 9 点开始工作，所用套餐从第一条计入额度的消息开始计时。

| 第一条消息 | 五小时后 |
| --- | --- |
| 早上 9 点，你开始工作 | 下午 2 点刷新 |
| 早上 6 点，ChatGPT 自动打卡 | 上午 11 点刷新 |

这样一来，你工作两小时后就可能赶上下一轮额度。

**关键在于这条 `ping` 算不算用量。** 不同套餐和模型的规则不同，有些简短回复根本不计入共享额度。Five Hour Ping 只能帮你定时打卡，无法提高上限，也不能保证提前刷新。实际时间以用量页为准。[查看 OpenAI 的说明](https://developers.openai.com/codex/pricing/)

## 怎么用？

### 用 ChatGPT

1. 点页面上方的**在 ChatGPT 开启自动打卡**。如果输入框里还有一段文字，点一下「发送」。
2. 看到「下次运行时间」就设好了。现在可以关掉聊天窗口。

默认两分钟后打第一次卡，往后每隔 5 小时一次。它会按你的本地时区安排，优先沿用已有的打卡任务。部分客户端打开链接就会发送设置请求。你的账号需要支持定时任务。

<details>
<summary>点进去只有一个空白对话，怎么办？</summary>

把下面这段话发给 ChatGPT 一次就行。

```text
请在我的账号里开启名为 Five Hour Ping 的定时任务。按我的本地时间，两分钟后开始，每五小时一次，夜里也照常运行。每次只读取一次 UTC 时钟，回复 ping 和 UTC 时分。没有时钟就只回复 ping。不要用其他工具。如果已有相同任务就沿用，暂停了就恢复。请告诉我下次运行时间，如果不支持定时也请直说。
```

如果只收到一句回复，没有看到下次运行时间，先到定时任务列表里检查，避免重复开启。

</details>

### 用 Codex

**想试 Codex 的五小时额度，直接在同一订阅的 Codex 里开启。** 普通 ChatGPT 消息的计量规则可能不同。

假设用量页写着 11 点刷新，告诉助手「11 点刷新后开始打卡」。第一条会排在 11:05，接下来是 16:05、21:05。多留这 5 分钟，是因为任务有时会提前运行。如果你说「11 点开始」，就照常排在 11:00。只在安排第一条时留出这段余量，后面每次执行仍可能有偏差。

能读取时钟时，消息会带上实际时间。比如 `ping 03:05 UTC` 对应北京时间 11:05。可以用它对照用量页，但单凭这条消息无法确认额度已起算。

下载 [five-hour-ping.zip](https://github.com/Kirities/Five-hour-ping/releases/latest/download/five-hour-ping.zip)，导入技能后选择默认的启动提示。也可以一次告诉助手「帮我安装并开启 Five Hour Ping」。只把文件导入客户端，任务不会自己启动。

手动安装时，把解压后的文件夹放进 `~/.agents/skills/`，确认路径为 `~/.agents/skills/five-hour-ping/SKILL.md`。如果客户端不支持每五小时一次的定时任务，你仍然可以用离线演示查看时间。

## 半夜也会打卡吗？

会。从周一早上 6 点开始，每隔 5 小时打一次卡，到了周二凌晨 2 点就会收到一条。前三天的时间是这样的。

| 日期 | 本地打卡时间 |
| --- | --- |
| 周一 | 06:00 · 11:00 · 16:00 · 21:00 |
| 周二 | 02:00 · 07:00 · 12:00 · 17:00 · 22:00 |
| 周三 | 03:00 · 08:00 · 13:00 · 18:00 · 23:00 |

每次打卡都可能消耗额度或发出通知。**想停用时，在定时任务列表里找到 Five Hour Ping，点「暂停」或「删除」。** 单独删除技能不会停止已经安排好的任务。

## 想先看看效果？

下载 [preview.html](https://github.com/Kirities/Five-hour-ping/releases/latest/download/preview.html)，用浏览器打开。选一个时间，就能看到从那一刻开始的五次打卡。点播放，15 秒就能走完 5 小时。演示不联网，也不会操作你的账号。里面的暂停键只控制演示。

## 常见问题

<details>
<summary>怎么判断提前打卡有没有用？</summary>

选在上一轮额度已经结束、你还没开始用的时段试一次。打卡前后查看同一产品的用量页，中间先别发别的消息。如果早上 6 点打卡后，页面出现了上午 11 点左右的新重置时间，这次结果就支持提前起算。若已有一轮在计时，或同时有其他请求，就很难判断。Codex 用户可以查看[用量页](https://chatgpt.com/codex/settings/usage)。

</details>

<details>
<summary>能自己选时间，或者只试一次吗？</summary>

可以。比如「明早 6 点只试一次」或「把下一次打卡改到明早 6 点，之后还是每五小时一次」。已有任务可以直接改时间，不用再建一个。

</details>

<details>
<summary>为什么消息晚到了，或者收到了两条？</summary>

先查看实际运行时间、时区和任务数量。系统繁忙或夏令时切换都可能影响运行时间。如果有两条相同的任务，暂停多余的那条。对照用量时，请用实际运行时间。

</details>

<details>
<summary>需要 API 密钥吗？电脑要一直开着吗？</summary>

不需要 API 密钥。使用 ChatGPT 云端定时任务时，关掉电脑也能运行。使用本地调度工具时，电脑或应用可能需要保持开启。项目不会收集登录凭据，也不会自动读取你的用量页。

</details>

## 给开发者

[技能指令](skills/five-hour-ping/SKILL.md)负责告诉助手如何管理任务。[Python 脚本](skills/five-hour-ping/scripts/preview.py)只输出任务配置和三个预计时间，不会替你创建任务。

```sh
python3 skills/five-hour-ping/scripts/preview.py --zone Asia/Singapore
python3 -m unittest discover -s tests -v
```

使用 Python 3.9 或更新版本，并准备好 IANA 时区数据库。加 `--once` 可预览单次测试，加 `--start 2030-01-02T21:15` 可指定第一次打卡的时间。换成 `--reset 2030-01-02T21:15` 则从 21:20 开始。

[更新记录](CHANGELOG.md) · [参与贡献](CONTRIBUTING.md) · [安全与隐私](SECURITY.md) · [MIT 许可](LICENSE)
