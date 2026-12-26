# kuzya-vpn-feed — лента профилей «Кузя VPN»

Публичная подписанная лента живых VPN-профилей для Android-приложения
**Кузя VPN** (`ru.stich.vpn`, форк v2rayNG / Xray-core). Файл обновляется
автоматически: полный прогон раз в сутки в 19:00 и лёгкий дежурный
в 00:00, 05:00, 10:00, 15:00 (UTC+10, Владивосток).

## Что здесь лежит

- `feed.json` — подписанная лента: `version`, `updated_at` (ISO-8601 UTC),
  `profiles[]` (до 50 живых профилей: `vless`, `vmess`, `ss`, `trojan`;
  `rank` 1 = лучший), `signature` (base64 Ed25519).
- `verify.py` — проверка подписи `feed.json` (нужен Python 3 + `cryptography`).

## Зеркала

| Зеркало | URL |
| --- | --- |
| GitHub raw | `https://raw.githubusercontent.com/StichEna/kuzya-vpn-feed/main/feed.json` |
| jsDelivr | `https://cdn.jsdelivr.net/gh/StichEna/kuzya-vpn-feed@main/feed.json` |
| GitHub Pages | `https://stichena.github.io/kuzya-vpn-feed/feed.json` |

## Публичный ключ подписи (Ed25519, raw 32 байта, base64)

```
lTLLBeL7RjYu3enZ3j2/696iF1OKxs1okbEvIt+xy14=
```

Приватный ключ на этой машине не хранится и в репозиторий не попадает.

## Как проверить подпись

```powershell
python verify.py feed.json
# или явно:
python verify.py feed.json lTLLBeL7RjYu3enZ3j2/696iF1OKxs1okbEvIt+xy14=
```

Вручную: взять объект `feed.json` **без поля `signature`**, сериализовать как
`json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")`
и проверить Ed25519-подпись (base64-декодированные 64 байта `signature`)
на этих байтах публичным ключом выше.

## Формат профиля

Ключевые поля `profiles[]`: `scheme`, `host`, `port`, `uuid` (vless/vmess),
`password` (trojan/ss), `method` (ss), `flow`, `net`, `security`, `sni`,
`pbk`, `sid`, `fp`, `path`, `wshost`, `serviceName`, `mode`, `link`
(готовая share-ссылка), `ip` (проверенный выходной IP), `latency_ms`,
`down_kbps`, `catalog` (источник). Пул отбирается по качеству и
разнообразию протоколов/подсетей, профили с долгой историей жизни
в приоритете.
