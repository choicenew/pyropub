# VehereGo Rules & Assets Contribution Guide (AGENTS.md)

This guide defines the mandatory rules for humans and AI coding agents contributing JSON dictionaries, brands, extraction patterns, and live-activity status signals for **VehereGo**.

## Core Rules (Zero Tolerance)

1. **100% JSON data-driven — zero hardcoded code rules**:
   - All keywords, trigger phrases, brand aliases, package hints, stage signals, and regex patterns belong in JSON asset files only.
   - Never hardcode brands, languages, city names, or regexes in Dart or Kotlin.
2. **Valid UTF-8 JSON with explicit `type`, `domain`, and `locale`**:
   - Every rule file must parse cleanly with standard `json.load`.
   - Always update the corresponding `manifest.json` when adding a new file or domain.
3. **Avoid false-positive regexes**:
   - Never use bare `\b` immediately after CJK characters (use `(?![A-Za-z])` or explicit punctuation/end-of-string).
   - Keep capture groups explicit: group `1` must contain the exact value to extract (code, distance, stops remaining, ETA, line name, station name).
   - Always test regexes against both positive samples and negative/noise samples (e.g., hotlines, prices, dates, unrelated text).
4. **No copyright-restricted brand logo dumps**:
   - Do not commit third-party trademark PNGs without permission. Use metadata (`slug`, `name`, `aliases`, `package_hints`, `brand_color_hex`) only.
5. **Minimal, focused PRs**:
   - Keep each PR scoped to one country/locale/domain (e.g., `transit/en`, `express/ko`, `system/es`).

## Asset Directories

| Directory | Purpose |
| :--- | :--- |
| `status_signal/system/` | OTP / verification code triggers, loose trigger pattern, code extraction regexes, weather, text progress |
| `status_signal/express/` | Courier & parcel locker lifecycle stages (pending pickup, delivered, picked up) |
| `status_signal/food/` | Food delivery lifecycle stages |
| `status_signal/taxi/` | Ride-hailing lifecycle stages |
| `status_signal/navigation/` | Map navigation distance, direction, instruction, and stage signals |
| `status_signal/transit/` | Metro, subway, light rail, and bus line, next station, stops remaining, ETA, and stage signals |
| `status_signal/vpn/` | VPN connection lifecycle signals |
| `extraction_patterns/` | Pickup / claim code extraction rules and station cleaning rules |
| `service_brands/` & `service_provider/` | Brand and provider catalogs with aliases and package hints |
| `travel/` | Train / flight / bus / ferry ticket recognition rule packs |

## Verification Checklist Before Submitting

Run a quick validation script in Python:

```bash
python3 - <<'EOF'
import json, pathlib, re

for path in sorted(pathlib.Path('.').rglob('*.json')):
    data = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        continue
    for k, v in data.items():
        if k.endswith('_pattern') and isinstance(v, str):
            re.compile(v, re.I)
    for sig in data.get('signals', []):
        if isinstance(sig, dict) and isinstance(sig.get('pattern'), str):
            re.compile(sig['pattern'], re.I)
print('All JSON files and regex patterns compiled cleanly.')
EOF
```

See [SKILL.md](./SKILL.md) for the step-by-step AI contributor workflow and exact JSON templates.
