<div align="center">

# iBetaBot

**Wysyła wiadomość na Telegramie, gdy Apple publikuje nową wersję beta lub RC swoich systemów.**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![Tests](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/tests.yml)
[![Bot status](https://img.shields.io/github/actions/workflow/status/pi0trdotsys/iBetaBot/ibeta_bot.yml?branch=main&label=bot%20status)](https://github.com/pi0trdotsys/iBetaBot/actions/workflows/ibeta_bot.yml)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/iBetaBot)](LICENSE)
[![OpenSSF Scorecard](https://img.shields.io/ossf-scorecard/github.com/pi0trdotsys/iBetaBot)](https://scorecard.dev/viewer/?uri=github.com/pi0trdotsys/iBetaBot)

[**Uruchom własną kopię**](#jak-zacząć) · [Rozwiązywanie problemów](#rozwiązywanie-problemów) · [Zgłoś problem](https://github.com/pi0trdotsys/iBetaBot/issues)

</div>

Dla każdego, kto chce wiedzieć o nowych wersjach iOS, iPadOS, macOS, tvOS, visionOS i watchOS bez odświeżania stron Apple.
iBetaBot sprawdza je za ciebie i odzywa się tylko wtedy, gdy coś się zmieniło. Działa za darmo na GitHub Actions, więc nie
potrzebujesz serwera, a komputer może być wyłączony.

Tak wygląda powiadomienie po [ustawieniu polskiego](#język-wiadomości):

```
━━━━━━━━━━━━━━━━━━━━━━
🍎 iBETABOT · nowe wersje Apple
━━━━━━━━━━━━━━━━━━━━━━
6 nowych kompilacji

🧪 27.3
   📱 iOS · beta 2 v2 · 24C5049f · 19 lis
   📲 iPadOS · beta 2 v2 · 24C5049f · 19 lis
   💻 macOS · beta 2 · 26C5047e · 16 lis
   📺 tvOS · beta 2 · 24K5298d · 16 lis
   🥽 visionOS · beta 2 · 24N5298d · 16 lis
   ⌚ watchOS · beta 2 · 24S5296d · 16 lis

ℹ️ Public Beta wychodzi zwykle w okolicach Developer Beta 3 ...
🔗 Wydania Apple
```

## Funkcje

- **Oficjalne źródło**: czyta [kanał wydań dla deweloperów](https://developer.apple.com/news/releases/) Apple. Wcześniej czytał ipsw.dev, ale ta strona zatrzymuje dziś serwery GitHuba weryfikacją Cloudflare.
- **Nic nie umyka**: pamięta wszystkie znane wersje, a nie tylko najnowszą, więc kolejność w kanale nie ma znaczenia.
- **Bez powtórek**: powiadomienie wymienia tylko nowości, a wersja liczy się jako ogłoszona dopiero wtedy, gdy Telegram potwierdzi dostarczenie.
- **Czytelne powiadomienia**: kompilacje są pogrupowane według wersji, z oznaczeniem etapu (🧪 beta, 🏁 RC, 📦 inne), ikoną systemu, numerem kompilacji i krótką datą.
- **Kiedy Public Beta**: powiadomienie z wersją beta podaje, kiedy zwykle pojawiała się po niej publiczna beta.
- **Uczciwy codzienny sygnał**: jedna krótka wiadomość dziennie mówi, że bot działa, albo wprost, że nie może odczytać kanału.
- **Jedno ostrzeżenie na awarię**: po złej odpowiedzi bot próbuje jeszcze raz, a jeśli źródło naprawdę nie działa, dowiesz się o tym raz.
- **Także audioOS i HomeView**: kanał Apple ich nie podaje, więc opcjonalny [agent na twoim komputerze](#stale-działający-agent-dla-audioos-i-homeview) czyta je z ipsw.dev.

## Jak zacząć

### Instalacja

Każdy uruchamia własną kopię z **własnym** botem na Telegramie. Nic nie jest współdzielone, a w repozytorium nie zapisują się
żadne dane o tobie (zobacz [Prywatność](#prywatność)). Zajmie to około dziesięciu minut.

1. **Załóż bota na Telegramie.** Otwórz [@BotFather](https://t.me/BotFather), wyślij `/newbot`, odpowiedz na pytania i zachowaj **token**, który dostaniesz.
2. **Znajdź swój identyfikator czatu.** Otwórz czat z nowym botem i naciśnij **Start** (wcześniej bot nie może do ciebie napisać). Potem otwórz w przeglądarce `https://api.telegram.org/bot<TWÓJ_TOKEN>/getUpdates` i poszukaj `"chat":{"id":123456789,...}`. Ta liczba to twój `CHAT_ID`. Zrób to bez świadków: adres zawiera token. Na skróty: [@userinfobot](https://t.me/userinfobot) odpowiada twoim identyfikatorem. Grupa lub kanał ma identyfikator ujemny (na przykład `-100...`); najpierw dodaj bota do grupy albo zrób go administratorem kanału.
3. **Zrób fork tego repozytorium** (przycisk w prawym górnym rogu).
4. **Dodaj w forku dwa sekrety** w **Settings → Secrets and variables → Actions → New repository secret**: `TELEGRAM_TOKEN` i `CHAT_ID`.
5. **Włącz Actions w forku.** GitHub domyślnie wyłącza workflow w forkach. Otwórz zakładkę **Actions**, potwierdź pytanie, a jeśli **iBetaBot** jest wyłączony, kliknij **Enable workflow**. Potem raz uruchom go na próbę: **iBetaBot → Run workflow**.
6. **Wybierz, od czego zacznie.** Repozytorium zawiera listę wersji znanych autorowi, więc świeży fork ogłasza tylko *nowsze*. Jeśli wolisz dostać bieżący zestaw już w pierwszej wiadomości, opróżnij listę przed pierwszym uruchomieniem. Bot wyśle wtedy w jednej wiadomości wszystko z ostatnich 30 dni:

   ```bash
   : > ibeta_last_state.txt && git commit -am "Reset state" && git push
   ```

Od tej pory dostajesz wiadomość o każdej nowej wersji beta lub RC oraz krótki sygnał raz na dobę (według czasu UTC).

### Uruchomienie na własnym komputerze

```bash
git clone https://github.com/<ty>/iBetaBot.git
cd iBetaBot
pip install -r requirements.txt
cp .env.example .env     # potem wpisz TELEGRAM_TOKEN i CHAT_ID

python ibeta_bot.py
```

Skrypt sprawdza raz, zapisuje swój stan w plikach w tym samym folderze i kończy pracę. Jeśli wolisz nie używać GitHub
Actions, uruchamiaj go z crona albo timera systemd co 15–30 minut.

## Jak to działa

1. Pobiera kanał wydań Apple i zostawia wersje beta i RC systemów Apple. Wersji starszych niż 30 dni nigdy nie ogłasza.
2. Porównuje je z pełną listą wersji, które już zna.
3. Jeśli jest nowa, wysyła wiadomość, która wymienia tylko nowości. Listę zapisuje dopiero wtedy, gdy Telegram potwierdzi dostarczenie, więc nieudana wiadomość pójdzie jeszcze raz przy następnym uruchomieniu.
4. Raz na dobę (UTC) wysyła sygnał, że działa, niezależnie od tego, czy coś się zmieniło.

Workflow ([`ibeta_bot.yml`](.github/workflows/ibeta_bot.yml)) po każdym uruchomieniu zapisuje trzy małe pliki stanu
z powrotem w repozytorium, bo każde uruchomienie zaczyna na czystej maszynie.

### Jak szybko przychodzą powiadomienia

Workflow jest zaplanowany co 30 minut, ale GitHub opóźnia lub pomija zaplanowane uruchomienia, gdy jest obciążony. Pomiar
w tym repozytorium (40 zaplanowanych uruchomień, od 24 listopada do 10 grudnia 2026): około **2–3 uruchomień dziennie**,
z przerwami od **5 do 26 godzin** (mediana 9 godzin). Powiadomienia przychodzą więc w ciągu godzin, a nie minut. Jeśli chcesz szybciej:

- **Uruchamiaj bota samodzielnie** z crona albo timera systemd (zobacz [Uruchomienie na własnym komputerze](#uruchomienie-na-własnym-komputerze)).
- **Albo uruchamiaj workflow z zewnątrz.** Zewnętrzny harmonogram może wywoływać API `workflow_dispatch` tak często, jak chcesz. Potrzebuje tokena z uprawnieniem `actions:write`.

GitHub wyłącza też zaplanowane workflow w repozytorium, w którym przez 60 dni nic się nie działo. Jeśli uruchomienia
ustaną, włącz workflow ponownie w zakładce **Actions**.

## Konfiguracja

Zmień stałe na początku pliku [`ibeta_bot.py`](ibeta_bot.py):

| Stała | Co ustawia |
|---|---|
| `FEED_SYSTEMS` | systemy, które cię interesują (usuń `watchOS`, jeśli go nie potrzebujesz) |
| `MAX_AGE_DAYS` | ile dni może mieć wersja, żeby bot ją jeszcze ogłosił |
| `PUBLIC_BETA_NOTE` | dopisek o publicznej becie |

Harmonogram to wiersz `cron:` w pliku workflow.

### Język wiadomości

Bot pisze domyślnie po angielsku. Polski włącza `IBETA_LANG` z wartością `pl`:

- w GitHub Actions: **Settings → Secrets and variables → Actions → Variables → New repository variable**,
- na własnym komputerze i w stale działającym agencie: linia `IBETA_LANG=pl` w pliku `.env`.

Możesz to zmienić w każdej chwili. Lista znanych wersji zostaje ta sama, więc nic nie zostanie ogłoszone drugi raz.

## Powiadomienia dla innych

Inni mogą dostawać powiadomienia bez uruchamiania czegokolwiek: wysyłaj je na **publiczny kanał na Telegramie**, do którego każdy
może dołączyć.

1. Utwórz kanał w Telegramie (**Nowy kanał → Publiczny**, wybierz `@nazwę`).
2. Zrób swojego bota administratorem kanału (kanał → **Administratorzy → Dodaj administratora**, z prawem *publikowania wiadomości*).
3. W sekretach repozytorium najpierw ustaw **`ADMIN_CHAT_ID`** na swój prywatny identyfikator czatu, a potem zmień **`CHAT_ID`** na kanał (`@twój_kanał` albo jego numer `-100...`).
4. Uruchom raz workflow w zakładce **Actions**. Następna nowa wersja trafi już na kanał.

Na `ADMIN_CHAT_ID` trafiają wiadomości o samym bocie, czyli codzienny sygnał i ostrzeżenia o niedziałającym źródle, więc
subskrybenci widzą tylko nowe wersje. Bez tej wartości wszystko idzie na `CHAT_ID`. Jeśli używasz też
[stale działającego agenta](#stale-działający-agent-dla-audioos-i-homeview), wpisz te same `CHAT_ID` i `ADMIN_CHAT_ID` do jego pliku `.env`.

## Stale działający agent dla audioOS i HomeView

Opcjonalny. [`ibeta_ipsw.py`](ibeta_ipsw.py) obsługuje dwa produkty, których nie ma w kanale Apple, i czyta je
z [ipsw.dev](https://ipsw.dev/). Ta strona odpowiada serwerom GitHuba weryfikacją Cloudflare, dlatego ta część działa z crona
na komputerze, który jest stale włączony, na przykład na domowym serwerze albo małym VPS-ie. Ma własne pliki stanu na tej
maszynie (`ibeta_ipsw_*.txt`, pomijane przez git) i śledzi inne produkty niż główny bot, więc nic nie jest ogłaszane dwa razy.
Jego codzienny sygnał jest podpisany *ipsw.dev agent*, żeby dało się odróżnić obie wiadomości.

> **To, czy zadziała, zależy od adresu IP maszyny.** Adres domowy albo małego VPS-a zwykle przechodzi, a zakres dużego dostawcy
> chmury może dostać tę samą weryfikację Cloudflare co GitHub. Wtedy agent wysyła jedno ostrzeżenie z kodem HTTP (na przykład
> `HTTP 403 (title='Just a moment...')`), a codzienny sygnał mówi *Failing*, dopóki strona znów nie da się odczytać.

Na serwerze (Linux, Python 3.12 lub nowszy):

```bash
git clone https://github.com/<ty>/iBetaBot.git && cd iBetaBot
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env && chmod 600 .env     # potem wpisz TELEGRAM_TOKEN i CHAT_ID (te same co w sekretach repozytorium)

.venv/bin/python ibeta_ipsw.py             # uruchom raz ręcznie na próbę
crontab -e
```

i dodaj wiersz (co 30 minut, z zapisem do dziennika):

```cron
*/30 * * * * cd /home/ty/iBetaBot && .venv/bin/python ibeta_ipsw.py >> /home/ty/iBetaBot/ipsw.log 2>&1
```

`cd` jest ważne, bo `.env` jest czytany z folderu repozytorium. Timer `systemd` sprawdzi się równie dobrze. Pierwsze uruchomienie
ogłasza wersje audioOS i HomeView młodsze niż 30 dni. Błędy sieci trafiają tylko do dziennika, więc zajrzyj do `ipsw.log`
(i pamiętaj o jego rotacji), jeśli codzienny sygnał przestanie przychodzić.

## Rozwiązywanie problemów

| Objaw | Prawdopodobna przyczyna |
|---|---|
| Nic nie przychodzi | Otwórz ostatnie uruchomienie w zakładce **Actions** i przeczytaj dziennik. `No new releases` między betami jest normalne. |
| `Telegram API rejected message ... 403` | Nie naciśnięto jeszcze **Start** w czacie z botem albo bot został usunięty z grupy lub kanału. |
| `... 400 chat not found` albo `401` | Zły `CHAT_ID` albo zły lub unieważniony sekret `TELEGRAM_TOKEN`. |
| Ostrzeżenie „source down” | Nie udało się odczytać kanału Apple (ostrzeżenie podaje kod HTTP). Przychodzi raz na awarię; codzienny sygnał mówi *Failing*, dopóki kanał nie wróci. |
| Uruchomienia się skończyły | Zaplanowane workflow są wyłączone: forki tak zaczynają, a nieaktywne repozytoria są wyłączane po 60 dniach. Włącz workflow ponownie w zakładce **Actions**. |

## Prywatność

Bot łączy się z Apple (kanał wydań) i z Telegramem (wysyłanie wiadomości). Opcjonalny agent czyta też ipsw.dev.

| Gdzie | Co jest zapisane |
|---|---|
| Sekrety repozytorium (prywatne) | `TELEGRAM_TOKEN`, `CHAT_ID` i opcjonalny `ADMIN_CHAT_ID`. Nigdy nie trafiają do repozytorium ani do dzienników. |
| `ibeta_last_state.txt` | Wersje już ogłoszone (na przykład `iOS 27.3 beta 2 (24C5049d)`). |
| `ibeta_heartbeat_state.txt` | Data ostatniego codziennego sygnału. |
| `ibeta_parse_error_flag.txt` | Czy w tej awarii wysłano już ostrzeżenie o niedziałającym źródle. |

Nic w repozytorium nie wskazuje na ciebie ani twój czat, więc publiczny fork jest bezpieczny. Telegram nie mówi botowi, kto
subskrybuje kanał. **Nie** wpisuj tokena do pliku, który trafia do repozytorium; `.env` jest pomijany przez git.

## Technologie

- **Język**: Python 3.12 lub nowszy, z bibliotekami `requests`, `urllib3` i `python-dotenv`
- **Testy**: `pytest`
- **Harmonogram i CI**: GitHub Actions
- **Wiadomości**: Telegram Bot API

## Dla deweloperów

```bash
pip install -r requirements-dev.txt
pytest -v
```

[`tests/`](tests/) sprawdzają oba programy: zapisany stan, ponowne próby i awarie źródła, codzienny sygnał, wygląd wiadomości
oraz błąd z podwójnym ogłoszeniem, który kiedyś trafił do działającej wersji. [`tests.yml`](.github/workflows/tests.yml) uruchamia je
przy każdej zmianie na `main` i w każdym pull requeście, niezależnie od samego bota.

Zgłoszenia i pull requesty są mile widziane. Najpierw uruchom `pytest`, do nowej funkcji dopisz test i pilnuj, żeby obie listy
produktów (`FEED_SYSTEMS` i `IPSW_SYSTEMS`) się nie pokrywały, bo wtedy nic nie zostanie ogłoszone dwa razy.

## Status projektu

Projekt jest aktywny: to repozytorium uruchamia bota według własnego harmonogramu. Powiadomienia przychodzą w ciągu godzin,
a nie minut, bo GitHub nie uruchamia zaplanowanych zadań na czas.

## Licencja

MIT, zobacz [LICENSE](LICENSE). © Piotr Rosiński
