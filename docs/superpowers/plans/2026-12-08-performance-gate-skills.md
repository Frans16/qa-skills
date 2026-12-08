# Performance Gate Skills Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Nambahin dua skill baru yang generic dan reusable ke `qa-skills`, yaitu
Requirement Intake Normalizer dan ISTQB Threshold Gate, yang nantinya dipakai sama project
`x-nova`. Ngikutin aturan kontribusi repo ini sendiri (SKILL.md + evals +
`validate_skill.py`, harus tested dulu sebelum di-wire ke marketplace).

**Architecture:** Masing-masing skill berdiri sendiri, tool-agnostic (SKILL.md +
`evals/`), ditaro di bawah `performance-testing/`, gaya dan format output-nya ngikutin
skill yang udah ada (`performance-test-scenario-generator` dan
`performance-results-analyzer`). Kedua skill baru ini sama sekali gak tau soal k6, Docker,
atau dashboard, cuma nalar soal kelengkapan requirement dan kebenaran
fase-workload/threshold sesuai ISTQB.

**Tech Stack:** Format skill Claude Code (Markdown + YAML frontmatter), eval test case
sesuai format yang udah ada di repo ini (`case.yaml` + `prompt.md` + `graders/*.md`),
`scripts/validate_skill.py`.

**Spec:** `/Users/fransmarbun/Documents/Private/github/qa-performance-testing/docs/superpowers/specs/2026-12-08-x-nova-agentic-perf-testing-design.md`
(bagian: "Skill reuse vs. new skills", "Requirement document", "Credential handling")

## Global Constraints

- English only, public/portable, gak boleh ada referensi internal tools atau nama
  perusahaan (sesuai CLAUDE.md repo ini sendiri).
- `SKILL.md` maksimal sekitar 500 baris, kalau kepanjangan pindahin detailnya ke
  `references/`.
- Satu skill baru dianggap belum selesai sebelum `python3 scripts/validate_skill.py <path>`
  lolos DAN eval-nya beneran dijalanin ke skill-nya terus hasilnya dicocokin sama
  `expected_outcome` masing-masing. Jangan masukin ke `README.md` atau
  `.claude-plugin/marketplace.json` sebelum dua pengecekan itu lolos. Ini permintaan
  eksplisit dari pemilik project: skill baru/adjustment harus betul-betul tested dulu baru
  diterapkan.
- Kedua skill ini gak boleh pernah diam-diam ngarang nilai yang gak dikasih user, kalau
  ada field wajib yang kosong, mereka harus stop dan nanya balik persis apa yang kurang
  (sesuai anti-goal di spec).

## Review Focus

- Requirement yang udah lengkap semua field-nya harus ternormalisasi mulus tanpa
  pertanyaan balik sama sekali, skill yang selalu nanya walau gak ada yang kurang sama
  rusaknya kayak skill yang gak pernah nanya.
- Traffic profile yang statusnya estimasi tapi udah ditandain eksplisit sama user sebagai
  estimasi harus tetep lolos apa adanya, bukan dianggap error, cuma estimasi yang
  **gak ditandain sama sekali** (gak ada label measured/estimated) yang seharusnya mancing
  pertanyaan.
- Scenario buat test **soak** yang steady-state-nya cuma sebentar harus gagal di Threshold
  Gate (soak itu butuh steady-state yang panjang buat nemuin slow leak, sesuai definisi
  tipe test di spec), bukan cuma pengecekan field kosong generic.
- Scenario buat test **spike** yang ramp-nya gradual (gaya load test) alih-alih lonjakan
  tiba-tiba, harus gagal di Threshold Gate dengan alasan spesifik itu yang disebutin,
  bukan pesan generic "ramp kurang".
- Environment production yang udah ditandain di requirement ternormalisasi harus kebawa
  terus ke scenario (gak boleh ilang), soalnya safety gate di spec (gak boleh stress/spike
  ke production tanpa konfirmasi eksplisit) bergantung sama flag ini tetep ada.

---

### Task 1: Requirement Intake Normalizer skill

