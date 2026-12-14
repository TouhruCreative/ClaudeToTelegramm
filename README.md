# Cloud to Telegram

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-26A5E4?logo=telegram&logoColor=white)
![Claude](https://img.shields.io/badge/Claude-D97757?logo=claude&logoColor=white)

Минимальный Telegram-бот для отправки сообщений себе из командной строки.
Один файл, без зависимостей: нужен только Python 3.8+.

```cmd
python tg.py "Привет из cmd"
```

## Установка

### 1. Создай бота

1. В Telegram открой [@BotFather](https://t.me/BotFather) и отправь `/newbot`.
2. Придумай имя и username (должен заканчиваться на `bot`).
3. Скопируй **token**, который пришлёт BotFather.
4. Открой своего бота и отправь ему `/start`. Без этого бот не сможет писать тебе первым.

### 2. Узнай свой `chat_id`

Открой в браузере (подставь свой token):

```
https://api.telegram.org/bot<TOKEN>/getUpdates
```

В JSON найди `"chat":{"id": 123456789, ...}`. Это число и есть `chat_id`.
Если ответ пустой (`"result":[]`), отправь боту любое сообщение и обнови страницу.

### 3. Настрой конфиг

```cmd
copy .env.example .env
```

Открой `.env` и впиши свои значения:

```
TG_TOKEN=123456789:ABC...
TG_CHAT_ID=123456789
```

Файл `.env` добавлен в `.gitignore`, поэтому в GitHub token не попадёт.

## Использование

```cmd
python tg.py "Текст сообщения"
```

Кавычки нужны, если в тексте есть пробелы и спецсимволы.

Длинный или многострочный текст сохрани в файл (UTF-8) и передай через `-f`:

```cmd
python tg.py -f message.txt
```

Лимит Telegram: 4096 символов на сообщение. Текст длиннее скрипт сам разделит на несколько сообщений, по возможности по абзацам или строкам.

## Скилл для Claude Code (работает во всех проектах)

После установки в любом проекте можно написать «отправь в тг: созвон в 19:00».

1. Склонируй репозиторий в папку личных скиллов.

   Windows (PowerShell):

   ```powershell
   git clone https://github.com/TouhruCreative/ClaudeToTelegramm.git "$HOME\.claude\skills\tg"
   ```

   macOS и Linux:

   ```bash
   git clone https://github.com/TouhruCreative/ClaudeToTelegramm.git ~/.claude/skills/tg
   ```

2. В этой папке скопируй `.env.example` в `.env` и впиши **свой** token и `chat_id` (шаги 1–3 из раздела «Установка»).
3. Открой новый чат в Claude Code.

Обновить скилл: `git pull` в той же папке. Файл `.env` при этом не изменится.

У каждого должен быть свой бот. Не передавай никому свой token и `.env`.
Скилл работает только в Claude Code на твоём компьютере, не в облачных сессиях.

## Использование через подключённую папку

Без установки скилла. Идея: ты пишешь Claude «отправь мне это в Telegram», а он запускает `tg.py` на твоём компьютере.

1. В Claude desktop app открой чат и выбери **Add folder** в меню **+**.
2. Подключи папку с этим проектом (где лежит `tg.py` и `.env`).
3. Напиши Claude, например: «Отправь мне в Telegram: созвон в 19:00». Он выполнит `python tg.py "созвон в 19:00"`.

Условия: Claude desktop app открыт и онлайн, компьютер включён.

> Claude сможет прочитать `.env` в подключённой папке, потому что это обычный файл.
> Используй отдельного бота только для этого и не публикуй `.env`.

## Загрузка в GitHub

```cmd
git init
git add .
git commit -m "Add Cloud to Telegram"
git branch -M main
git remote add origin git@github.com:<username>/cloud-to-telegram.git
git push -u origin main
```

Перед `git add .` проверь, что `.env` не попадёт в коммит: `git status` не должен его показывать.
Если token случайно попал в репозиторий, сразу отзови его в @BotFather (`/revoke`) и выпусти новый.

## Структура

```
cloud-to-telegram/
├── tg.py           # скрипт отправки
├── SKILL.md        # скилл для Claude Code
├── .env.example    # шаблон конфига
├── .env            # твой реальный конфиг (не в git)
├── .gitignore
└── README.md
```

## Ошибки

| Сообщение | Причина |
|---|---|
| `Задай TG_TOKEN и TG_CHAT_ID...` | нет `.env` или он пустой |
| `Telegram вернул 401` | неверный token |
| `Telegram вернул 400: chat not found` | неверный `chat_id` или не отправлено `/start` боту |
| `Нет связи с Telegram` | нет интернета или Telegram заблокирован у провайдера (нужен VPN) |
