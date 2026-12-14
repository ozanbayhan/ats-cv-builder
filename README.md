# ATS CV Builder: Claude Skill

**🇹🇷 Türkçe** · [🇬🇧 English](#english)

Claude için bir **skill** (yetenek paketi). Eski CV'nden, Kariyer.net ya da LinkedIn profilinden veya kendi notlarından **ATS uyumlu PDF özgeçmiş** hazırlar:

- **İş başvurusu CV'si:** Türkçe, İngilizce ve Almanca
- **Akademik CV:** yüksek lisans ve doktora başvuruları için. Tez, danışman, ALES/YDS ve araştırma ilgi alanları öne çıkar.
- Tek sütunlu ve gerçek metinden oluşur. Tablo, ikon ve metin kutusu yoktur. ATS sistemleri bu sayede metni doğru okur.
- İçerik kuralları gerçek CV düzeltmelerinden çıktı:
  - özet birinci tekil şahısla yazılır
  - uydurma rakam kullanılmaz, rakamlar kişiye sorulur
  - resmi unvan korunur
  - işverenin hassas sayabileceği bilgiler genel ifadeyle yazılır
- Kariyer.net notları da var: alan sınırları ve mevcut işverene CV'yi gizleme (firma engelleme).

| İş başvurusu CV'si (TR) | Akademik CV (EN) |
|---|---|
| ![TR CV örneği](docs/Elif_Ornek_CV_TR.png) | ![Akademik CV örneği](docs/Elif_Ornek_Academic_CV_EN.png) |

*Örneklerdeki kişi ve kurumlar kurgusaldır.*

### Kurulum

**Claude Code:**
```bash
git clone https://github.com/ozanbayhan/ats-cv-builder.git
cp -r ats-cv-builder/skills/ats-cv-builder ~/.claude/skills/
```

**Claude uygulaması (claude.ai / masaüstü):** `skills/ats-cv-builder` klasörünü zip'leyip Ayarlar'daki Skills bölümünden özel skill olarak yükle.

### Kullanım

Claude'a şunlardan birini yazman yeterli, skill kendiliğinden devreye girer:

- "Ekteki CV'mi ATS uyumlu hale getir, İngilizce ve Almanca sürümlerini de hazırla."
- "Doktora başvurusu için akademik CV hazırla, tezim üniversitenin açık erişim sitesinde."
- "Kariyer.net özgeçmişimi finans müdürü ilanlarına göre düzenle."

Claude önce eksik bilgileri sorar (rakamlar, tarihler, dil puanı gibi). Sonra metinleri yazar, PDF'leri üretir ve sayfa sayısını ve metin katmanını kontrol eder.

**Claude olmadan, sadece PDF üretmek için:**
```bash
python3 skills/ats-cv-builder/scripts/build_cv.py cv_tr.json cv_en.json --out out --check
```
Gerekenler: Python 3.8+ ve Chrome, Chromium ya da Edge. `--check` seçeneğinin metin kontrolü için `pdftotext` (poppler) veya `pypdf` gerekir; ikisi de isteğe bağlıdır. JSON yapısı için [SKILL.md](skills/ats-cv-builder/SKILL.md) dosyasına ve [örneklere](skills/ats-cv-builder/examples) bak.

> **Gizlilik:** Kendi CV JSON'larını bu repoya commit etme. `private/` klasörü ve `*.local.json` dosyaları `.gitignore`'da.

---

<a id="english"></a>
## English

A **Claude skill** that turns an old CV, a Kariyer.net or LinkedIn profile, or plain notes into **ATS-friendly PDF CVs**:

- **Job CVs** in Turkish, English and German
- **Academic CVs** for master's and PhD applications, with the thesis, supervisor, exams and research interests up front
- **ATS-readable layout:** single column, real text, and no tables, icons or text boxes, so applicant tracking systems parse it correctly
- **Content rules from real rewrites:**
  - first-person summaries
  - no invented numbers
  - official job titles kept
  - employer-sensitive details generalised
- **Notes on Kariyer.net,** Türkiye's largest job site: field limits, and how to hide a CV from the current employer

### Install

**Claude Code:**
```bash
git clone https://github.com/ozanbayhan/ats-cv-builder.git
cp -r ats-cv-builder/skills/ats-cv-builder ~/.claude/skills/
```

**Claude apps (claude.ai / desktop):** zip the `skills/ats-cv-builder` folder and upload it as a custom skill in the Skills section of Settings.

### Use

Ask Claude something like:

- "Make my attached CV ATS-friendly and add English and German versions."
- "Prepare an academic CV for PhD applications."

Claude first asks for missing facts, then writes the content. Last, it builds the PDFs and checks the page count and the text layer.

**Without Claude:**
```bash
python3 skills/ats-cv-builder/scripts/build_cv.py cv_en.json --out out --check
```
This needs Python 3.8+ and Chrome, Chromium or Edge. The text check in `--check` optionally uses `pdftotext` or `pypdf`. See [SKILL.md](skills/ats-cv-builder/SKILL.md) for the JSON schema and [examples](skills/ats-cv-builder/examples) to start from.

## Repository layout

```
skills/ats-cv-builder/
├── SKILL.md                     workflow, variants, JSON schema, hard rules
├── scripts/build_cv.py          JSON → HTML → PDF (headless Chrome, stdlib only)
├── references/
│   ├── writing-rules.md         summary, bullets, keywords, what to remove
│   ├── language-conventions.md  TR/EN/DE headings, dates, personal data, degrees
│   ├── academic-cv.md           academic structure, thesis lookup, exams
│   └── kariyer-net.md           Kariyer.net limits and employer blocking
└── examples/                    fictional sample data and the PDFs built from it
```

## License

MIT © Ozan Bayhan
