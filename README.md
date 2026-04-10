# cv-building

End-to-end CV building pipeline as a Claude Code skill. Normalize career biographies, apply industry-specific quality gating, generate RenderCV-compliant YAML, render professional PDFs, and produce strategic interview materials.

## Pipeline

```
Input → Master Normalization → Quality Gate (cv.yaml) → Package Output
  ↓            ↓                      ↓                      ↓
Free-form   Organized, neutral     Tailored, criteria-    PDFs + strategic
CV/biography master doc            matched YAML           materials
```

## 4-Step Process

1. **Input Understanding** — Detect what the user brings (CV, master doc, free-form, blank)
2. **Master Doc Normalizing** — Organize to `cv_files/master.md` (neutral, no tailoring)
3. **Quality Gate Processing** — Transform to `cv_files/cv.yaml` with industry-appropriate tone:
   - **STEM** (engineering, research): Strict anti-cringe, metrics-heavy, technical precision
   - **Business** (product, consulting): Business impact focus, professional warmth
   - **Arts/Creative** (design, media): Flexible, personality allowed, mission-driven
4. **Package Outputting** — Render PDFs + generate strategic interview materials:
   - Cover letter, HR/technical/user/executive interview guides, elevator pitch, outreach templates

## Usage

Drop this directory into your Claude Code `.claude/skills/` folder. Trigger with:
- "build my CV"
- "create resume"
- "prepare interview materials"
- "render CV PDF"

## Prerequisites

```bash
uv tool install "rendercv[full]"
```

## Output

| File | Location |
|------|----------|
| `master.md` | `cv_files/master.md` |
| `cv.yaml` | `cv_files/cv.yaml` |
| PDFs | CWD (`./cv_classic.pdf`, etc.) |
| Strategic materials | `cv_files/strategic-package/` |

## License

MIT
