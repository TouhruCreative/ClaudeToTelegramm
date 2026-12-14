"""Cloud to Telegram. Отправляет сообщение в Telegram: python tg.py "текст сообщения"."""
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MAX_LEN = 4096  # лимит Telegram на одно сообщение


def load_env(path=Path(__file__).with_name(".env")):
    # shortcut: парсер .env без кавычек-экранирования, при усложнении взять python-dotenv
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def split(text, limit=MAX_LEN):
    """Режет текст на части до limit символов: по абзацу, строке, слову."""
    parts = []
    while len(text) > limit:
        for sep in ("\n\n", "\n", " "):
            cut = text.rfind(sep, 0, limit + 1)
            # слишком ранний разрыв дал бы много мелких сообщений
            if cut > limit // 2:
                break
        else:
            cut = limit  # разрывать негде, режем как есть
        parts.append(text[:cut].rstrip())
        text = text[cut:].lstrip("\n ")
    parts.append(text)
    return [p for p in parts if p]


def send(text):
    token = os.environ.get("TG_TOKEN")
    chat_id = os.environ.get("TG_CHAT_ID")
    if not token or not chat_id:
        sys.exit("Задай TG_TOKEN и TG_CHAT_ID в файле .env (см. .env.example)")

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    parts = split(text)
    for number, part in enumerate(parts, 1):
        data = urllib.parse.urlencode({"chat_id": chat_id, "text": part}).encode()
        progress = f"(часть {number} из {len(parts)})"
        try:
            urllib.request.urlopen(url, data, timeout=15)
        except urllib.error.HTTPError as e:
            # в тексте ошибки token не печатаем, только ответ Telegram
            sys.exit(f"Telegram вернул {e.code} {progress}: {e.read().decode(errors='replace')}")
        except urllib.error.URLError as e:
            sys.exit(f"Нет связи с Telegram {progress}: {e.reason}")
        if number < len(parts):
            time.sleep(1)  # Telegram ограничивает частоту сообщений в один чат
    print(f"Отправлено сообщений: {len(parts)}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "-f":
        # длинный текст в командную строку Windows не помещается, берём из файла
        message = Path(args[1]).read_text(encoding="utf-8-sig").strip()
    else:
        message = " ".join(args).strip()
    if not message:
        sys.exit('Использование: python tg.py "текст сообщения"  или  python tg.py -f файл.txt')
    load_env()
    send(message)
