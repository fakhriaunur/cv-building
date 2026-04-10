---
name: cv-building
description: >
  End-to-end CV building pipeline: semantically accumulate career data into a normalized master doc,
  apply quality-gated tailoring to render professional PDFs via RenderCV, and generate strategic interview materials.
  Zero-assumption input: accepts full biographies, draft CVs, fractals, LinkedIn exports, or conversation —
  always accumulating, never assuming completeness.
  Use for ANY CV/resume request: "build my CV", "create resume", "update my achievements",
  "add to my master", "generate cover letter", "prepare for interview", or "render CV PDF".
  Supports industry-specific tone gating (STEM strict, Arts flexible, Business moderate).
---

# CV Building Pipeline

End-to-end CV creation: from any input format → semantic accumulation → normalized master doc
→ quality-gated CV YAML → professional PDFs → strategic interview materials.

**Core Philosophy: Premix Storage & Molds**

Think of the master doc as **premix storage** — a neutral, ever-growing repository of your entire career.
Think of each CV as a **mold** — a specific shape poured from the premix for a particular target.

- **Premix (master.md)** — infinite potential, neutral, always accumulating. No tailoring lives here.
- **Molds (cv.yaml)** — specific tailoring pulled from premix. Quality-gated, industry-appropriate, role-targeted.
- **Zero-assumption input** — accepts anything: full biography, draft CV, fractals, LinkedIn paste, conversation. No format required.
- **Sidecar changelog** — all additions/changes/removals tracked in `cv_files/CHANGELOG.md`. No VCS assumed.

**Entry Points:**
- `/cv-building` or "build my CV" → Full pipeline (accumulate → normalize → quality gate → render → package)
- "just want to add to my master" or "just want to fill/populate the master" → Accumulation only (add to master, update changelog)
- "remove X from my master" or "take out this role" → Content removal (delete from master, update changelog)
- "just render my CV" → Quality gate + render only (requires existing master)
- "prepare interview materials" → Strategic package generation only

**Prerequisites:**
- `rendercv` Python package: `uv tool install "rendercv[full]"`
- `typst` compiler (installed with rendercv[full])

---

## Pipeline Overview

```
Any Input → Semantic Accumulation → Master Normalization → Quality Gate (cv.yaml) → Package
     ↓              ↓                      ↓                      ↓                      ↓
Free-form     Merge with existing     Organized, neutral     Tailored, criteria-    PDFs + strategic
CV/fractals/  master doc              master doc             matched YAML           materials
conversation
```

---

## Step 1: Semantic Accumulation

Accept any input and merge it into the growing knowledge base.

### First-Time Setup

If `cv_files/master.md` doesn't exist:
1. Create the `cv_files/` directory: `mkdir -p cv_files`
2. Initialize `cv_files/master.md` from the template: [references/master/master.template.md](references/master/master.template.md)
3. Create `cv_files/CHANGELOG.md` with a header and first entry
4. Proceed with accumulation as normal

### Input Types (No Assumptions)

| Input | Example | How to Handle |
|-------|---------|---------------|
| **Full biography** | "Here's my complete career history..." | Parse all sections into master |
| **Existing CV** | User pastes or uploads a resume | Extract all data points |
| **Draft tailored CV** | User has a CV for a specific role | Extract raw facts, strip tailoring |
| **Fragments** | "I also led a team of 5 at Company X" | Add to existing role or create new |
| **LinkedIn export** | JSON or text from LinkedIn | Parse structured data |
| **Conversation** | User describes achievements in chat | Extract and structure in real-time |
| **Correction** | "Actually my end date was March, not February" | Update existing, log in changelog |

### Accumulation Rules

1. **Never discard** — all user-provided data stays in master unless explicitly asked to remove
2. **Always merge** — new input supplements existing master, doesn't replace it
3. **Track everything** — every addition/change/removal logged in changelog
4. **No completeness assumption** — master can be partial, sparse, or empty. Always ready for more.
5. **Explicit removal only** — if user says "remove X" or "take out this role", delete from master and log in changelog. Never remove anything without explicit instruction.

