# ⚡ iBetaBot

**Apple beta & RC firmware watchdog - iOS, iPadOS, macOS, tvOS, watchOS & visionOS builds delivered straight to Telegram, no refreshing. · Strażnik nowych wersji beta i RC Apple z powiadomieniami na Telegramie.**

[![Bot status](https://img.shields.io/github/actions/workflow/status/pi0trdotsys/iBetaBot/ibeta_bot.yml?branch=main&label=bot%20status)](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/ibeta_bot.yml)
[![Tests](https://img.shields.io/github/actions/workflow/status/pi0trdotsys/iBetaBot/tests.yml?branch=main&label=tests)](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/github/license/pi0trdotsys/iBetaBot)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/pi0trdotsys/iBetaBot)](https://github.com/pi0trdotsys/iBetaBot/commits/main)
[![OpenSSF Scorecard](https://img.shields.io/ossf-scorecard/github.com/pi0trdotsys/iBetaBot)](https://scorecard.dev/viewer/?uri=github.com/pi0trdotsys/iBetaBot)

What an alert looks like:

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

## Why iBetaBot

No refreshing Apple's release pages, no missed builds, no noise. iBetaBot watches Apple's beta pipeline for you and only speaks up when something actually changes - dependency-light, and running for free on GitHub's own infrastructure.

- 🔭 **Official source** - reads Apple's [developer releases feed](https://developer.apple.com/news/releases/) for new iOS, iPadOS, macOS, tvOS, visionOS and watchOS beta / RC builds. (It used to scrape IPSW.dev, which now blocks GitHub's servers with a Cloudflare challenge.)
- 🎯 **Signal, not spam** - tracks the *full* set of known releases (not just the first entry), so a new build is never missed because of ordering, and each alert names only what is actually new; a transient bad response gets one retry before it counts as a real outage.
- 💬 **Alerts that are a pleasure to read** - banner and one-line summary, builds grouped by version with a stage emoji (🧪 beta · 🏁 RC · 📦 release), a platform emoji per line, monospaced build numbers and short dates. The heartbeat and source-down alerts share the look.
- 🧭 **Public Beta context** - alerts that contain a beta carry a historical note on when the Public Beta typically follows a Developer Beta.
- 🔊 **audioOS & HomeView too** - Apple's feed doesn't carry them, so an optional [always-on agent](#always-on-agent-audioos--homeview) reads them from ipsw.dev.
- 💓 **Honest daily heartbeat** - one quiet ping a day confirms the bot is alive, and it says so loudly if the feed can't be read, instead of claiming everything is fine.
- ☁️ **No server needed** - runs on GitHub Actions, so it keeps working while your machine is off.

## Run your own copy

Each person runs their own copy with their **own** Telegram bot - nothing is shared, and nothing about you is stored anywhere (see [What is stored where](#what-is-stored-where)). About ten minutes:

1. **Create a Telegram bot.** In Telegram open [@BotFather](https://t.me/BotFather), send `/newbot`, follow the prompts, and keep the **token** it gives you.
2. **Find your chat ID.** Open a chat with your new bot and press **Start** (a bot can't message you before that). Then open `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates` in a browser and look for `"chat":{"id":123456789,...}` - that number is your `CHAT_ID`. Do this privately: the URL contains your token. (Shortcut: [@userinfobot](https://t.me/userinfobot) replies with your ID.) For a group or channel the ID is negative (e.g. `-100...`); add the bot to the group, or make it an admin of the channel, first.
3. **Fork this repository** (button at the top right).
4. **Add two secrets** to your fork under **Settings → Secrets and variables → Actions → New repository secret**: `TELEGRAM_TOKEN` and `CHAT_ID`.
5. **Enable Actions on your fork.** GitHub keeps workflows switched off in forks. Open the **Actions** tab, confirm the prompt, and if **iBetaBot** is listed as disabled click **Enable workflow**. Then pick **iBetaBot → Run workflow** once to try it.
6. **Choose how the first run starts.** The repo ships with the maintainer's state files, so a fresh fork only announces builds *newer* than what was recorded at fork time. If you'd rather get the current batch in your first message, empty the known-builds list before the first run (it announces everything from the last 30 days in one message):

   ```bash
   : > ibeta_last_state.txt && git commit -am "Reset state" && git push
   ```

You'll then get a message whenever a new beta / RC appears, and a short heartbeat once per UTC day.

### Timing

The workflow is scheduled every 30 minutes, but GitHub treats scheduled runs as best-effort and queues them under load. Measured on this repository (40 scheduled runs, 24 Nov - 10 Dec 2026): roughly **2-3 runs a day**, gaps between **5 and 26 hours** (median 9 h). Expect alerts within hours, not minutes. If you want it quicker:

- **Self-host it.** `python ibeta_bot.py` is a one-shot script - run it from cron or a systemd timer every 15-30 minutes (see [Running locally](#running-locally)).
- **Or trigger the workflow from outside.** An external scheduler can call the `workflow_dispatch` API (needs a token with `actions:write`) on whatever interval you like.

GitHub also disables scheduled workflows in a repository with no activity for 60 days; if the runs stop, re-enable the workflow in the **Actions** tab.

### Troubleshooting

| Symptom | Likely cause |
|---|---|
| Nothing arrives | Open the latest run in the **Actions** tab and read its log. `No new releases` is normal between betas. |
| `Telegram API rejected message ... 403` | You haven't pressed **Start** in the bot's chat yet (or it was removed from the group / channel). |
| `... 400 chat not found` / `401` | Wrong `CHAT_ID` / wrong or revoked `TELEGRAM_TOKEN` secret. |
| A "source down" alert | Apple's feed couldn't be read (the alert names the HTTP status). It fires once per outage; the daily heartbeat says *Failing* until it recovers. |
| Runs stopped appearing | Scheduled workflows were disabled (forks start disabled; inactive repos are switched off after 60 days) - re-enable in the **Actions** tab. |

## Share the alerts with others

Want other people to get the alerts without each of them hosting anything? Broadcast to a **public Telegram channel**; subscribers just join it.

1. In Telegram create a channel (**New Channel → Public**, pick a `@username`).
2. Make your bot an administrator of it (channel → **Administrators → Add administrator**, with the *Post messages* right).
3. In the repository secrets set **`ADMIN_CHAT_ID`** to your personal chat ID first, then change **`CHAT_ID`** to the channel (`@your_channel`, or its numeric `-100...` ID).
4. Run the workflow once from the **Actions** tab; the next new build is posted to the channel.

`ADMIN_CHAT_ID` is where the bot's own health messages go - the daily heartbeat and "source down" alerts - so subscribers only ever see new releases. Leave it unset and everything goes to `CHAT_ID`, as before. Telegram doesn't tell a bot who subscribes to a channel, so no subscriber data reaches the bot or the repository. If you also run the [always-on agent](#always-on-agent-audioos--homeview), give its `.env` the same `CHAT_ID` and `ADMIN_CHAT_ID`.

## How it works

1. Fetches Apple's releases feed and keeps the beta / RC builds of Apple's operating systems (builds older than 30 days are never announced).
2. Compares them against the full set of previously known builds.
3. On any genuinely new build, sends a Telegram message naming just what's new and updates the state - only after Telegram confirmed delivery, so a failed send is retried on the next run.
4. Once per UTC day, sends a heartbeat regardless of whether anything changed.

The workflow ([`.github/workflows/ibeta_bot.yml`](.github/workflows/ibeta_bot.yml)) commits the three small state files back to the repo after each run so state survives between the ephemeral runners.

## What is stored where

| Where | What |
|---|---|
| Repository secrets (private) | `TELEGRAM_TOKEN`, `CHAT_ID` and the optional `ADMIN_CHAT_ID` - never written to the repo or to logs. |
| `ibeta_last_state.txt` | Identifiers of builds already announced (e.g. `iOS 27.3 beta 2 (24C5049d)`). |
| `ibeta_heartbeat_state.txt` | Date of the last heartbeat. |
| `ibeta_parse_error_flag.txt` | Whether a source-down alert has already been sent for the current outage. |

Nothing identifies you or your chat in the repository, so a public fork is safe. Do **not** put the token in a committed file; `.env` is git-ignored.

## Customising

Edit the constants at the top of [`ibeta_bot.py`](ibeta_bot.py): `FEED_SYSTEMS` (which platforms you care about - drop `watchOS` if you don't), `MAX_AGE_DAYS` (how old a build may be and still be announced), and `PUBLIC_BETA_NOTE`. The schedule is the `cron:` line in the workflow file.

## Always-on agent (audioOS & HomeView)

Optional. [`ibeta_ipsw.py`](ibeta_ipsw.py) covers the two products Apple's feed lacks, using [ipsw.dev](https://ipsw.dev/). ipsw.dev answers GitHub's datacenter IPs with a Cloudflare challenge, so this part runs on a separate always-on machine (a home server, a small VPS) from cron instead of on Actions. It reuses the bot's formatting, Telegram sending, one-alert-per-outage flag and daily heartbeat, but keeps its own **machine-local, git-ignored** state (`ibeta_ipsw_*.txt`), so it never collides with what the workflow commits. The two trackers cover disjoint product lists, so nothing is announced twice. Its heartbeat is labelled *ipsw.dev agent* so you can tell the two daily pings apart.

> **Whether it works depends on the machine's IP.** A home or small-VPS address usually passes; a big cloud provider's range may get the same Cloudflare challenge as GitHub. If so the agent sends one "source down" alert with the HTTP status (e.g. `HTTP 403 (title='Just a moment...')`) and the daily heartbeat says *Failing* until it can read the page again.

On the server (Linux, Python 3.12+):

```bash
git clone https://github.com/<you>/iBetaBot.git && cd iBetaBot
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env && chmod 600 .env     # then fill in TELEGRAM_TOKEN and CHAT_ID (same as the repo secrets)

.venv/bin/python ibeta_ipsw.py             # try it once by hand
crontab -e
```

and add (every 30 minutes, appending to a log):

```cron
*/30 * * * * cd /home/you/iBetaBot && .venv/bin/python ibeta_ipsw.py >> /home/you/iBetaBot/ipsw.log 2>&1
```

`.env` is picked up from the repository directory, so the `cd` matters. A `systemd` timer works just as well. The first run announces whatever audioOS / HomeView builds are younger than 30 days. Network hiccups are logged and skipped without an alert; keep an eye on `ipsw.log` (and rotate it) if the daily heartbeat ever stops arriving.

## Running locally

```bash
git clone https://github.com/<you>/iBetaBot.git
cd iBetaBot
pip install -r requirements.txt
cp .env.example .env     # then fill in TELEGRAM_TOKEN and CHAT_ID

python ibeta_bot.py
```

It's a one-shot script that updates the state files in the working directory - pair it with your own cron / systemd schedule if you'd rather self-host than use GitHub Actions.

## Testing

```bash
pip install -r requirements-dev.txt
pytest -v
```

The [`tests/`](tests/) suite covers both trackers: state persistence, the retry / source-failure handling, heartbeat cadence, message formatting, and - as a standing regression test - the exact duplicate-announcement bug that once shipped in production. A separate [`.github/workflows/tests.yml`](.github/workflows/tests.yml) runs it on every push and pull request, independent of the bot's own scheduled workflow.

## Contributing

Issues and pull requests are welcome. Please run `pytest` first, add a test for new behaviour, and keep the two trackers' product lists (`FEED_SYSTEMS` / `IPSW_SYSTEMS`) disjoint so nothing is announced twice.

## Tech stack

Python 3.12+ with `requests`, `python-dotenv` and `urllib3`; `pytest` for tests; GitHub Actions for scheduling and CI; Telegram Bot API for alerts.

## Project status

Active

## License

MIT - see [LICENSE](LICENSE) © Piotr Rosiński
