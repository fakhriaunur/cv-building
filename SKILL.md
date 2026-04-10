---
name: cv-building
description: >
  End-to-end CV building pipeline: normalize career biography → apply quality-gated tailoring →
  render professional PDFs via RenderCV → generate strategic interview materials.
  Use for ANY CV/resume request: "build my CV", "create resume", "update my achievements",
  "generate cover letter", "prepare for interview", or "render CV PDF".
  Automatically detects state: starts with master normalization if no master exists,
  or jumps to CV generation if master is already documented.
  Supports industry-specific tone gating (STEM strict, Arts flexible, Business moderate).
---

# CV Building Pipeline

End-to-end CV creation: from raw career data → normalized master doc → quality-gated CV YAML
→ professional PDFs → strategic interview materials.

**Entry Points:**
- `/cv-building` or "build my CV" → Full pipeline (normalize → quality gate → render → package)
- "just render my CV" or "skip discovery" → Quality gate + render only (requires existing master)
- "prepare interview materials" → Strategic package generation only
- "update my master" → Master normalization only

**Prerequisites:**
- `rendercv` Python package: `uv tool install "rendercv[full]"`
- `typst` compiler (installed with rendercv[full])

---

## Pipeline Overview

```
Input → Master Normalization → Quality Gate (cv.yaml) → Package Output
  ↓            ↓                      ↓                      ↓
Free-form   Organized, neutral     Tailored, criteria-    PDFs + strategic
CV/biography master doc            matched YAML           materials
```

---

## Step 1: Input Understanding

Detect what the user brings and determine the starting point.

### Input Types

| Type | Description | Action |
|------|-------------|--------|
| **Existing CV** | User pastes or uploads a current resume | Parse into master format |
| **Master doc** | User already has `cv_files/master.md` | Validate and proceed |
| **Free-form biography** | User describes career in conversation | Structure into master |
| **Blank slate** | First-time user, no materials | Start guided discovery |

### Detect Target Context

Ask (or detect from user input):

1. **Target role** — Specific job title or paste a job description
2. **Industry type** — STEM, Business/Product, Arts/Creative, Social Impact
3. **Company type** — FAANG, startup, enterprise, nonprofit, agency
4. **Level** — Junior, Mid, Senior, Staff, Principal, Manager, Director
5. **Page count** — 1 or 2 pages (default: 1)

---

## Step 2: Master Doc Normalizing

Organize raw career data into `cv_files/master.md` using the template structure.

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

### Output

Write `cv_files/master.md` — the complete, organized biography.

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

### 3d: Write cv.yaml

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

Write `cv_files/cv.yaml`.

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
rendercv render cv_files/cv.yaml --design.theme classic
# Output: cv_classic.pdf in CWD
```

**To render multiple themes:**
```bash
python references/scripts/render_cv.py --cv-yaml cv_files/cv.yaml --themes classic,moderncv --output-dir .
```

**To render all themes:**
```bash
python references/scripts/render_cv.py --cv-yaml cv_files/cv.yaml --all --output-dir .
```

Output PDFs go to **CWD** (current working directory):
- `cv_classic.pdf`, `cv_moderncv.pdf`, `cv_engineeringclassic.pdf`, etc.

### 4b: Validate Page Count

Read each generated PDF to check page count.

- **If pages > target:** Remove lowest-impact bullets first. Shorten verbose highlights. Remove least-relevant role if needed. Re-render.
- **If pages < target:** Expand descriptions with more detail from master.md. Add additional roles. Re-render.
- **Repeat** until page count matches target.

### 4c: Generate Strategic Package

Create supporting materials in `cv_files/strategic-package/`.

All materials are tailored to the same target role and draw from the master doc.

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

### 4d: Update Master Doc

If any concrete information was discovered during CV crafting that should be added to
`cv_files/master.md`, append it. Only remove existing information if explicitly asked.

---

## Output Locations

| File | Location |
|------|----------|
| `master.md` | `cv_files/master.md` |
| `cv.yaml` | `cv_files/cv.yaml` |
| PDFs (all themes) | CWD (e.g., `./cv_classic.pdf`) |
| `strategic-package/` | `cv_files/strategic-package/` |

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
