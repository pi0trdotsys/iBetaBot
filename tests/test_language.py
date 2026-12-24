"""Every message exists in Polish and English, and the language never reaches the state files."""
import ast
import re
from datetime import date
from pathlib import Path
from unittest.mock import patch

import pytest

import ibeta_bot as bot
import ibeta_ipsw as ipsw

SOURCES = [Path(bot.__file__), Path(ipsw.__file__)]
POLISH_LETTERS = re.compile("[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]")
# Words that only the English messages use (without "beta", "build" ids or product names).
ENGLISH = re.compile(r"\b(new|builds?|versions?|running|failing|source|reason|tracking|known|usually|follows|not|can't|releases)\b", re.IGNORECASE)
IOS = ("iOS", "27.0", "beta 5", "24A5390f", "Aug 10, 2026")
MACOS = ("macOS", "26.6.2", "RC", "25G83", "Nov 19, 2025")


@pytest.fixture
def polish(monkeypatch):
    monkeypatch.setenv("IBETA_LANG", "pl")


@pytest.fixture
def files(tmp_path, monkeypatch):
    for name in ("STATE_FILE", "HEARTBEAT_FILE", "PARSE_ERROR_FLAG_FILE"):
        monkeypatch.setattr(bot, name, str(tmp_path / name))


def visible(message):
    return re.sub(r"<[^>]+>|https?://\S+", "", message)


@pytest.mark.parametrize("value, expected", [("", "en"), ("en", "en"), ("de", "en"), ("pl", "pl"), (" PL ", "pl"), ("pl_PL.UTF-8", "pl")])
def test_english_unless_polish_is_picked(monkeypatch, value, expected):
    monkeypatch.setenv("IBETA_LANG", value)
    assert bot.tr("pl", "en") == expected
    monkeypatch.delenv("IBETA_LANG")
    assert bot.tr("pl", "en") == "en"


def test_every_message_text_goes_through_tr():
    """A literal in the functions that write messages is either in tr(), an argument of the log, or not a word."""
    writers = {"send_heartbeat_if_due", "report_source_failure", "build_release_message", "load_feed_entries", "load_cards", "run"}
    for source in SOURCES:
        for function in [n for n in ast.parse(source.read_text(encoding="utf-8")).body if isinstance(n, ast.FunctionDef) and n.name in writers]:
            skipped = {id(function.body[0])} if isinstance(function.body[0], ast.Expr) else set()
            known = {id(x) for n in ast.walk(function) for x in ast.walk(n)
                     if id(n) in skipped or (isinstance(n, ast.Call) and ("tr" == getattr(n.func, "id", "") or getattr(getattr(n.func, "value", None), "id", "") == "logger"))}
            for n in ast.walk(function):
                if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in known:
                    text = visible(n.value).replace("iBETABOT", "").replace("iBetaBot", "").replace("Mozilla", "")
                    assert not re.search(r"[A-Za-z]{3,} [A-Za-z]{2,}", text), f"{source.name}:{n.lineno}: {n.value!r}"


def test_the_english_half_is_english():
    for source in SOURCES:
        for n in ast.walk(ast.parse(source.read_text(encoding="utf-8"))):
            if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "tr" and len(n.args) == 2:
                polish, english = map(ast.unparse, n.args)
                assert polish != english
                assert not POLISH_LETTERS.search(english), english
    assert not POLISH_LETTERS.search(bot.PUBLIC_BETA_NOTE[1])


def test_polish_alert(polish):
    message = visible(bot.build_release_message([IOS, MACOS]))
    assert "nowe wersje Apple" in message and "2 nowe kompilacje · 2 wersje" in message
    assert "iOS · beta 5 · 24A5390f · 10 sie" in message
    assert "Public Beta wychodzi zwykle" in message and "Wydania Apple" in message
    assert not ENGLISH.search(message), message


@pytest.mark.parametrize("count, text", [(1, "1 nowa kompilacja"), (3, "3 nowe kompilacje"), (5, "5 nowych kompilacji"), (12, "12 nowych kompilacji"), (22, "22 nowe kompilacje")])
def test_polish_plurals(polish, count, text):
    assert f"<i>{text}</i>" in bot.build_release_message([("iOS", "27.0", "beta", str(i), "") for i in range(count)])


def test_polish_dates(polish):
    assert bot.short_date("Nov 19, 2026", date(2026, 12, 1)) == "19 lis"
    assert bot.short_date("Nov 19, 2025", date(2026, 12, 1)) == "19 lis 2025"
    assert len(bot.MONTHS_PL) == 12


@pytest.mark.parametrize("failing", [False, True])
def test_polish_health_messages(polish, files, failing):
    sent = []
    bot.save_release_keys({"iOS 27.0 (1)"})
    with patch.object(bot, "send_telegram", side_effect=lambda text, chat_id=None: sent.append(text) or True):
        if failing:
            bot.report_source_failure(bot.tr("lista wydań Apple", "x"), bot.FEED_URL, "HTTP 403")
        bot.send_heartbeat_if_due()
    assert len(sent) == 1 + failing
    for message in sent:
        assert not ENGLISH.search(visible(message)), message


@pytest.mark.parametrize("language", ["pl", "en"])
def test_state_is_the_same_in_both_languages(monkeypatch, files, language):
    monkeypatch.setenv("IBETA_LANG", language)
    with patch.object(bot, "send_telegram", return_value=True):
        bot.announce_new_releases([IOS, MACOS], set())
    assert bot.get_last_state() == "iOS 27.0 beta 5 (24A5390f)\nmacOS 26.6.2 RC (25G83)"
