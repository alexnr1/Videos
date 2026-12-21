cd "$(dirname "$0")"; mkdir -p out
python3 caps.py >/dev/null && cat engine_top.js helpers.js story.js engine_bot.js > ep.js && python3 page.py
