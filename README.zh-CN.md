# Five Hour Ping

**每五小时，自动打个卡。** · [English](README.md)

[**在 ChatGPT 开启每五小时一次的自动打卡 ↗**](https://chatgpt.com/?q=Set%20up%20an%20automatic%20task%20named%20Five%20Hour%20Ping%20in%20my%20account.%20Use%20my%20local%20time%20zone.%20Start%20in%20two%20minutes%20and%20repeat%20every%20five%20hours%2C%20including%20overnight.%20Each%20run%20should%20reply%20only%20with%20the%20word%20ping%2C%20without%20tools%20or%20explanations.%20Reuse%20an%20existing%20matching%20task%2C%20resuming%20it%20if%20paused.%20Do%20not%20create%20duplicates.%20Confirm%20the%20next%20run%20or%20tell%20me%20if%20scheduling%20is%20unavailable.) · [下载 Codex 技能包](https://github.com/Kirities/Five-hour-ping/releases/latest/download/five-hour-ping.zip)

第一个链接会带着完整的设置请求打开 ChatGPT。有的客户端会直接发送，有的需要点一下「发送」。看到任务卡片和下次运行时间，就可以关掉聊天窗口了。以后不用手动发消息。

![早上 06:00 开始，之后依次为 11:00、16:00、21:00 和次日 02:00。](docs/timeline.svg)

## 它会做什么

每隔五小时，定时任务只回复一个词 `ping`。设置请求会让助手使用你的本地时区，并优先复用已有任务。一天有 24 小时，所以每天打卡的时间会变化。早上 06:00 开启，第二天凌晨 02:00 也会运行。任务可能消耗额度或在夜间发通知。

**能提前开始额度倒计时吗？** 取决于你的套餐、产品和实际模型。假设 06:00 的请求计入新的五小时窗口，即使你到 09:00 才开始工作，也可能在 11:00 迎来下一次刷新。有些纯文本回复不计入共享额度。收到 `ping` 只能证明任务执行了，实际重置时间以用量页为准。详见 [OpenAI 用量说明](https://developers.openai.com/codex/pricing/)。

## 选择使用方式

| 使用环境 | 操作 |
| --- | --- |
| 支持定时任务的 ChatGPT | 点上方开启链接即可，无需下载或配置 API 密钥。 |
| 支持技能和原生定时任务的 Codex | 导入技能包并选择默认启动提示。委托助手安装时，可以一次说清「安装并启用 Five Hour Ping」。 |
| 没有定时功能的客户端 | 可以离线预览时间。后台运行需要支持五小时间隔的调度器。 |

如果链接打开的是空白聊天，或客户端没有启动提示，可以复制下面这句话发送一次。

```text
请在我的账号中开启名为 Five Hour Ping 的定时任务。用我的本地时区，从两分钟后开始，每隔五小时运行一次，包括夜间。每次只回复 ping，不用工具，不加解释。有相同任务就复用，暂停的就恢复，不要重复创建。告诉我下次运行时间，如果不支持定时请明确说明。
```

本地安装 Codex 技能时，将 ZIP 解压到 `~/.agents/skills/`，确认存在 `~/.agents/skills/five-hour-ping/SKILL.md`。只导入文件不会自动创建任务，删除技能也不会停止已经运行的任务。

## 管理任务

在定时任务列表里可以暂停或恢复。技能还支持预览接下来三次时间、查运行记录、只试一次，或按用量页显示的时间调整下一次打卡。

<details>
<summary>离线预览与测试</summary>

可选脚本需要 Python 3.9+ 和 IANA 时区数据库。它只输出调度参数和接下来三次本地时间，不联网，也不会创建任务。

```sh
python3 skills/five-hour-ping/scripts/preview.py --zone Asia/Singapore
python3 -m unittest discover -s tests -v
```

默认从一到两分钟后的整分开始。加 `--start 2030-01-02T21:15` 可指定本地时间，加 `--once` 可预览单次试发。跨夏令时时请核对调度器显示的实际时间。

</details>

[技能指令](skills/five-hour-ping/SKILL.md) · [版本与校验和](https://github.com/Kirities/Five-hour-ping/releases)