### Probing Questions

When input is vague or brief, use targeted questions to excavate career details.
**Question bank:** [references/master/question-bank.md](references/master/question-bank.md)

Pick the most relevant questions per role rather than asking all of them. Focus on:
- **Context:** What would break if you disappeared?
- **Scale:** Users, throughput, data volumes
- **Velocity:** What manual processes did you automate?
- **Innovation:** What did you build/adopt before it was standard?
- **Influence:** Who did you mentor? What patterns still stand?

### Detect Target Context (When Building CV)

Ask (or detect from user input):

1. **Target role** — Specific job title or paste a job description
2. **Industry type** — STEM, Business/Product, Arts/Creative, Social Impact
3. **Company type** — FAANG, startup, enterprise, nonprofit, agency
4. **Level** — Junior, Mid, Senior, Staff, Principal, Manager, Director
5. **Page count** — 1 or 2 pages (default: 1)

---

## Step 2: Master Doc Normalizing

Organize accumulated data into `cv_files/master.md` using the template structure.

**Read the template:** [references/master/master.template.md](references/master/master.template.md)

### What Happens Here

- **Structure only** — organize into: Experience, Skills, Education, Projects, Leadership
- **NO tone gating** — keep the user's voice and all raw data
- **NO culture fitting** — this is the neutral source of truth
- **NO criteria matching** — save tailoring for Step 3

### Master Doc Sections

1. **Career Goals & Target Context** — Role targets, industry, level
2. **Professional Experience** — Each role: context, achievements, scale, velocity, innovation, influence
3. **Technical Skills** — Mastery / Proficiency / Learning Edge tiers
4. **Education & Certifications** — Degrees, honors, certifications
5. **Projects & Open Source** — Side projects, OSS, publications
6. **Leadership & Community** — Non-work achievements
7. **Awards & Recognition** — Industry awards, patents, papers
8. **Creative Portfolio** (if applicable) — For artists/creatives

### Changelog

**Every modification to master.md MUST be logged.**

Write to `cv_files/CHANGELOG.md`:

```markdown
# Changelog

## YYYY-MM-DD HH:MM
- **Added:** [What was added, e.g., "TechCorp Inc. role with 5 achievements"]
- **Updated:** [What was changed, e.g., "StartupXYZ end date: Feb 2022 → Mar 2022"]
- **Removed:** [What was removed, if any, e.g., "Removed placeholder education entry"]
- **Source:** [Where the info came from, e.g., "user paste", "conversation", "uploaded CV"]
```

This replaces any versioning system. The changelog is the single source of truth for what changed and when.

### Output

Write/update `cv_files/master.md` and `cv_files/CHANGELOG.md`.

**Important:** This document stays neutral. All tailoring happens in Step 3.

---

## Step 3: Quality Gate Processing

This is where the magic happens. Transform master data into `cv_files/cv.yaml` with
industry-appropriate tone, culture fit, and role-specific criteria.

**Read tone guide first:** [references/build/tone-guide.md](references/build/tone-guide.md)

### 3a: Determine Gating Level

Based on the target industry, apply the appropriate tone level:

| Industry | Gating Level | Key Characteristics |
|----------|-------------|-------------------|
| **STEM** (engineering, research, data) | Level 1 — Strict | Anti-cringe, metrics-heavy, technical precision |
| **Business** (product, consulting, finance) | Level 2 — Moderate | Business impact focus, storytelling OK, professional warmth |
| **Arts/Creative** (design, media, entertainment) | Level 3 — Flexible | Personality allowed, portfolio emphasis, mission-driven |

See [references/build/tone-guide.md](references/build/tone-guide.md) for detailed gating rules per level.

### 3b: Craft CV Content

**Headline** (one-line identity under name):
- 3-4 pipe-separated positioning phrases tailored to target role
- Note: RenderCV uses `headline` field (not `label`)
- Example: `Client-Facing AI Delivery | Cross-Functional Engineering Leadership | Systems Thinking`

**Sections** — select and prioritize from master based on target:

