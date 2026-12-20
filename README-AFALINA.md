# mbpoll: gear-репозиторий для AltLinux (p11)

Пакет `mbpoll`: мастер Modbus из командной строки, RTU (RS-485, RS-232, например ОВЕН АС4) и TCP (шлюзы Hi-Flying HF2211, HF5111A, Elfin EW11A/EE11A, PW21, PE11 в режиме Modbus TCP). Примеры: `mbpoll -m rtu -b 9600 -P none -a 1 -r 1 -c 10 /dev/ttyUSB0`, `mbpoll -m tcp -a 1 -r 1 -c 10 192.168.1.50`.

Upstream: https://github.com/epsilonrt/mbpoll, лицензия GPL-3.0-or-later. Зеркало на GitHub: `antioff/mbpoll` (публичный).

## Как устроен репозиторий

Это клон git upstream (remote `upstream`). Ветка `afalina` начинается с
тега upstream и добавляет только наши файлы:

| Путь | Что это |
|---|---|
| `.gear/rules` | правило `tar: v@version@:.`: архив дерева upstream по тегу |
| `.gear/mbpoll.spec` | spec, подробности в комментариях |
| `.gear/tags/` | список тегов upstream для gear (`gear-store-tags -a`) |
| `update-sources.sh` | обновление до нового тега upstream |
| `README-AFALINA.md` | этот файл |

## Сборка и выкладка

```bash
~/aflinux/git/RPM/build-gear.sh mbpoll
```

Собирает закоммиченное состояние в hasher `~/hasher_p11`, кладёт rpm в
`~/aflinux/repo/x86_64/RPMS.aflinux`, src.rpm в `~/aflinux/repo/srpm`,
пересобирает индексы и пушит ветки и теги на GitHub. Проба без коммита:
`COMMIT=1 ~/aflinux/git/RPM/build-gear.sh mbpoll`.

## Обновление

Автоматически:

```bash
cd ~/aflinux/git/RPM/mbpoll
./update-sources.sh        # только слить новый тег, поправить spec, тег gear
./update-sources.sh -c     # то же и сразу сборка с выкладкой
```

Скрипт (общий `../update-upstream-git.sh`) берёт теги из remote
`upstream`, находит новейший тег `v<версия>`, сливает его в
`afalina`, ставит `Version`, `Release: alt1`, запись changelog,
обновляет `.gear/tags`, делает коммит и тег `<Version>-<Release>`.

Вручную:

```bash
git fetch --tags upstream
git merge --no-ff vНОВАЯ_ВЕРСИЯ
# в .gear/mbpoll.spec: Version, Release: alt1
add_changelog -e "- New version НОВАЯ_ВЕРСИЯ." .gear/mbpoll.spec
gear-store-tags -a
git add -A && gear-commit --no-edit && gear-create-tag
~/aflinux/git/RPM/build-gear.sh mbpoll
```

Правка только упаковки (spec) при той же версии: `Release` +1
(alt2, alt3 ...), `add_changelog`, коммит, `gear-create-tag`, сборка.

## Что встроено и почему

libmodbus берётся системная (`libmodbus-devel` p11, 3.1.10). Встроенная копия libmodbus в upstream используется только под Windows и в пакет не попадает. Встроенный getopt не собирается (в glibc он есть).

Правило: всегда системные библиотеки p11 вместо встроенных копий, где
можно; проверять при каждом обновлении пакета или ветки ALT.
