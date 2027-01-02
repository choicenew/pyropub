---
name: veherego-json-rule-authoring
description: Author, test, and validate 100% JSON data-driven status signals, OTP rules, pickup code extraction patterns, navigation rules, and metro/bus transit rules for VehereGo.
---

# VehereGo JSON Rule Authoring Skill

Use this skill whenever adding or improving a country, language, brand, courier, delivery, navigation, transit (metro/bus), or OTP rule pack for VehereGo.

## Step-by-Step Workflow

1. **Identify the target domain and locale**:
   - Use standard BCP-47 locale tags (`en`, `zh-Hans`, `zh-Hant`, `ja`, `ko`, `ru`, `pt`, `pt-BR`, `es`, etc.).
   - Check the existing domain folder first (`status_signal/<domain>/` or `extraction_patterns/<domain>/`) to reuse conventions.
2. **Copy the minimal schema template below** (never hardcode business rules in Dart or Kotlin).
3. **Register the new file** in the folder's `manifest.json` (and in `status_signal/manifest.json` if adding a new domain).
4. **Verify with Python**:
   - Parse every modified JSON file with `json.loads`.
   - Compile every regex with `re.compile(..., re.I)`.
   - Run at least **3 positive** real-world message samples and **2 negative** samples (hotline numbers, prices, timestamps, marketing text).
5. **Summarize exact matches** in the PR description (sample input → extracted fields).

## Template: `status_signal_transit_<locale>.json`

```json
{
  "type": "status_signal",
  "domain": "transit",
  "locale": "en",
  "max_stage": 4,
  "ongoing_stages": [1, 2, 3],
  "package_hints": ["google.android.apps.maps", "citymapper", "moovit", "transit"],
  "text_triggers": ["metro", "subway", "bus", "next stop", "stops", "station"],
  "signals": [
    { "stage": 4, "pattern": "(arrived at destination|trip ended|get off now)" },
    { "stage": 3, "pattern": "(arriving soon|\\b1\\s+stop\\s+(?:left|away|remaining))" },
    { "stage": 2, "pattern": "(next stop|\\b\\d{1,2}\\s+stops?\\s+(?:left|away|remaining))" },
    { "stage": 1, "pattern": "(walk to|waiting at|platform|arriving in\\s+\\d+\\s*min)" }
  ],
  "transit_line_pattern": "((?:line|route|bus|metro|subway)\\s+[A-Z0-9-]{1,6})",
  "transit_direction_pattern": "(?:towards|toward)\\s+([A-Za-z0-9 .'-]{2,24})",
  "transit_next_station_pattern": "(?:next stop|arriving at)[:\\s]+([A-Za-z0-9 .'-]{2,24}?)(?:\\s*(?:,|\\.|;|$))",
  "transit_stops_remaining_pattern": "(\\d{1,2})\\s+stops?\\s+(?:left|away|remaining)",
  "transit_eta_pattern": "(?:in|eta)?\\s*(\\d{1,3})\\s*min(?:ute)?s?",
  "transit_progress_stops_suffix": "stp",
  "transit_progress_eta_suffix": "min",
  "status_labels": {
    "1": "Walk / Wait",
    "2": "In Transit",
    "3": "Get Off Soon",
    "4": "Arrived"
  }
}
```

## Template: `status_signal_system_<locale>.json` (OTP Section)

```json
{
  "type": "status_signal",
  "domain": "system",
  "locale": "en",
  "otp": {
    "strong_triggers": ["verification code", "otp", "security code", "passcode", "2fa"],
    "loose_trigger_pattern": "(?:\\bcode\\b|\\botp\\b|\\bpasscode\\b)\\s*[:#-]?\\s*\\d(?:[\\s-]?\\d){3,7}",
    "code_patterns": [
      "(?:\\bcode\\b|\\botp\\b|\\bpasscode\\b)[^\\d\\n]{0,80}(\\d(?:[\\s-]?\\d){3,7})(?!\\d)",
      "(?<!\\S)(\\d{4,8})(?!\\d)"
    ]
  }
}
```

## Common Pitfalls

- Do **not** use `\b` directly after CJK characters (`米\b` fails before Chinese text; use `(?![A-Za-z])`).
- Keep `code_patterns` ordered from most specific (anchored near trigger words) to most general fallback.
- Never include real personal phone numbers, names, or private SMS messages in test samples.
