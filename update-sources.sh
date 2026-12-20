#!/bin/sh -eu
# Обновить mbpoll до новейшего тега upstream (v<версия>).
# Подробности: ../update-upstream-git.sh и README-AFALINA.md.
# Запуск: ./update-sources.sh [-c]   (-c: ещё сборка и выкладка)
G="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
exec "$G/../update-upstream-git.sh" -d "$G" -p v "$@"
