# TODO

Срез backlog: 2026-12-14. Последний релиз — 1.7.0. Провайдер перенесён из ядра
Music Assistant в Community Catalog (upstream PR #8852, admission PR #151);
этот репозиторий — источник истины, синхронизация и reverse-sync с ядром
отключены.

## Приоритеты

1. **#328 — вписывание фоновой обложки в 16:9.** MSX растягивает квадратную
   обложку на весь экран, включая QR в Party-режиме. Нужно реализовать
   композитор фона 16:9 (переиспользуя fetch/cache/allowlist из `party.py`),
   добавить endpoint без QR, подключить его в `mappers.py` и WebSocket `play`,
   покрыть тестами и проверить на реальном TV. Открытый вопрос: делать
   вписывание поведением по умолчанию или отдельной настройкой.
2. **#300 — core-миграция устаревшего `output_format`.** В ядре MA
   `LEGACY_MSX_BRIDGE_KEYS` всё ещё не удаляет `output_format`, а миграция
   помечена `TODO: remove after 2.12 release`. Нужно решение мейнтейнера:
   подготовить небольшой upstream PR ядра с тестами до удаления миграции или
   закрыть задачу как won't-fix. Прямой upstream PR из этого репозитория
   политикой не открывается.
3. **Community Catalog.** CI-проверка `catalog.yml` должна проходить на PR и
   релизах; версия каталога обновляется автоматически из `VERSION`.
4. **Совместимость с MA 2.11+.** Держать `PlayerProtocol` и аудио-пайплайн
   совместимыми с текущим `music-assistant/server@dev`; `upstream-compat`
   проверяет провайдер в изолированном MA-дереве, игнорируя хук
   `check_moved_providers` для перенесённого провайдера.
5. **Стабильность релиза.** После merge изменений убедиться, что Pipeline и
   Upstream Compatibility зелёные, а инциденты `incident:ci` не копятся.

## Реализовано

- Релиз 1.7.0 и переход на MA 2.11 `PlayerProtocol`, переводы Lokalise,
  обновлённые иконки и `manifest.json` для Community Catalog.
- Перенос `msx_bridge` в Community Catalog (upstream #8852, catalog #151);
  отключены server sync, reverse-sync radar и backport wrappers.
- Upstream server PR #5868 и documentation PR #1112 влиты.
- Быстрая остановка: WebSocket stop, закрытие MSX player и отмена потоков.
- Bidirectional pause/resume, position reports и native seek между MA и MSX.
- Queue-backed native playback, поиск, библиотека и Party QR на MSX pages.
- Universal Groups вместо provider-managed grouping и shared buffers.
- MA Streamserver redirect по умолчанию, independent proxy как fallback.
- Browser kiosk и Sendspin web client удалены из этого provider; исторические
  kiosk/SPA планы не являются активными задачами MSX Bridge.

## Требует проверки на устройствах

- Повторить актуальный playback на Samsung Tizen и Xbox: естественные
  переходы, Repeat Off/One/All, next/previous и выбор одинаковых URI.
- Pause/resume/seek и reconnect на поддерживаемых Smart TV/MSX версиях.
- Seek во время паузы и непрерывный 30-минутный прогон.
- Universal Group flow playback, radio/live sources и совместимость
  Content-Length профилей. Точность синхронизации HTTP-клиентов должна
  измеряться на устройствах; Universal Groups не доказывают её автоматически.
- Pixel 8/MSX 0.1.165 evidence от 2026-10-11 относится к прежнему MA head
  и не заменяет проверки сегодняшнего upstream или других платформ.
- Проверка исправления #328 (16:9 фон) на Fire TV и других 16:9 телевизорах.

## Возможные дальнейшие функции

Lyrics, visualizations и sleep timer для native MSX остаются идеями.
Начинать их после стабилизации текущего playback, по отдельной feature spec
и с подтверждёнными пользовательскими сценариями.
