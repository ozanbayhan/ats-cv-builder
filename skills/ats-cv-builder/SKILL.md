---
name: ats-cv-builder
description: Write and build ATS-friendly CVs as PDF, covering Turkish, English and German job CVs and academic CVs, from an existing CV, a Kariyer.net or LinkedIn profile, or notes. Use when someone asks to create, fix, translate or tailor a CV, özgeçmiş, résumé or Lebenslauf, to make a CV pass ATS or AI screening, to prepare an academic CV for master's or PhD applications, or to update a Kariyer.net profile.
---

# ATS CV Builder

This skill turns a person's career facts into single-column, text-based PDFs that applicant tracking systems (ATS) can read. Each CV can be built in up to three languages (TR, EN, DE) and two variants: a job CV and an academic CV.

Content is the hard part. Layout is handled by `scripts/build_cv.py`: it takes JSON, writes HTML and prints a PDF with headless Chrome. It uses the Python standard library only.

## Workflow

1. **Collect sources.** Possible sources:
   - the old CV (PDF or DOCX)
   - a Kariyer.net or LinkedIn profile, read in the browser with the person's permission
   - a job ad
   - the person's own notes

   Read everything before writing.
2. **Ask for what is missing.** Send one short list of at most about 5 questions. Ask for:
   - numbers: budget size, portfolio size, invoices per month, number of accounts, students, team size
   - exact dates
   - current job details
   - target role and country
   - language level and exam scores
   - for academic CVs: thesis title and whether the degree had a thesis

   Never invent a number, date, score, title or thesis title. If something can be looked up, look it up and say where it came from. For example, a thesis can be found in the university's open-access repository.
3. **Choose the target role.** Pick one role and write the headline, summary and keywords for it. If a role needs a licence the person does not have (for example SPK licences for portfolio management in Türkiye), aim for a role where that experience counts as a plus.
4. **Write the content.** Follow `references/writing-rules.md`. If the person corrects a fact or the tone, fix it in every language and variant.
5. **Fill one JSON file per language and variant.** Use the schema below and start from the files in `examples/`. Keep personal JSON files out of any public repository.
6. **Build and check.**
   ```bash
   python3 scripts/build_cv.py cv_tr.json cv_en.json cv_de.json --out out/ --check
   ```
   `--check` confirms the page count (job CVs: at most 2 pages). It also confirms that the name and every heading are in the PDF's text layer. That check needs `pdftotext` or `pypdf`.
7. **Look at the result.** Render page 1 and open it:
   - macOS: `sips -s format png -Z 1100 file.pdf --out p1.png`
   - Linux: `pdftoppm -png -r 80 -f 1 -l 1 file.pdf p1`

   Look for widowed headings, a nearly empty last page and lines that wrap badly. Fix them and build again.
8. **Deliver.** Give the paths, or attach the PDFs to an email if a mail connector is available and the person asked for it. Then list any open questions: missing scores, items you guessed, things to confirm.

## Variants and section order

**Job CV (ATS)**
1. Summary
2. Core skills, with a Tools line under them
3. Experience
4. Projects
5. Education
6. Certifications
7. Other: languages, exams if relevant, references

**Academic CV**
1. Profile
2. Research interests
3. Education: thesis title, supervisor, repository link, GPA
4. Examinations
5. Research and applied projects
6. Teaching experience
7. Professional experience, shortened to 1–4 bullets per job
8. Certifications
9. Skills
10. Languages
11. References

Research interests must match the thesis topic. Teaching counts broadly: online courses, internal training and volunteer teaching all belong here.

Headings, date formats and personal-data rules for each language are in `references/language-conventions.md`. Academic details, such as thesis lookup and the ALES, YDS and YÖKDİL exams, are in `references/academic-cv.md`. Field limits for editing Kariyer.net profiles and how blocking an employer works are in `references/kariyer-net.md`.

## JSON schema

```json
{
  "lang": "tr",                       // tr | en | de: sets hyphenation and Turkish İ/ı casing
  "file_name": "Name_Surname_CV_TR",  // output base name (default: the JSON file name)
  "doc_title": "Name Surname – Özgeçmiş",
  "name": "Name Surname",
  "headline": "Target role | 3–4 keywords",
  "contact": ["City", "+90 …", "mail@…", "linkedin.com/in/…", "github.com/…"],
  "personal": "optional second line, e.g. birth year · military service · driving licence",
  "photo": "optional path relative to the JSON file (leave out for ATS-only and EN CVs)",
  "accent": "#1f3a5f",
  "page_size": "A4",
  "sections": [
    {"title": "Özet", "type": "text", "text": "paragraph or [paragraphs]"},
    {"title": "Temel Yetkinlikler", "type": "inline", "items": ["…"], "after": ["**Araçlar:** …"]},
    {"title": "İş Deneyimi", "type": "entries", "items": [
      {"title": "Official job title", "org": "Company, City", "date": "Mart 2020 – Halen",
       "notes": ["optional lines under org"], "intro": "optional one-line scope",
       "bullets": ["…"]}]},
    {"title": "Projeler", "type": "list", "items": ["**Project** (2024) – what it is and the result"]},
    {"title": "Diğer", "type": "kv", "items": [["Diller", "…"], ["Referanslar", "…"]]}
  ]
}
```

`**bold**` works in every text field. Comments (`//`) are only for this explanation. Real JSON files must not contain them.

## Hard rules

- The CV uses one column and real text. No tables for layout, text boxes, icons, skill bars, images of text, or contact details in the page header or footer. The builder already follows all of this.
- Keep the person's official job title in the experience entry. Put the target role in the headline.
- Job CVs are at most 2 pages. Academic CVs aim for 2 pages.
- Leave out details the employer may treat as confidential: exact portfolio weights, returns, client names, internal figures the person is unsure about. Ask before you include them.
- By default, write references as "on request". Listing referees' phone numbers needs their consent.
- Before you publish or share anything built for one person, check that it holds no data about another person.
