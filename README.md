# Hidden Message — Telegram bot (облачный) + страница

Страница-картинка лежит на GitHub Pages: https://lopatal066-arch.github.io/hidden-message/

Бот **@enhfotwynsetverytteerbot** работает на **GitHub Actions** (long polling), ПК и VPN не нужны.

## Как работает
- `.github/workflows/bot.yml` запускает `node bot.mjs` каждые 30 минут (cron) и вручную (Actions → hidden-message-bot → Run workflow).
- Один запуск живёт до ~5.5 ч, затем выходит, и cron поднимает новый.
- `bot.mjs` отвечает на любое сообщение (в т.ч. `/start`) фразой «If the king doesn't lead, how can he expect the subordinates to follow?» — та же логика, что и у локального `bot.py`.

## Секрет
`BOT_TOKEN` хранится в Settings → Secrets and variables → Actions.

## Локальный вариант (не нужен для работы)
В папке остались `bot.py`, `bot_runtime.py`, `supervisor.py` — локальный запуск на ПК. Если поднимать его одновременно с облаком, Telegram будет слать `409 Conflict`; автозагрузка со Старта удалена, чтобы они не мешали.
