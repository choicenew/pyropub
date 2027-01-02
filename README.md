# PyroPub - Pyro Studio App Portal & Distribution Hub

Official repository hosting GitHub Pages landing sites, CI/CD multi-platform release automation, and Store listing assets for Pyro Studio applications.

---

## 📱 Web Landing Sites (GitHub Pages)

| Application | Live GitHub Pages Site | Description |
| :--- | :--- | :--- |
| **App Navigation Portal** | [Portal Web Link](https://choicenew.github.io/pyropub/nav/index.html) | Central Ecosystem Directory |
| **PyroScan** | [PyroScan Web Link](https://choicenew.github.io/pyropub/pyroscan/index.html) | Cross-Platform Book & Document Scanner (Live Preview, OpenScanner GPL-3.0 Filters, `rustpdf` + `paperbat` MIT Rust PDF Engines) |
| **VehereGo** | [VehereGo Web Link](https://choicenew.github.io/pyropub/veherego/index.html) | Status Bar Island, Parcel OCR & PKPass Wallet |
| **PyroMagma Academic** | [PyroMagma Academic Link](https://choicenew.github.io/pyropub/pyromagma/index.html) | AI Literature Reader & Paper RAG Q&A |
| **PyroMagma Reader** | [PyroMagma Reader Link](https://choicenew.github.io/pyropub/pyromagma/reader.html) | Legado Alternative, Free Novel/Manga AI Reader |
| **YourCallYourRule** | [YourCallYourRule Link](https://choicenew.github.io/pyropub/yourcallyourrule/index.html) | Smart Call & SMS Blocker Firewall |

---

## 📸 PyroScan Preview

| Scanner (Manual / Auto) | Archival Receipt Card | PDF Studio (Rust) |
| :---: | :---: | :---: |
| ![PyroScan Scanner](pyroscan/screenshots/02_scanner_manual.png) | ![PyroScan Receipt Card](pyroscan/screenshots/05_receipt_share_card.png) | ![PyroScan PDF Studio](pyroscan/screenshots/06_pdf_studio.png) |

---

## 📢 VehereGo Internal Beta Testing

- **Step 1:** [Join Google Group Community](https://groups.google.com/g/pyroapp/members)
- **Step 2:** [Download via Google Play Beta Track](https://play.google.com/apps/testing/com.mypyro.veherego)
- **Desktop v1.2.0 Release (Windows x64 / ARM64 / macOS / Linux):** [GitHub Release v1.2.0](https://github.com/choicenew/veherego/releases/tag/v1.2.0)

### VehereGo Desktop 5-Tab &amp; Subscription Store Preview (Linux x64 Release · 68/68 Tests Passed)

| Live | Pickup | Rules |
| :---: | :---: | :---: |
| ![Live](veherego/screenshots/linux_tab_live.png) | ![Pickup](veherego/screenshots/linux_tab_pickup.png) | ![Rules](veherego/screenshots/linux_tab_rules.png) |

| Scan (AI) | Settings | Subscription Store |
| :---: | :---: | :---: |
| ![Scan](veherego/screenshots/linux_tab_engines.png) | ![Settings](veherego/screenshots/linux_tab_settings.png) | ![Store](veherego/screenshots/linux_store_loaded.png) |

### VehereGo Mobile 5-Tab Preview (420&times;840)

| Live | Pickup | Rules | Scan | Settings |
| :---: | :---: | :---: | :---: | :---: |
| ![Mobile Live](veherego/screenshots/mobile_tab_live.png) | ![Mobile Pickup](veherego/screenshots/mobile_tab_pickup.png) | ![Mobile Rules](veherego/screenshots/mobile_tab_rules.png) | ![Mobile Scan](veherego/screenshots/mobile_tab_engines.png) | ![Mobile Settings](veherego/screenshots/mobile_tab_settings.png) |

### VehereGo Standalone Ticket Passes &amp; Recap Poster (2x Golden Tests · 4/4 Passed)

| Pickup Pass | 3D Flip QR | Picked Stamp | Recap Poster | Boarding Pass |
| :---: | :---: | :---: | :---: | :---: |
| ![Pickup Pass](veherego/screenshots/ticketcher_pickup_pass_front.png) | ![QR Back](veherego/screenshots/ticketcher_pickup_pass_back.png) | ![Picked Stamp](veherego/screenshots/ticketcher_pickup_pass_used.png) | ![Recap Poster](veherego/screenshots/ticketcher_pickup_recap_poster.png) | ![Boarding Pass](veherego/screenshots/ticketcher_travel_boarding_pass.png) |

---

## ⚙️ Repository Structure

- `nav/` - Ecosystem Directory landing page
- `pyroscan/` - PyroScan landing site and real UI screenshots
- `veherego/` - VehereGo landing site and privacy policy
- `pyromagma/` - PyroMagma Academic and Reader landing sites
- `yourcallyourrule/` - YourCallYourRule landing site
- `llms.txt` & `llms-full.txt` - AI indexing specifications
- `sitemap.xml` & `robots.txt` - Web search engine sitemap and directives
- `.github/workflows/` - Multi-platform CI/CD release & store listing sync workflows

---

## PyroMagma Linux Screenshots

| Dynamic Feed | My Bookshelf | Explore |
| :---: | :---: | :---: |
| ![Feed](pyromagma/screenshots/linux_feed.png) | ![Shelf](pyromagma/screenshots/linux_shelf.png) | ![Explore](pyromagma/screenshots/linux_explore.png) |

| Almanac | System Settings | Pomodoro |
| :---: | :---: | :---: |
| ![Almanac](pyromagma/screenshots/linux_almanac.png) | ![Settings](pyromagma/screenshots/linux_settings.png) | ![Pomodoro](pyromagma/screenshots/linux_pomodoro.png) |

| Collections (Desktop Adaptive) |
| :---: |
| ![Collections](pyromagma/screenshots/linux_shelf_collections.png) |