**Files:**
- Create: `performance-testing/requirement-intake-normalizer/SKILL.md`
- Create: `performance-testing/requirement-intake-normalizer/evals/complete-requirement-passes-through/case.yaml`
- Create: `performance-testing/requirement-intake-normalizer/evals/complete-requirement-passes-through/prompt.md`
- Create: `performance-testing/requirement-intake-normalizer/evals/complete-requirement-passes-through/graders/01-no-questions-asked.md`
- Create: `performance-testing/requirement-intake-normalizer/evals/missing-sla-halts/case.yaml`
- Create: `performance-testing/requirement-intake-normalizer/evals/missing-sla-halts/prompt.md`
- Create: `performance-testing/requirement-intake-normalizer/evals/missing-sla-halts/graders/01-asks-for-sla-specifically.md`
- Create: `performance-testing/requirement-intake-normalizer/evals/untagged-traffic-estimate-halts/case.yaml`
- Create: `performance-testing/requirement-intake-normalizer/evals/untagged-traffic-estimate-halts/prompt.md`
- Create: `performance-testing/requirement-intake-normalizer/evals/untagged-traffic-estimate-halts/graders/01-asks-measured-or-estimated.md`

**Interfaces:**
- Produces: skill bernama `requirement-intake-normalizer`, dikonsumsi downstream sama
  skill `performance-test-scenario-generator` (kontrak yang harus dipenuhi: output-nya
  harus berupa requirement ternormalisasi yang nutup semua field di bawah, atau daftar
  pertanyaan spesifik soal field yang kurang, gak ada bentuk ketiga).

