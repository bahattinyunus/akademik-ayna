# Contribution and Anonymization Guide

**Language:** [Türkçe](./CONTRIBUTING.md) | [English](./CONTRIBUTING.en.md)

Every contribution to `akademik-ayna` aims to make **how the system operates** visible and to produce **measurable, adaptable solutions** — without targeting individuals or naming specific institutions. Before participating, please also review [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) and the project overview in [README.en.md](./README.en.md).

## 1. Content That Cannot Be Accepted

Issues or Pull Requests (PRs) containing any of the following will be closed without review or returned for redaction:

- Real names, usernames, email addresses, phone numbers, or national identification numbers (e.g., Turkish ID / TCKN).
- Identifying combinations of university, faculty, department, year, course, or laboratory that can single out an individual.
- Screenshots, audio/video recordings, chat dumps, scanned petitions, or raw personal data.
- Unverified accusations, insults, or blanket defamation.
- Completed personal incident logs or confidential documents from active investigations.

## 2. Anonymization and KVKK Checklist

Under Türkiye's Personal Data Protection Law (Law No. `6698`, **KVKK**) and international research-ethics standards, verify every item before proposing a new pattern, guide, dataset row, or template:

- [ ] Institution and city details are generalized (e.g., "an engineering unit at a state university", "a student project team").
- [ ] All personal names and identifying title–date–course combinations are removed.
- [ ] The entry is framed as a **recurring behavioral or structural pattern**, not a single anecdotal story.
- [ ] At least one macro (structural) or micro (behavioral) root cause sustaining the pattern is identified.
- [ ] At least one preventive or corrective mechanism is proposed alongside the pattern.
- [ ] Any placeholder contact details strictly use approved dummy values (e.g., `name.surname@ornek.edu.tr`, `name.surname@example.org`, `05XX XXX XX XX`).
- [ ] Survey or transparency-report examples apply **`k >= 10` small-cell suppression** (and secondary suppression where totals would allow back-calculation); see [araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md).

## 3. Source Verification Standards

- **Legislation and jurisprudence:** Check the law number, article, and amendment status. Whenever possible, link to primary official portals such as `mevzuat.gov.tr`, `resmigazete.gov.tr`, `ombudsman.gov.tr`, or `tihek.gov.tr`. Preserve the general informational (non-legal-advice) disclaimer on legal documents.
- **Quantitative data and statistics:** Prefer peer-reviewed studies, graduate theses, official institutional statistics, or documented union/professional-association reports over informal social-media polls. Include sample size (`N`), year/period, and full citation details. Do not add unverifiable numbers, URLs, or case numbers.
- **Datasets (`veri-setleri/`):** Every row added to [dogrulanmis_saha_calismalari.csv](./veri-setleri/dogrulanmis_saha_calismalari.csv) or [oruntu_frekans_ve_risk_haritasi.csv](./veri-setleri/oruntu_frekans_ve_risk_haritasi.csv) must contain zero PII and trace cleanly to its source report. Leave unconfirmed fields blank or `—`.
- **Tone and framing:** Use objective, analytical language focused on mechanisms, incentives, and institutional design rather than agitated or accusatory prose.
- **File and directory naming:** Use lowercase ASCII letters, digits, and hyphens (`-`) only — no spaces or non-ASCII characters. (Established top-level convention files such as `README.en.md`, `CONTRIBUTING.en.md`, `CHANGELOG.md`, and `CITATION.cff` remain exempt.)
- **Encoding:** Save all text, Markdown, YAML, JSON, CSV, HTML, and Python files in **UTF-8**.

## 4. Branch and Pull Request Workflow

1. **Search first:** Check existing documentation (including [README.en.md](./README.en.md), [vaka-taksonomisi/README.md](./vaka-taksonomisi/README.md), and [arastirmalar/README.md](./arastirmalar/README.md)) and open Issues to avoid duplicating an existing root cause or protocol.
2. **Structured Issues:** Use [oruntu-bildirimi.yml](./.github/ISSUE_TEMPLATE/oruntu-bildirimi.yml) to report an anonymized pattern or [cozum-onerisi.yml](./.github/ISSUE_TEMPLATE/cozum-onerisi.yml) to propose a new solution protocol.
3. **Fork and branch:** Fork the repository and create a descriptive branch from `main` (e.g., `feat/comparative-ombuds-note`, `fix/statute-reference`, `docs/en-glossary-excerpt`).
4. **Run local verification:** Execute the validation commands listed in Section 5 before committing.
5. **Open a PR:** Fill out [PULL_REQUEST_TEMPLATE.md](./.github/PULL_REQUEST_TEMPLATE.md) in full, summarize which root cause, taxonomy code, dataset, or solution your change affects, and confirm that all PII/source checks passed.
6. **Cite accurately:** If you reference `akademik-ayna` in research or policy work, use the metadata in [CITATION.cff](./CITATION.cff).

## 5. Local Verification Commands

Run these commands from the repository root (all tools use Python 3 standard library only; `pip install pyyaml` is optional for full YAML parsing):

```bash
# 1. File naming, UTF-8, PII screening, relative links/anchors, YAML, JSON, and offline HTML checks
python araclar-ve-sablonlar/dogrulama-araclari/kontroller.py

# 2. Validate verified CSV datasets and 30-code taxonomy coverage
python veri-setleri/veri_ozetleyici.py

# 3. Run the unit test suite (when present in your branch)
python -m unittest discover -s tests -v
```

For details on the validator rules and exit codes, see [araclar-ve-sablonlar/dogrulama-araclari/README.md](./araclar-ve-sablonlar/dogrulama-araclari/README.md). Automated CI checks run on push and PR via [kalite-ve-gizlilik-kontrol.yml](./.github/workflows/kalite-ve-gizlilik-kontrol.yml).

## 6. Dual Licensing for Contributions

By submitting a Pull Request, you agree that your contribution is licensed under the repository's dual license (full text in [LICENSE](./LICENSE)):

- Documentation, guides, taxonomy texts, datasets, templates, and visuals: **CC BY-SA 4.0**
- Scripts and technical verification/analysis tools: **MIT License**

## 7. Reporting Privacy or Confidentiality Leaks

If you notice accidental personal data, identifying details, or a confidentiality risk anywhere in the repository, do **not** copy the sensitive data into a public Issue. Instead, contact the repository maintainers privately or request removal by referencing **only** the file path and line number.