1. **What I Bring** (0-3 bullet entries) — Top value propositions with bold headers
   - For STEM: Technical achievements with metrics
   - For Arts: Creative achievements with impact
   - For Business: Revenue/growth metrics

2. **Experience** — Most impactful roles for this target, each with:
   - company, position, location, start_date, end_date
   - highlights: metrics-driven bullets (quantity depends on page count)

3. **Education** — Degrees, honors, relevant highlights

4. **Additional sections** as needed (Projects, Skills, Beyond Work)

### 3c: Bullet Density Rules (Level 1 - STEM)

Every highlight must contain:
1. A number that matters (%, time, money, users, scale)
2. Specific technology (never "database" — always "PostgreSQL with read replicas")
3. Business impact (why would a CEO care?)
4. Temporal context when impressive ("early 2023, before industry standard")

For Level 2-3: Adapt density — numbers still matter but narrative structure is equally valued.

**Quality bar reference:** See [references/build/before-after-example.md](references/build/before-after-example.md) for concrete before/after comparisons of CV bullets.

### 3d: Write cv.yaml (The Mold)

Each mold (cv.yaml) is suffixed by target to allow multiple simultaneous versions from the same master.

**Naming convention:** `cv_files/cv_<company>_<position>.yaml`

- `<company>` — lowercase, hyphenated company name (e.g., `stripe`, `plaid`)
- `<position>` — lowercase, hyphenated role (e.g., `senior-backend`, `staff-engineer`)
- Optional variant suffix: `_v2`, `_faang`, etc. if multiple versions for same target

**Examples:**
- `cv_files/cv_stripe_senior-backend.yaml`
- `cv_files/cv_plaid_staff-engineer.yaml`
- `cv_files/cv_stripe_senior-backend_v2.yaml` (alternate version)

Write the file following the exact RenderCV schema.

**Schema Reference:** See [references/build/rendercv-schema.json](references/build/rendercv-schema.json)

**YAML Structure:**
```yaml
cv:
  name: "Full Name"
  headline: "Positioning Phrase 1 | Phrase 2 | Phrase 3"
  location: "City, State/Country"
  email: user@example.com
  phone: "+1 555 123 4567"
  social_networks:
    - network: LinkedIn
      username: handle

  sections:
    What I Bring:
      - bullet: "**Bold Header:** Description with metrics."

    Experience:
      - company: Company Name
        position: Role Title
        location: City, Country
        start_date: 2023-07  # YYYY-MM format
        end_date: present    # or YYYY-MM
        highlights:
          - "**Category:** Achievement with numbers and tech."

    Education:
      - institution: University Name
        area: "Field (with honors)"
        degree: MEng
        start_date: 2011
        end_date: 2016
```

**Key Rules:**
- Dates: Use `YYYY-MM` (e.g., `2023-07`) or `YYYY` for education. Use `present` for current roles.
- Markdown: `**bold**` is supported. Other markdown is not rendered.
- Quotes: Wrap strings with colons or special characters in double quotes.
- No design in cv.yaml: Colors, fonts, layout are set during rendering.
- Phone numbers with `+` must be quoted.

Write `cv_files/cv_<company>_<position>.yaml`.

---

## Step 4: Package Outputting

Generate all output artifacts.

### 4a: Render PDFs

**Available built-in themes** (RenderCV v2.8+):
| Theme | Style |
|-------|-------|
| `classic` | Blue accents, partial line dividers |
| `moderncv` | Slate accents, moderncv-style headers |
| `engineeringclassic` | Teal accents, full line dividers |
| `engineeringresumes` | Maroon accents, no line dividers |
| `sb2nov` | Black text, full dividers, minimal |
| `ember` | Warm accents, modern feel |
| `harvard` | Traditional academic style |
| `ink` | Minimalist black and white |
| `opal` | Soft, elegant typography |

**To render a single theme:**
```bash
rendercv render cv_files/cv_<company>_<position>.yaml --design.theme classic
# Output: cv_<company>_<position>_classic.pdf in CWD
```