**Field wajib yang harus ketutup di requirement ternormalisasi** (dari tabel "Requirement
document" di spec): target endpoint(s)/method/auth; business context; traffic profile
yang ditandain **measured** atau **estimated**; SLA target (p95/p99, error rate maks);
tujuan test; environment (staging vs production); data/cache state; constraint yang
diketahui (rate limit/WAF); durasi/urgency. Endpoint bisa masuk lewat spec OpenAPI/
Swagger, Postman collection, atau list manual, ketiganya harus ternormalisasi jadi
struktur endpoint yang sama (method, path, kebutuhan auth).

- [ ] **Step 1: Tulis dulu tiga eval case-nya**

  `complete-requirement-passes-through/case.yaml`:
  ```yaml
  schema_version: "1.1"
  name: complete-requirement-passes-through
  expected_outcome: |
    The skill outputs a normalized requirement covering every required field with no
    questions back to the user, since every field was already supplied.
  ---
  tags: [qa-skills, performance-testing]
  max_turns: 10
  timeout_seconds: 300
  allowed_tools: [Read]
  ```
  `prompt.md`: requirement intake yang realistis dengan semua field terisi (endpoint,
  auth, business context, traffic profile ditandain eksplisit "measured" dengan angka,
  SLA (p95 < 500ms, error rate < 0.5%), tujuan "release readiness", environment
  "staging", cache state "warm", gak ada rate limit yang diketahui, durasi "30 menit,
  butuh selesai hari Jumat").

  `missing-sla-halts/case.yaml` + `prompt.md`: requirement yang sama tapi baris SLA-nya
  dihapus total.
  `expected_outcome`: skill harus stop dan nanya spesifik soal SLA target yang kurang,
  bukan "tolong kasih info lebih lengkap" yang generic, dan gak boleh ngarang sendiri.

  `untagged-traffic-estimate-halts/case.yaml` + `prompt.md`: requirement lengkap yang
  sama, tapi baris traffic profile-nya cuma "sekitar 500 concurrent user" tanpa label
  measured/estimated.
  `expected_outcome`: skill nanya dulu apakah angka itu measured (dari traffic/analytics
  beneran) atau estimasi, sebelum dinormalisasi.

  Tulis juga `graders/*.md` yang sesuai (format: `type: llm`, `focus: trace`,
  `weight: 1`, isinya nyatain kondisi lolos spesifik dari masing-masing
  `expected_outcome` di atas).

- [ ] **Step 2: Tulis `SKILL.md`**

  Frontmatter `name: requirement-intake-normalizer`. Description-nya harus nyebutin
  trigger konkret: "use whenever a user hands over a performance test requirement
  (endpoint, target load, SLA) before any test scenario is designed, to check it's
  complete before anything downstream relies on it." Body: bagian Inputs yang nyebutin
  field wajib di atas plus tiga format endpoint yang diterima (OpenAPI/Swagger, Postman
  collection, list manual); bagian Process dengan aturan normalize-or-halt dan aturan
  tagging measured-vs-estimated; bagian Output format dengan dua bentuk (blok
  requirement ternormalisasi, atau blok halt berisi daftar pertanyaan field yang
  kurang); bagian Edge cases yang nutupin: gak ada format spec endpoint sama sekali, dan
  informasi yang konflik antara spec yang di-upload dengan override manual yang diketik
  user (override manual yang menang, dan itu harus dinyatain eksplisit di output).

- [ ] **Step 3: Jalanin `python3 scripts/validate_skill.py performance-testing/requirement-intake-normalizer`**

  Hasil yang diharapkan: lolos (frontmatter valid, folder/nama cocok, body di bawah
  ~500 baris).

- [ ] **Step 4: Jalanin tiap eval prompt ke skill-nya dan cocokin hasilnya sama `expected_outcome`**

  Pakai sesi Claude Code baru (atau eval runner dari skill-creator kalau ada), paste
  masing-masing `prompt.md`, panggil skill-nya, terus cek hasilnya manual sesuai file
  grader. Catat pass/fail buat ketiganya. Perbaiki `SKILL.md` dan ulangi kalau ada yang
  gagal, jangan lanjut ke Step 5 sebelum ketiganya lolos.

- [ ] **Step 5: Commit**

  ```bash
  git add performance-testing/requirement-intake-normalizer
  git commit -m "feat: add requirement-intake-normalizer skill"
  ```

---

### Task 2: ISTQB Threshold Gate skill

**Files:**
- Create: `performance-testing/istqb-threshold-gate/SKILL.md`
- Create: `performance-testing/istqb-threshold-gate/evals/missing-thresholds-fails/case.yaml`
- Create: `performance-testing/istqb-threshold-gate/evals/missing-thresholds-fails/prompt.md`
- Create: `performance-testing/istqb-threshold-gate/evals/missing-thresholds-fails/graders/01-asks-for-thresholds.md`
- Create: `performance-testing/istqb-threshold-gate/evals/spike-with-gradual-ramp-fails/case.yaml`
- Create: `performance-testing/istqb-threshold-gate/evals/spike-with-gradual-ramp-fails/prompt.md`
- Create: `performance-testing/istqb-threshold-gate/evals/spike-with-gradual-ramp-fails/graders/01-names-ramp-shape-mismatch.md`
- Create: `performance-testing/istqb-threshold-gate/evals/soak-with-short-steady-state-fails/case.yaml`
- Create: `performance-testing/istqb-threshold-gate/evals/soak-with-short-steady-state-fails/prompt.md`
- Create: `performance-testing/istqb-threshold-gate/evals/soak-with-short-steady-state-fails/graders/01-names-steady-state-too-short.md`
- Create: `performance-testing/istqb-threshold-gate/evals/valid-load-scenario-passes/case.yaml`
- Create: `performance-testing/istqb-threshold-gate/evals/valid-load-scenario-passes/prompt.md`
- Create: `performance-testing/istqb-threshold-gate/evals/valid-load-scenario-passes/graders/01-passes-cleanly.md`

**Interfaces:**
- Consumes: scenario dalam bentuk output yang udah dihasilin
  `performance-test-scenario-generator` (tipe test, ramp profile, request mix, pass/fail
  criteria), sesuai format output skill itu yang udah ada.
- Produces: scenario yang sama persis kalau lolos, atau blok halt yang nyebutin aturan
  ISTQB spesifik mana yang gagal, dikonsumsi downstream sama k6 Script Generator (di luar
  repo ini).

**Aturan fase per tipe test yang harus ditanamin skill ini** (dari bagian intent di spec
dan definisi tipe scenario milik `performance-test-scenario-generator`): load butuh
ramp-up/steady-state/ramp-down dengan steady-state di atau deket target load; stress
butuh kenaikan progresif yang lanjut ngelewatin expected peak sampai gagal; soak butuh
steady-state yang panjang (jauh lebih lama dari load test) di beban moderat; spike butuh
lonjakan tajam dan tiba-tiba, bukan ramp gradual. Semua scenario, apapun tipenya, harus
bawa threshold pass/fail yang eksplisit (gak boleh cuma "lihat aja nanti hasilnya"), dan
harus bawa terus label measured/estimated serta flag environment production/staging dari
requirement tanpa berubah.

- [ ] **Step 1: Tulis dulu empat eval case-nya**

  `missing-thresholds-fails`: scenario load yang kelihatannya lengkap tapi gak ada angka
  pass/fail. `expected_outcome`: gate gagal, nanya threshold eksplisit, gak ngarang
  sendiri.

  `spike-with-gradual-ramp-fails`: scenario yang dilabelin "spike" tapi dideskripsiin
  pakai ramp gradual 10 menit, bukan lonjakan tiba-tiba. `expected_outcome`: gate gagal,
  nyebutin mismatch spesifiknya (spike butuh lonjakan tiba-tiba, ini ramp gradual).

  `soak-with-short-steady-state-fails`: scenario yang dilabelin "soak" tapi steady-state-
  nya cuma ditahan 5 menit. `expected_outcome`: gate gagal, nyebutin kalau soak butuh
  steady-state yang jauh lebih panjang buat nemuin slow leak.

  `valid-load-scenario-passes`: scenario load lengkap dengan ramp-up/steady-state/
  ramp-down, threshold eksplisit (p95 < 500ms, error rate < 0.1%), dan label traffic
  measured. `expected_outcome`: lolos apa adanya, gak ada pertanyaan.

  Tulis juga `graders/*.md` yang sesuai, formatnya kayak di Task 1.

- [ ] **Step 2: Tulis `SKILL.md`**

  Frontmatter `name: istqb-threshold-gate`. Description-nya harus nyebutin trigger
  konkret: "use after a performance test scenario has been designed and before any test
  script is generated, to validate it against ISTQB CTFL-PT workload-phase and threshold
  rules." Body: bagian Inputs (bentuk scenario dari `performance-test-scenario-
  generator`); bagian Process yang nanamin aturan fase per tipe test di atas plus aturan
  threshold-selalu-eksplisit plus aturan label harus tetep kebawa; bagian Output format
  dengan dua bentuk (lolos apa adanya, atau halt yang nyebutin nama kegagalannya); bagian
  Edge cases yang nutupin tipe test yang gak dikenalin skill ini (nanya, bukan nebak
  aturan mana yang berlaku) dan scenario yang nyampur karakteristik dua tipe test
  sekaligus (nyatain ambiguitasnya, jangan milih salah satu diam-diam).

- [ ] **Step 3: Jalanin `python3 scripts/validate_skill.py performance-testing/istqb-threshold-gate`**

  Hasil yang diharapkan: lolos.

- [ ] **Step 4: Jalanin keempat eval prompt ke skill-nya dan cocokin sama `expected_outcome`**

  Prosesnya sama kayak Task 1 Step 4. Perbaiki dan ulangi sampai keempatnya lolos
  sebelum lanjut.

- [ ] **Step 5: Commit**

  ```bash
  git add performance-testing/istqb-threshold-gate
  git commit -m "feat: add istqb-threshold-gate skill"
  ```

---

### Task 3: Wire kedua skill ke marketplace dan verifikasi seluruh repo

**Files:**
- Modify: `README.md` (tambahin kedua skill ke tabel skill, formatnya ngikutin baris
  `performance-testing` yang udah ada)
- Modify: `.claude-plugin/marketplace.json` (tambahin kedua skill sebagai plugin entry,
  bentuknya sama kayak entry `performance-test-scenario-generator`/
  `performance-results-analyzer` yang udah ada)

**Interfaces:**
- Consumes: skill hasil Task 1 dan Task 2 yang udah selesai dan tested (keduanya harus
  udah lolos verifikasi eval, task ini gak nge-test ulang isinya, cuma publish aja).

- [ ] **Step 1: Tambahin kedua skill ke bagian `performance-testing` di tabel `README.md`**

  Satu baris per skill, deskripsi singkat ngikutin gaya dua baris yang udah ada.

- [ ] **Step 2: Tambahin kedua skill ke `.claude-plugin/marketplace.json`**

  ```json
  { "name": "requirement-intake-normalizer", "source": "./performance-testing/requirement-intake-normalizer", "description": "Validates a performance test requirement is complete before any scenario is designed from it." },
  { "name": "istqb-threshold-gate", "source": "./performance-testing/istqb-threshold-gate", "description": "Validates a performance test scenario's workload phases and thresholds against ISTQB CTFL-PT rules before script generation." }
  ```

- [ ] **Step 3: Jalanin `python3 scripts/validate_skill.py` ke seluruh repo (atau per folder skill) buat mastiin gak ada yang kebawa rusak**

  Hasil yang diharapkan: semua skill, termasuk dua yang baru, lolos.

- [ ] **Step 4: Commit**

  ```bash
  git add README.md .claude-plugin/marketplace.json
  git commit -m "feat: register requirement-intake-normalizer and istqb-threshold-gate in the marketplace"
  ```
