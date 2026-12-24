<div align="center">

# iBetaBot

**Sends you a Telegram message when Apple publishes a new beta or release candidate of its systems.**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![Tests](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/tests.yml)
[![Bot status](https://img.shields.io/github/actions/workflow/status/pi0trdotsys/iBetaBot/ibeta_bot.yml?branch=main&label=bot%20status)](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/ibeta_bot.yml)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/iBetaBot)](LICENSE)
[![OpenSSF Scorecard](https://img.shields.io/ossf-scorecard/github.com/pi0trdotsys/iBetaBot)](https://scorecard.dev/viewer/?uri=github.com/pi0trdotsys/iBetaBot)

[**Run your own copy**](#getting-started) · [Troubleshooting](#troubleshooting) · [Report a problem](https://github.com/pi0trdotsys/iBetaBot/issues)

</div>

For anyone who wants to know about new iOS, iPadOS, macOS, tvOS, visionOS and watchOS builds without refreshing Apple's
release pages. iBetaBot checks them for you and speaks up only when something has changed. It runs for free on GitHub
Actions, so you need no server and your computer can be off.

This is what an alert looks like:

```
━━━━━━━━━━━━━━━━━━━━━━
🍎 iBETABOT · new Apple builds
━━━━━━━━━━━━━━━━━━━━━━
6 new builds

🧪 27.3
   📱 iOS · beta 2 v2 · 24C5049f · Nov 19
   📲 iPadOS · beta 2 v2 · 24C5049f · Nov 19
   💻 macOS · beta 2 · 26C5047e · Nov 16
   📺 tvOS · beta 2 · 24K5298d · Nov 16
   🥽 visionOS · beta 2 · 24N5298d · Nov 16
   ⌚ watchOS · beta 2 · 24S5296d · Nov 16

ℹ️ Public Beta usually follows around Developer Beta 3 ...
🔗 Apple Releases
```

## Features

- **Official source**: reads Apple's [developer releases feed](https://developer.apple.com/news/releases/). It used to read ipsw.dev, which now stops GitHub's servers with a Cloudflare challenge.
- **No missed builds**: remembers every known build, not just the newest one, so the order in the feed does not matter.
- **No repeats**: each alert names only what is new, and a build counts as announced only after Telegram has confirmed delivery.
- **Alerts that are easy to read**: builds are grouped by version, with a mark for the stage (🧪 beta, 🏁 release candidate, 📦 other), a platform icon, the build number and a short date.
- **Public Beta note**: an alert with a beta says when the Public Beta has usually followed.
- **An honest daily heartbeat**: one short message a day says that the bot is alive, or says plainly that it cannot read the feed.
- **One warning per outage**: a bad response gets one more try; if the source is really down, you hear about it once.
- **audioOS and HomeView too**: Apple's feed does not list them, so an optional [agent on your own machine](#always-on-agent-for-audioos-and-homeview) reads them from ipsw.dev.

## Getting started

### Install

Everyone runs their own copy with their **own** Telegram bot. Nothing is shared, and nothing about you is stored in the
repository (see [Privacy](#privacy)). It takes about ten minutes.

1. **Create a Telegram bot.** In Telegram open [@BotFather](https://t.me/BotFather), send `/newbot`, follow the prompts and keep the **token** it gives you.
2. **Find your chat ID.** Open a chat with your new bot and press **Start** (a bot cannot message you before that). Then open `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates` in a browser and look for `"chat":{"id":123456789,...}`. That number is your `CHAT_ID`. Do this privately: the address contains your token. A shortcut: [@userinfobot](https://t.me/userinfobot) replies with your ID. A group or channel has a negative ID (such as `-100...`); first add the bot to the group, or make it an admin of the channel.
3. **Fork this repository** (button at the top right).
4. **Add two secrets** to your fork under **Settings → Secrets and variables → Actions → New repository secret**: `TELEGRAM_TOKEN` and `CHAT_ID`.
5. **Enable Actions on your fork.** GitHub keeps workflows switched off in forks. Open the **Actions** tab, confirm the prompt, and if **iBetaBot** is listed as disabled, click **Enable workflow**. Then pick **iBetaBot → Run workflow** once to try it.
6. **Choose how the first run starts.** The repository contains the maintainer's list of known builds, so a fresh fork announces only builds *newer* than that. If you would rather get the current batch in your first message, empty the list before the first run. The bot then announces everything from the last 30 days in one message:

   ```bash
   : > ibeta_last_state.txt && git commit -am "Reset state" && git push
   ```

From then on you get a message whenever a new beta or release candidate appears, and a short heartbeat once per UTC day.

### Run it on your own machine

```bash
git clone https://github.com/<you>/iBetaBot.git
cd iBetaBot
pip install -r requirements.txt
cp .env.example .env     # then fill in TELEGRAM_TOKEN and CHAT_ID

python ibeta_bot.py
```

The script checks once, updates its state files in the same folder and exits. Run it from cron or a systemd timer every
15 to 30 minutes if you would rather not use GitHub Actions.

## How it works

1. Fetches Apple's releases feed and keeps the beta and release candidate builds of Apple's operating systems. Builds older than 30 days are never announced.
2. Compares them with the full list of builds it already knows.
3. If there is a new one, sends a Telegram message that names only what is new. It saves the list only after Telegram has confirmed delivery, so a failed message is sent again on the next run.
4. Once per UTC day sends a heartbeat, whether anything has changed or not.

The workflow ([`ibeta_bot.yml`](.github/workflows/ibeta_bot.yml)) commits the three small state files back to the
repository after each run, because every run starts on a clean machine.

### How quickly alerts arrive

The workflow is scheduled every 30 minutes, but GitHub delays or skips scheduled runs when it is busy. Measured on this
repository (40 scheduled runs, 24 Nov to 10 Dec 2026): about **2 to 3 runs a day**, with gaps between **5 and 26 hours**
(median 9 h). Expect alerts within hours, not minutes. If you want them sooner:

- **Run it yourself** from cron or a systemd timer (see [Run it on your own machine](#run-it-on-your-own-machine)).
- **Or start the workflow from outside.** An external scheduler can call the `workflow_dispatch` API as often as you like. It needs a token with `actions:write`.

GitHub also switches off scheduled workflows in a repository with no activity for 60 days. If the runs stop, enable the
workflow again in the **Actions** tab.

## Configuration

Edit the constants at the top of [`ibeta_bot.py`](ibeta_bot.py):

| Constant | What it sets |
|---|---|
| `FEED_SYSTEMS` | the systems you care about (drop `watchOS` if you do not) |
| `MAX_AGE_DAYS` | how old a build may be and still be announced |
| `PUBLIC_BETA_NOTE` | the note about the Public Beta |

The schedule is the `cron:` line in the workflow file.

### Language of the messages

The bot writes in English. For Polish set `IBETA_LANG` to `pl`:

- on GitHub Actions: **Settings → Secrets and variables → Actions → Variables → New repository variable**,
- on your own machine and for the always-on agent: the line `IBETA_LANG=pl` in `.env`.

You can change it at any time. The list of known builds stays the same, so nothing is announced twice.

## Share the alerts with others

Other people can get the alerts without running anything: send them to a **public Telegram channel** that anyone can join.

1. In Telegram create a channel (**New Channel → Public**, pick a `@username`).
2. Make your bot an administrator of it (channel → **Administrators → Add administrator**, with the *Post messages* right).
3. In the repository secrets first set **`ADMIN_CHAT_ID`** to your personal chat ID, then change **`CHAT_ID`** to the channel (`@your_channel` or its numeric `-100...` ID).
4. Run the workflow once from the **Actions** tab. The next new build is posted to the channel.

`ADMIN_CHAT_ID` gets the bot's own messages, the daily heartbeat and "source down" alerts, so subscribers see only new
builds. Leave it unset and everything goes to `CHAT_ID`. If you also run the
[always-on agent](#always-on-agent-for-audioos-and-homeview), put the same `CHAT_ID` and `ADMIN_CHAT_ID` in its `.env`.

## Always-on agent for audioOS and HomeView

Optional. [`ibeta_ipsw.py`](ibeta_ipsw.py) covers the two products that Apple's feed lacks and reads them from
[ipsw.dev](https://ipsw.dev/). That site answers GitHub's servers with a Cloudflare challenge, so this part runs from cron on
a machine that is always on, such as a home server or a small VPS. It keeps its own state files on that machine
(`ibeta_ipsw_*.txt`, ignored by git) and tracks different products than the main bot, so nothing is announced twice. Its
heartbeat is labelled *ipsw.dev agent*, so you can tell the two daily messages apart.

> **Whether it works depends on the machine's IP address.** A home or small VPS address usually passes; the range of a big
> cloud provider may get the same Cloudflare challenge as GitHub. In that case the agent sends one "source down" alert with
> the HTTP status (for example `HTTP 403 (title='Just a moment...')`) and the daily heartbeat says *Failing* until it can read
> the page again.

On the server (Linux, Python 3.12 or newer):

```bash
git clone https://github.com/<you>/iBetaBot.git && cd iBetaBot
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env && chmod 600 .env     # then fill in TELEGRAM_TOKEN and CHAT_ID (same as the repo secrets)

.venv/bin/python ibeta_ipsw.py             # try it once by hand
crontab -e
```

and add this line (every 30 minutes, with a log):

```cron
*/30 * * * * cd /home/you/iBetaBot && .venv/bin/python ibeta_ipsw.py >> /home/you/iBetaBot/ipsw.log 2>&1
```

The `cd` matters, because `.env` is read from the repository folder. A `systemd` timer works just as well. The first run
announces the audioOS and HomeView builds younger than 30 days. Network errors are only written to the log, so look at
`ipsw.log` (and rotate it) if the daily heartbeat stops arriving.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| Nothing arrives | Open the latest run in the **Actions** tab and read its log. `No new releases` is normal between betas. |
| `Telegram API rejected message ... 403` | You have not pressed **Start** in the bot's chat yet, or the bot was removed from the group or channel. |
| `... 400 chat not found` or `401` | Wrong `CHAT_ID`, or a wrong or revoked `TELEGRAM_TOKEN` secret. |
| A "source down" alert | Apple's feed could not be read (the alert names the HTTP status). It comes once per outage; the daily heartbeat says *Failing* until the feed is back. |
| Runs stopped appearing | Scheduled workflows are disabled: forks start that way, and inactive repositories are switched off after 60 days. Enable the workflow again in the **Actions** tab. |

## Privacy

The bot connects to Apple (the releases feed) and to Telegram (to send the messages). The optional agent also reads ipsw.dev.

| Where | What is stored |
|---|---|
| Repository secrets (private) | `TELEGRAM_TOKEN`, `CHAT_ID` and the optional `ADMIN_CHAT_ID`. They are never written to the repository or to the logs. |
| `ibeta_last_state.txt` | Builds already announced (such as `iOS 27.3 beta 2 (24C5049d)`). |
| `ibeta_heartbeat_state.txt` | The date of the last heartbeat. |
| `ibeta_parse_error_flag.txt` | Whether a "source down" alert has already been sent for the current outage. |

Nothing in the repository identifies you or your chat, so a public fork is safe. Telegram does not tell a bot who subscribes to
a channel. Do **not** put the token in a committed file; `.env` is ignored by git.

## Tech stack

- **Language**: Python 3.12 or newer, with `requests`, `urllib3` and `python-dotenv`
- **Tests**: `pytest`
- **Schedule and CI**: GitHub Actions
- **Messages**: Telegram Bot API

## Development

```bash
pip install -r requirements-dev.txt
pytest -v
```

The [`tests/`](tests/) cover both trackers: saved state, retries and source failures, the heartbeat, message formatting, and
the duplicate announcement bug that once reached production. [`tests.yml`](.github/workflows/tests.yml) runs them on every push
to `main` and on every pull request, separately from the bot itself.

Issues and pull requests are welcome. Please run `pytest` first, add a test for new behaviour, and keep the two product lists
(`FEED_SYSTEMS` and `IPSW_SYSTEMS`) separate, so that nothing is announced twice.

## Project status

Active: this repository runs the bot on its own schedule. Alerts come within hours, not minutes, because GitHub does not
start scheduled runs on time.

## License

MIT, see [LICENSE](LICENSE). © Piotr Rosiński