**To render multiple themes:**
```bash
python references/scripts/render_cv.py --cv-yaml cv_files/cv_<company>_<position>.yaml --themes classic,moderncv --output-dir .
```

**To render all themes:**
```bash
python references/scripts/render_cv.py --cv-yaml cv_files/cv_<company>_<position>.yaml --all --output-dir .
```

Output PDFs go to **CWD** (current working directory):
- `cv_<company>_<position>_classic.pdf`
- `cv_<company>_<position>_moderncv.pdf`
- etc.

### 4b: Validate Page Count

Read each generated PDF to check page count.

- **If pages > target:** Remove lowest-impact bullets first. Shorten verbose highlights. Remove least-relevant role if needed. Re-render.
- **If pages < target:** Expand descriptions with more detail from master.md. Add additional roles. Re-render.
- **Repeat** until page count matches target.

### 4c: Generate Strategic Package

Create supporting materials in `cv_files/strategic-package_<company>_<position>/`.

All materials are tailored to the same target role and draw from the master doc.

**Package naming:** Same suffix convention as the mold.
- `cv_files/strategic-package_stripe_senior-backend/`
- `cv_files/strategic-package_plaid_staff-engineer/`

**Application Stage:**

1. **cover-letter.md** — First written touchpoint. Hook + relevance + CTA. Under 200 words.
   - See [references/strategic/cover-letter-guide.md](references/strategic/cover-letter-guide.md)

**Interview Stage Materials:**

2. **hr-interview.md** — HR/Recruiter screen prep. Culture fit, motivation, logistics.
   - See [references/strategic/hr-interview-guide.md](references/strategic/hr-interview-guide.md)

3. **technical-interview.md** — Engineering deep-dive. System design, coding, architecture.
   - See [references/strategic/technical-interview-guide.md](references/strategic/technical-interview-guide.md)

4. **user-interview.md** — PM/Product sense interview. User empathy, cross-functional thinking.
   - See [references/strategic/user-interview-guide.md](references/strategic/user-interview-guide.md)

5. **topman-interview.md** — Leadership/Executive interview. Vision, business impact, presence.
   - See [references/strategic/topman-interview-guide.md](references/strategic/topman-interview-guide.md)

**Networking Materials:**

6. **elevator-pitch.md** — 30-second spoken pitch for networking events.
7. **interview-opener.md** — 2-minute "tell me about yourself" answer.
8. **deep-dive.md** — 5-minute narrative of candidate's strongest achievement.
9. **outreach-email.md** — Cold email template for reaching target companies.

### 4d: Update Changelog

If any new information was discovered during CV crafting, add it to master.md and log in CHANGELOG.md.

---

## Output Locations

| File | Location |
|------|----------|
| `master.md` | `cv_files/master.md` (shared across all targets) |
| `CHANGELOG.md` | `cv_files/CHANGELOG.md` (shared across all targets) |
| CV mold (YAML) | `cv_files/cv_<company>_<position>.yaml` |
| PDFs (all themes) | CWD: `cv_<company>_<position>_classic.pdf`, etc. |
| Strategic package | `cv_files/strategic-package_<company>_<position>/` |

**Example:** Target = Senior Backend at Stripe
| File | Location |
|------|----------|
| Master | `cv_files/master.md` |
| Changelog | `cv_files/CHANGELOG.md` |
| Mold | `cv_files/cv_stripe_senior-backend.yaml` |
| PDFs | `./cv_stripe_senior-backend_classic.pdf`, etc. |
| Strategic | `cv_files/strategic-package_stripe_senior-backend/` |

---

## Troubleshooting

**`rendercv: command not found`**
→ Run `uv tool install "rendercv[full]"`

**PDF spills to extra pages**
→ Reduce content, shorten bullets, or adjust margins in cv.yaml design section

**Schema validation errors**
→ Check YAML syntax. Dates must be `YYYY-MM` or `YYYY`. Phone numbers with `+` must be quoted.

**Theme not rendering**
→ Use built-in theme names: classic, moderncv, engineeringclassic, engineeringresumes, sb2nov, ember, harvard, ink, opal
