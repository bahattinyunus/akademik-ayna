# akademik-ayna *(Academic Mirror)*

[Türkçe](./README.md) | [English](./README.en.md)

> **So institutions can look at their own structural gaps:** An open-source research archive, taxonomy, and solution-design toolkit aimed at moving discussions of psychological harassment (*mobbing*), bullying, and abuse of power in Turkish higher education away from individual blame toward **structural, institutional, and behavioral root causes** — paired with adaptable prevention protocols.

[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content-CC%20BY--SA%204.0-lightgrey.svg)](#dual-license)
[![Tools License: MIT](https://img.shields.io/badge/Tools-MIT-blue.svg)](#dual-license)
[![Status: v6.2](https://img.shields.io/badge/Status-v6.2%20Case%20Auditor%20%26%20116%20Pages-success.svg)](#repository-map)
[![Live Portal: GitHub Pages](https://img.shields.io/badge/Web%20Portal-GitHub%20Pages-0D9488.svg)](https://bahattinyunus.github.io/akademik-ayna/)
[![Focus: Root Causes & Solutions](https://img.shields.io/badge/Focus-Root%20Causes%20%26%20Solutions-0e8a16.svg)](#conceptual-framework-and-4-relationship-axes)

**Live Portal:** [English Portal](https://bahattinyunus.github.io/akademik-ayna/en.html) · [Turkish Portal](https://bahattinyunus.github.io/akademik-ayna/) · [Case Readiness Studio (`v6.2`)](https://bahattinyunus.github.io/akademik-ayna/dosya-denetleyici.html) · [Protocol Studio (`v6.0`)](https://bahattinyunus.github.io/akademik-ayna/protokol-studyosu.html) · [Institutional Benchmark (`v6.0`)](https://bahattinyunus.github.io/akademik-ayna/kurum-kiyas.html) · [Open Data Observatory (`v5.0`)](https://bahattinyunus.github.io/akademik-ayna/veri-gozlemevi.html) · [Searchable Docs (116 pages)](https://bahattinyunus.github.io/akademik-ayna/s/index.html) · [Petition Studio (14)](https://bahattinyunus.github.io/akademik-ayna/dilekce-araci.html) · [Climate Lab](https://bahattinyunus.github.io/akademik-ayna/iklim-analiz.html) · [Deadline Calculator](https://bahattinyunus.github.io/akademik-ayna/sure-hesaplayici.html) · [Decision Tree](https://bahattinyunus.github.io/akademik-ayna/karar-agaci.html) · [Quiz (32)](https://bahattinyunus.github.io/akademik-ayna/quiz.html) · [Offline Log Tool](https://bahattinyunus.github.io/akademik-ayna/arac.html)

![akademik-ayna hero illustration](./gorseller/hero-akademik-ayna.jpg)

### Key Verified Legal & International Quotations

> *"Actions committed intentionally to alienate, exclude, or wear down a person from their work based on discrimination grounds enumerated in this Law."*
> — **Law No. 6701 (TİHEK), Art. 2/1-g** *(paraphrased translation)*

> *"In psychological harassment claims, incidents must be evaluated holistically and cumulatively rather than in isolation; public authorities cannot remain indifferent to systematic harassment."*
> — **Constitutional Court (AYM), *Zülküf Kılıç* (`2018/27032`, 14 Sep 2022, Art. 17 violation — unanimous)**

> *"Fairness, equity, and respect" — Independence, Neutrality & Impartiality, Informality (no notice), and Confidentiality.*
> — **IOA (International Ombuds Association), Code of Ethics & Standards of Practice (2022)**

> *"Reliability, Honesty, Respect, and Accountability — discrimination, exclusion, power imbalances, and toxic research cultures directly undermine scientific integrity."*
> — **ALLEA, *European Code of Conduct for Research Integrity* (Revised 2023, DOI: `10.26356/ECOC`)**

> *21% of doctoral respondents reported bullying (48% involving a supervisor/PI among those identifying perpetrators); 36% sought help for anxiety or depression.*
> — **Nature Global PhD Survey (`2019`, `n = 6,320`)**

Full Turkish anthology (**28 verified blocks**): [kaynakca/dogrulanmis-alintilar-ve-hukuki-ilkeler.md](./kaynakca/dogrulanmis-alintilar-ve-hukuki-ilkeler.md) · **26 editorial visuals (`18` Nano Banana `.jpg` + `8` `.svg`):** [gorseller/README.md](./gorseller/README.md)

![Institutional maturity radar courtyard](./gorseller/kurumsal-olgunluk-radari.jpg)

*Audience note: This English overview is maintained for international researchers, ombuds and research-integrity networks (**IOA**, **ENOHE**, **ENRIO**, **ALLEA**), and international students or early-career scholars studying and working in Türkiye. Detailed working documents, templates, and primary Turkish legal analyses are currently authored in Turkish.*

---

## Contents

- [Purpose and Design Principles](#purpose-and-design-principles)
- [Conceptual Framework and 4 Relationship Axes](#conceptual-framework-and-4-relationship-axes)
- [Macro and Micro Root Cause Summary](#macro-and-micro-root-cause-summary)
- [Key Research Highlights](#key-research-highlights)
- [Legal and Institutional Framework in Türkiye](#legal-and-institutional-framework-in-türkiye)
- [Repository Map](#repository-map)
- [Automated Verification and Local Preview](#automated-verification-and-local-preview)
- [Privacy, Security, Citation, and Contributions](#privacy-security-citation-and-contributions)
- [Dual License](#dual-license)

---

## Purpose and Design Principles

`akademik-ayna` is **not** a complaint wall, naming-and-shaming forum, or legal aid service. It is built around three analytical questions:

1. **Why does it happen?** Mapping the power asymmetries, incentive distortions, precarious contracts, and oversight blind spots that generate or sustain workplace and campus mobbing.
2. **How does it operate?** Classifying anonymized, recurring behavioral patterns across academic, administrative, and peer/digital contexts to make hidden mechanisms legible.
3. **How can it be fixed?** Pairing every identified root cause with practical, adaptable mechanisms — protocols, rubrics, survey tools, governance blueprints, and measurable indicators.

Core design principles:

- **System-oriented, not person-oriented:** No real names, identifying department/year/course combinations, screenshots, or raw personal data are accepted.
- **Evidence-grounded:** Legal citations trace to primary official portals (`mevzuat.gov.tr`, `resmigazete.gov.tr`, `ombudsman.gov.tr`, `tihek.gov.tr`); empirical claims trace to peer-reviewed literature, theses, or official institutional datasets. Unverified statistics and fabricated citations are explicitly excluded.
- **Zero-dependency quality assurance:** A standard-library Python validator enforces naming, UTF-8, PII screening, relative link/anchor integrity, and YAML structure on every contribution.

---

## Conceptual Framework and 4 Relationship Axes

For analytical rigor, the project distinguishes **mobbing** from isolated interpersonal conflicts and legitimate evaluation:

| Category | Distinguishing Characteristics |
| :--- | :--- |
| **Mobbing (Psychological Harassment)** | Typically persistent, repeated, systematic behaviors grounded in power asymmetry or group pressure that aim at — or result in — excluding, wearing down, silencing, or pushing a target out |
| **Isolated Conflict** | Single or time-bounded disagreements without systematic repetition, generally resolvable through dialogue or mediation |
| **Legitimate Academic / Administrative Evaluation** | Criticism or performance feedback anchored in pre-announced objective criteria (rubric, syllabus, job description), justified in writing, and open to appeal |

![Four relationship axes isometric campus illustration](./gorseller/dort-iliski-ekseni.jpg)

Patterns are coded across four axes in [vaka-taksonomisi/README.md](./vaka-taksonomisi/README.md):

1. **`OA` — Academic Staff → Student** (`OA-01`–`OA-08`): Arbitrary grading, public humiliation, thesis/supervision bottlenecks, off-scope chores, scholarship/lab gatekeeping, unfair authorship, attendance/excuse-exam pressure, and opinion/complaint-based discrimination concerns. → [ogrenci-akademisyen.md](./vaka-taksonomisi/ogrenci-akademisyen.md)
2. **`AA` — Academic Staff ↔ Academic Staff** (`AA-01`–`AA-08`): Obstruction in hiring/juries/assignments, ghost/gift authorship, disproportionate workloads, administrative exclusion, `2547` Art. `13/b-4` punitive temporary assignments, and post-parental/medical-leave marginalization. → [akademisyen-akademisyen.md](./vaka-taksonomisi/akademisyen-akademisyen.md)
3. **`AD` — Peer and Digital Bullying** (`AD-01`–`AD-07`): Hazing, hoarding past exams/notes, clique gatekeeping in clubs and project teams, exclusion in closed messaging apps, online doxxing/pile-ons, group-project exploitation, and campus/exam-triggered digital polarization. → [akran-ve-dijital-zorbalik.md](./vaka-taksonomisi/akran-ve-dijital-zorbalik.md)
4. **`ID` — Administrative Processes and Institutional Structure** (`ID-01`–`ID-07`): Precarity of fixed-term/part-time/scholarship statuses, ambiguous job descriptions, bureaucratic stalling, unanswered petitions, student-affairs/transcript delays, and accessibility/adaptation gaps for disabled and international students/staff. → [idari-surecler.md](./vaka-taksonomisi/idari-surecler.md)

---

## Macro and Micro Root Cause Summary

![Root cause iceberg illustration](./gorseller/kok-neden-buzdagi.jpg)

Campus mobbing persists through reinforcing feedback loops between **macro (structural/institutional)** conditions and **micro (cultural/behavioral)** dynamics. Full analyses and causal diagrams:

- [Macro and Structural Factors](./kok-neden-analizi/makro-yapisal-faktorler.md)
- [Micro and Behavioral Factors](./kok-neden-analizi/mikro-davranissal-faktorler.md)
- [Ishikawa (Fishbone) Diagram](./kok-neden-analizi/nedensellik-diyagramlari/ishikawa-balik-kilcigi.md)
- [System Feedback Loops (`R1–R3`, `B1–B2`)](./kok-neden-analizi/nedensellik-diyagramlari/geri-bildirim-donguleri.md)

```mermaid
flowchart TD
    subgraph MACRO["Macro Layer (Structural & Institutional)"]
        M1["Asymmetric power & monopoly dependency (grades, thesis, juries, tenure)"]
        M2["Transparency & criteria gaps (unreviewable oral/discretionary decisions)"]
        M3["Conflicted oversight & impunity perception"]
        M4["Performance pressure & resource scarcity"]
    end

    subgraph MICRO["Micro Layer (Cultural & Behavioral)"]
        K1["Authority culture & intergenerational transmission"]
        K2["Information asymmetry & isolation (unawareness of rights)"]
        K3["Burden of proof & fear of retaliation"]
        K4["Bystander effect & clique conformity"]
    end

    M1 --> D["Normalization of Mobbing Cycles"]
    M2 --> D
    M3 --> D
    M4 --> D
    K1 --> D
    K2 --> D
    K3 --> D
    K4 --> D
    D --> C["Outcome: Silence, productivity loss, brain drain, psychological harm"]
    C -. "Unreported harm reinforces impunity" .-> M3
```

---

## Key Research Highlights

The repository includes **16 verified research reports** indexed in [arastirmalar/README.md](./arastirmalar/README.md), **8 field-intelligence reports** in [saha-istihbarati/README.md](./saha-istihbarati/README.md), and **8 machine-readable CSV datasets (680 rows)** in [veri-setleri/README.md](./veri-setleri/README.md). Selected highlights:

1. **Turkish Academic Literature Synthesis** ([turkiye-akademik-literatur-taramasi.md](./arastirmalar/turkiye-akademik-literatur-taramasi.md)) — Synthesizes **20 verified works** (17 peer-reviewed articles + 3 YÖK theses). Recurring patterns include the dominance of vertical (supervisor-to-subordinate) mobbing, elevated vulnerability among doctoral students, research assistants, and administrative staff, and strong positive correlations between mobbing exposure and burnout, organizational silence, and quiet quitting.
2. **Higher Court Jurisprudence** ([yargi-kararlari-ve-ictihat-analizi.md](./arastirmalar/yargi-kararlari-ve-ictihat-analizi.md)) — Examines **22 high-court rulings** (Constitutional Court / AYM, Council of State / Danıştay & İDDK, Court of Cassation / Yargıtay, and Court of Jurisdictional Disputes / Uyuşmazlık Mahkemesi). Highlights cumulative/holistic assessment (*Zülküf Kılıç*, `2018/27032`), *prima facie* proof (*yaklaşık ispat*) in labor courts, and the critical jurisdiction split for foundation universities.
3. **Ombudsman (KDK) and Equality Body (TİHEK) Precedents** ([kdk-ve-tihek-emsal-kararlari.md](./arastirmalar/kdk-ve-tihek-emsal-kararlari.md)) — Contrasts admissibility rules, shared burden of proof (`6701` Art. 21/1), the 15-ground discrimination nexus required by TİHEK, and verified public decisions.
4. **Turkish University Policies and Units Benchmark** ([turkiye-universite-politika-ve-birimleri.md](./arastirmalar/turkiye-universite-politika-ve-birimleri.md)) — Compares publicly available `.edu.tr` policies and units across **29 state and foundation universities** (`1 S4`, `17 S3`, `11 S2`; 22 state, 7 foundation) on an `S1–S4` structural maturity scale, documenting fragmented scope (often omitting graduate students or grant fellows), lack of structural independence from rectorates, and the scarcity of annual anonymized transparency reports.
5. **International Models and Adaptation Matrix** ([uluslararasi-modeller-ve-kiyaslama.md](./arastirmalar/uluslararasi-modeller-ve-kiyaslama.md)) — Compares **IOA** (2022) 4 core standards (Independence, Neutrality, Informality, Confidentiality), UK **OIA** & **OfS Condition E6** (effective 1 August 2025) and *Dignity at Work and Study* policies, US ombuds offices & **AAMC** graduate mentoring compacts, EU **Horizon Europe GEP** eligibility requirements (binding on Türkiye as an Associated Country) & **ALLEA** 2023 Code of Conduct for Research Integrity, **ENOHE/ENRIO** networks, and **ILO C190/R206** (noting that Türkiye has not ratified C190).
6. **Graduate Students, Research Assistants (`50/d`–`33/a`), and Grant Fellows** ([lisansustu-ve-arastirma-gorevlisi-raporu.md](./arastirmalar/lisansustu-ve-arastirma-gorevlisi-raporu.md)) — Contextualizes global *Nature* PhD/graduate surveys (2019: `n = 6,320`, 21% reported bullying, with 48% of those reporting perpetrators naming a supervisor/PI; 2022: `n = 3,253`) alongside Türkiye's precarious `50/d` research assistant regime (EBSAM 2021, `n = 1,122`: 91.8% post-PhD unemployment anxiety; one-off `33/a` transition window closed 9 August 2023), short-term social insurance coverage of project grant fellows (`5510` Art. 5/b), **ICMJE/CRediT** authorship standards, and **TurkStat (TÜİK)** higher-education brain-drain trends (overall 1.6% in 2015 to 2.2% in 2025; ICT 7.0% in 2025; Molecular Biology & Genetics 15.0% in 2024 — cited strictly with methodological caveat that the series does not directly isolate mobbing causality).
7. **Peer and Digital Bullying** ([akran-ve-dijital-zorbalik-raporu.md](./arastirmalar/akran-ve-dijital-zorbalik-raporu.md)) — Examines `AD-01`–`AD-07` patterns, cyber-ostracism, hazing labeling gaps, KVKK/TCK/Law `5651` boundaries, and bystander intervention evidence.
8. **Psychological Impact and Institutional Cost** ([psikolojik-etki-ve-kurumsal-maliyet.md](./arastirmalar/psikolojik-etki-ve-kurumsal-maliyet.md)) — Reviews **LIPT**, **NAQ-R**, **MBI**, and **GHQ-12** scales, meta-analytic links to depression/anxiety/PTSD/burnout, sleep disruption, and cardiovascular risk, and non-reductive frameworks for evaluating preventive ombuds offices.
9. **Policy and Legislative Reform Roadmap** ([politika-ve-mevzuat-reform-onerileri.md](./arastirmalar/politika-ve-mevzuat-reform-onerileri.md)) — Evaluates Presidential Circular `2025/3` and Law `2547` gaps with tiered recommendations from student clubs to YÖK and legislators.
10. **Measurement Methodology and Open Data Standard** ([olcum-metodolojisi-ve-acik-veri-standardi.md](./arastirmalar/olcum-metodolojisi-ve-acik-veri-standardi.md)) — Specifies psychometric validation guidelines for the 25-item [Campus Climate Survey](./araclar-ve-sablonlar/kampus-iklim-anketi.md), **`k >= 10` small-cell and secondary suppression** (*k-anonymity*), and machine-readable JSON/CSV transparency-report schemas.
11. **Discipline-Specific Risk Analyses** ([disiplin-bazli-risk-analizleri.md](./arastirmalar/disiplin-bazli-risk-analizleri.md)) — Compares structural risk profiles and targeted preventive interventions across Medicine/Health, Engineering/Labs, Social Sciences & Humanities, Architecture/Fine Arts/Conservatory, and Law/Economics.
12. **Timeline and Milestones (1981–2026)** ([zaman-cizelgesi-ve-donum-noktalari.md](./arastirmalar/zaman-cizelgesi-ve-donum-noktalari.md)) — Tracks **32 verified legislative, judicial, and institutional board milestones** shaping higher-education anti-mobbing governance in Türkiye.
13. **Research Ethics, Unfair Authorship, and Project Abuse** ([akademik-etik-yazarlik-ve-proje-siddeti-raporu.md](./arastirmalar/akademik-etik-yazarlik-ve-proje-siddeti-raporu.md)) — Maps Law `2547` Art. `53/A`, YÖK/TÜBİTAK AYEK rules, **ICMJE** 4 criteria, **NISO CRediT** 14 roles, **ALLEA (2023)**, and **COPE** authorship-dispute workflows.
14. **Remote Education, AI Detectors, and Digital Surveillance** ([uzaktan-egitim-yapay-zeka-ve-dijital-gozetim-mobbingi.md](./arastirmalar/uzaktan-egitim-yapay-zeka-ve-dijital-gozetim-mobbingi.md)) — Analyzes *Right to Disconnect* frameworks, KVKK/TCK camera and proctoring boundaries, and process-evidence safeguards against probabilistic AI-detector accusations.
15. **Internships, Clinical Rotations, and Field Placements** ([staj-klinik-ve-saha-uygulamalari-mobbing-raporu.md](./arastirmalar/staj-klinik-ve-saha-uygulamalari-mobbing-raporu.md)) — Maps university vs. host-institution accountability gaps across medicine, teaching practicum, and engineering placements (`3308`/`5510`/`6331`).
16. **Bibliometric Trends, Coverage Gaps & Open Data Synthesis (`v5.0`)** ([bibliyometrik-egilim-ve-acik-veri-analizi.md](./arastirmalar/bibliyometrik-egilim-ve-acik-veri-analizi.md)) — Synthesizes **8 CSV datasets (680 rows)**: live OpenAlex works (`191`, 80.6% OA) and `2000–2026` trend series (`27` years), Europe PMC / PubMed (`64`), `242` ROR-verified Turkish higher-education institutions (`29` `.edu.tr` policy-audited), `35` structured court/KDK/TİHEK rulings, and `47` official time-series rows.

### Field Intelligence & Open Data (`v1.1`)

- **Official Complaint Statistics** ([resmi-sikayet-istatistikleri.md](./saha-istihbarati/resmi-sikayet-istatistikleri.md)): 61 verified data rows from ALO 170 (`2011–2025`: 164,355 cumulative mobbing calls; universities rank 3rd inside public-sector share at 6.85%), KDK (universities rank 3rd most-complained institution group in 2022 & 2024; 21,034 total applications in 2025), TİHEK (`2025`: 4,191 applications, 61 violation rulings), CİMER, and TBMM.
- **Publicly Reported Cases & Complaint Autopsy:** 21 anonymized structural case files ([basina-yansimis-vakalar-analizi.md](./saha-istihbarati/basina-yansimis-vakalar-analizi.md)), anonymized open-platform student complaint clusters ([ogrenci-sikayet-ve-yorum-analizi.md](./saha-istihbarati/ogrenci-sikayet-ve-yorum-analizi.md)), union/TTB testimonies ([akademisyen-ve-asistan-tanikliklari.md](./saha-istihbarati/akademisyen-ve-asistan-tanikliklari.md)), 8 vulnerable groups ([idari-personel-ve-kirilgan-gruplar-raporu.md](./saha-istihbarati/idari-personel-ve-kirilgan-gruplar-raporu.md)), 20 quantitative surveys ([saha-anketleri-ve-nicel-bulgular.md](./saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md)), digital confession-page/KVKK dynamics ([dijital-sikayet-ve-kampus-dinamikleri.md](./saha-istihbarati/dijital-sikayet-ve-kampus-dinamikleri.md)), and the 10-failure / 8-success petition autopsy ([basvuru-basari-ve-basarisizlik-otopsisi.md](./saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md)).
- **Interactive & CLI Tooling:** 100% offline 3-tab HTML tool ([cevrimdisi-olay-gunlugu-ve-tani-araci.html](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html)), climate-survey CLI (`iklim_analiz.py`), verified datasets (`dogrulanmis_saha_calismalari.csv`, `oruntu_frekans_ve_risk_haritasi.csv`), and dataset verifier (`veri_ozetleyici.py`).

---

## Legal and Institutional Framework in Türkiye

> **Disclaimer:** The summary below is for general informational and comparative research purposes only and does **not** constitute legal advice. Applicable rules, deadlines, and forums depend on individual status and current legislation. Always verify current texts at [mevzuat.gov.tr](https://www.mevzuat.gov.tr) and [resmigazete.gov.tr](https://www.resmigazete.gov.tr) and consult qualified legal counsel.

![Four-tiered legal escalation roadmap illustration](./gorseller/hukuki-yol-haritasi.jpg)

| Instrument / Institution | Role in Higher Education Mobbing Cases |
| :--- | :--- |
| **Presidential Circular `2025/3`** *(6 March 2025, Official Gazette No. 32833)* | Replaced Circular `2011/2`. Places primary prevention duty on employers/managers, expands the national Anti-Mobbing Board (adding the Ministry of Justice, TİHEK, KDK, and Public Ethics Board), stresses confidentiality and reputation safeguards, and highlights ALO 170, CİMER, TBMM Petition Committee, TİHEK, and KDK. |
| **Law No. `2547` (Higher Education Law)** | **Art. 53:** Staff discipline (including Art. 53/A Scientific Research and Publication Ethics Board preliminary review, and Art. 53/C statutory limitation periods). **Art. 54:** Student discipline, defense, and appeal rights. |
| **KDK — Ombudsman Institution** *(Law No. `6328`)* | Free external review of **public administrations only** (including state universities), **no discrimination ground required**, after internal remedies are exhausted (with irreparable-harm exceptions). Issues non-binding **recommendations** or friendly settlements; pauses litigation deadlines when filed in time. |
| **TİHEK — Human Rights & Equality Institution** *(Law No. `6701`)* | Covers **both public and private entities** (state and foundation universities). Requires a nexus to at least one of **15 statutory discrimination grounds** (sex, race, color, language, religion, belief, sect, philosophical/political opinion, ethnic origin, wealth, birth, marital status, health, disability, age). Applies shared burden of proof (Art. 21/1) and can impose **administrative fines**. |
| **KVKK — Personal Data Protection Law** *(Law No. `6698`)* | Governs lawful processing, retention, disclosure, and anonymization of personal data. Uploading screenshots, closed chat logs, or identifying combinations to public forums creates severe KVKK and criminal liability risks (see also Turkish Penal Code `5237` Arts. 132–134 on unauthorized recordings). |
| **Constitution Art. 17 & 129; TBK Art. 417** | Constitutional protection of bodily/spiritual integrity (Art. 17) and suing the administration rather than individual civil servants (Art. 129); employer duty to protect workers against psychological harassment (Turkish Code of Obligations Art. 417). |

### Critical Distinction: State vs. Foundation University Jurisdiction

In Türkiye, the competent court depends on both the institution type and the person's legal status (settled jurisprudence of the Court of Jurisdictional Disputes — *Uyuşmazlık Mahkemesi*):

- **State universities** (students, academic staff, and administrative staff): Generally **administrative courts** (*İdare Mahkemesi*) and **KDK** (external non-binding review).
- **Foundation universities — academic staff**: Despite being employed under contracts, disputes linked to their public-service academic function fall under **administrative courts** (*İdare Mahkemesi*).
- **Foundation universities — administrative / support staff**: Governed by Labor Law No. `4857` and TBK Art. 417; disputes go to mandatory **mediation and labor courts** (*İş Mahkemesi*, civil judiciary).

See [Statüye Göre Mevzuat Özeti](./hukuki-ve-idari-rehber/mevzuat-ozeti.md), [Başvuru Yol Haritası](./hukuki-ve-idari-rehber/basvuru-yol-haritasi.md), and [Delil ve KVKK Rehberi](./hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md) for full details.

---

## Repository Map

```text
akademik-ayna/
├── README.md                                          # Main Turkish overview
├── README.en.md                                       # This English overview
├── CITATION.cff                                       # Academic citation metadata (CFF 1.2.0)
├── CHANGELOG.md                                       # Release changelog
├── sozluk-ve-sss.md                                   # Turkish Glossary (55 terms) & FAQ (35 Q&As)
├── CONTRIBUTING.md                                    # Contribution & anonymization rules (TR)
├── CONTRIBUTING.en.md                                 # Contribution & anonymization rules (EN)
├── CODE_OF_CONDUCT.md                                 # Participant code of conduct
├── SECURITY.md                                        # Responsible KVKK/PII disclosure policy
├── SUPPORT.md                                         # Help & official channel guidance
├── LICENSE                                            # Dual license (CC BY-SA 4.0 & MIT)
├── .github/                                           # Issue/PR templates, CODEOWNERS, dependabot, CI & Pages
├── docs/                                              # PWA v4 portal, EN portal, petition/climate/deadline studios, docs/s/ (108 pages)
├── ornek-vaka-calismalari/                            # 12 anonymized fictional end-to-end case studies
├── hizli-basvuru-kartlari/                            # 12 printable A4 quick-reference cards & 60-item resource map
├── uygulama-rehberleri/                               # Senate deck, 14-week pilot, 7-day club, crisis SOP & annual report guide
├── rol-rehberleri/                                    # 7 role-based field guides & 48-hour action matrix
├── egitim-ve-atolye/                                  # 5 facilitation modules (orientation, 5D, ethics, unbiased review, digital safety)
├── kok-neden-analizi/                                 # Macro/micro root causes & diagrams
│   ├── makro-yapisal-faktorler.md
│   ├── mikro-davranissal-faktorler.md
│   └── nedensellik-diyagramlari/                      # Ishikawa & R1-R3/B1-B2 feedback loops
├── vaka-taksonomisi/                                  # 30 anonymized pattern codes (OA, AA, AD, ID)
├── hukuki-ve-idari-rehber/                            # Roadmap, legislation matrix, evidence/KVKK
├── cozum-tasarimlari/                                 # 7 prevention & governance protocols
│   ├── ombudsmanlik-modeli.md                         # Independent campus ombuds blueprint
│   ├── es-danismanlik-ve-degisiklik-protokolu.md      # Co-supervision & frictionless switching
│   ├── seffaf-degerlendirme-rubrigi.md                # Blind grading & appealable rubrics
│   ├── acik-kaynak-arsiv-protokolu.md                 # Open archive against resource hoarding
│   ├── topluluk-davranis-kurallari.md                 # Club & project team code of conduct
│   ├── misilleme-karsiti-izleme-ve-koruma-protokolu.md # 30/60/180-day anti-retaliation & standstill
│   └── staj-ve-laboratuvar-guvenli-calisma-protokolu.md # Lab/clinical/internship safety protocol
├── araclar-ve-sablonlar/                              # Templates, CLI tools & offline web tool
│   ├── olay-gunlugu-sablonu.md                        # Incident log template (private use)
│   ├── dilekce-iskeletleri.md                         # 11 institutional petition skeletons
│   ├── iletisim-ve-sinir-koyma-sablonlari.md          # 12 written boundary/confirmation templates
│   ├── ornek-universite-yonergesi.md                  # 32+1 article model Senate directive
│   ├── kampus-iklim-anketi.md                         # 25+3 item anonymous early-warning survey
│   ├── acik-veri-ve-hesaplayicilar/                   # JSON Schema, iklim_analiz.py, seffaflik_raporu_dogrulayici.py, dilekce_uretici.py, offline HTML
│   └── dogrulama-araclari/                            # kontroller.py, site_senkronize.py, site_uret.py & harici_link_kontrol.py
├── tests/                                             # Zero-dependency Python unittest suite
├── arastirmalar/                                      # 15 verified research reports & timeline
├── saha-istihbarati/                                  # 8 field-intelligence & complaint analysis reports
├── veri-setleri/                                      # Verified CSV datasets & veri_ozetleyici.py
├── kaynakca/resmi-raporlar-ve-makaleler.md            # Primary official & academic bibliography
└── gorseller/                                         # 20 editorial illustrations (17 JPG + 3 SVG)
```

---

## Automated Verification and Local Preview

To preview the interactive web portal and searchable 91-page documentation site locally:

```bash
python -m http.server -d docs 8000
```

Before submitting a Pull Request, run the zero-dependency Python 3 validator and test suite from the repository root:

```bash
python araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py --check
python araclar-ve-sablonlar/dogrulama-araclari/site_uret.py --check
python araclar-ve-sablonlar/dogrulama-araclari/kontroller.py
python veri-setleri/veri_ozetleyici.py
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/seffaflik_raporu_dogrulayici.py araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json
python araclar-ve-sablonlar/dogrulama-araclari/harici_link_kontrol.py --list-only
python -m unittest discover -s tests -v
```

It checks:
1. **ASCII-only, space-free file and directory names**
2. **UTF-8 encoding and non-empty image assets**
3. **PII screening** across `.md`, `.yml`, `.yaml`, `.json`, `.csv`, `.txt`, `.html`, and `.js` files (real email domains, Turkish mobile/landline phone formats, and checksum-valid 11-digit national ID / TCKN patterns)
4. **Relative Markdown links and GitHub-compatible heading anchors** (including Turkish Unicode slug rules)
5. **Basic YAML structural checks** for `.github/` templates and workflows

See [araclar-ve-sablonlar/dogrulama-araclari/README.md](./araclar-ve-sablonlar/dogrulama-araclari/README.md) for usage details and exit codes.

---

## Privacy, Security, Citation, and Contributions

Please review [CONTRIBUTING.en.md](./CONTRIBUTING.en.md) ([TR](./CONTRIBUTING.md)), [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SECURITY.md](./SECURITY.md) (responsible KVKK/PII disclosure), and [SUPPORT.md](./SUPPORT.md) before opening an Issue or Pull Request:

- **Strictly prohibited:** Real names, usernames, emails, phone numbers, national IDs, identifying university/department/year/course combinations, screenshots, audio/video recordings, chat dumps, completed personal incident logs, or unverified accusations.
- **Required for submissions:** Generalized systemic framing, primary source links for legal/statistical claims, alignment with at least one root cause and one preventive/corrective mechanism, and clean ASCII file/folder names.
- **Reporting accidental PII:** Do **not** copy personal data into a public Issue; follow [SECURITY.md](./SECURITY.md) and reference only the file path and line number.
- **Academic citation:** Machine-readable metadata is available in [CITATION.cff](./CITATION.cff).

International collaborators, ombuds offices, and researchers are welcome to contribute translations, comparative models, or anonymized methodological feedback via Pull Requests or the structured [Issue templates](./.github/ISSUE_TEMPLATE/cozum-onerisi.yml).

---

## Dual License

This repository uses a dual license (full text in [LICENSE](./LICENSE)):

- **Documentation, guides, taxonomy, research reports, datasets, templates, and illustrations:** **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode)** (Attribution–ShareAlike 4.0 International)
- **Scripts, technical tools, and tests** (`araclar-ve-sablonlar/dogrulama-araclari/`, `iklim_analiz.py`, `dilekce_uretici.py`, `veri-setleri/veri_ozetleyici.py`, `tests/`, and the portal/offline HTML & JS tool code): **MIT License**

---

*Systemic problems grow in structural blind spots rather than individual anger alone. First map the mechanism accurately, then build the tools that repair it.*
