# cv-building

End-to-end CV building pipeline as a Claude Code skill. Semantically accumulate career data into a master doc (premix storage), pour targeted molds (cv.yaml), render professional PDFs, and produce strategic interview materials.

## Philosophy: Premix Storage & Molds

- **Master doc** (`master.md`) = premix storage — neutral, ever-growing, infinite potential
- **CV molds** (`cv_<company>_<position>.yaml`) = specific shapes poured from the premix
- **Same master, many molds** — one biography, many tailored CVs for different targets

## Pipeline

```
Any Input → Semantic Accumulation → Master (premix) → Mold (cv.yaml) → Package
     ↓              ↓                    ↓                  ↓              ↓
Free-form     Merge into          Neutral, growing    Tailored for    PDFs + strategic
CV/fractals/  storage              career storage       target role    materials
conversation
```

## 4-Step Process

1. **Semantic Accumulation** — Accept any input format, merge into `cv_files/master.md`, track in `cv_files/CHANGELOG.md`
2. **Master Normalizing** — Organize raw data into neutral template (no tailoring at this layer)
3. **Quality Gate Processing** — Pour a mold (`cv_<company>_<position>.yaml`) with industry-appropriate tone:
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
| `master.md` | `cv_files/master.md` (shared across all targets) |
| `CHANGELOG.md` | `cv_files/CHANGELOG.md` (tracks all changes) |
| CV mold (YAML) | `cv_files/cv_<company>_<position>.yaml` |
| PDFs | CWD: `cv_<company>_<position>_classic.pdf`, etc. |
| Strategic materials | `cv_files/strategic-package_<company>_<position>/` |

**Example:** `cv_files/cv_stripe_senior-backend.yaml` → `./cv_stripe_senior-backend_classic.pdf`

## Credits

Inspired by [fractal-cv-builder](https://github.com/jonathananolan/fractal-cv-builder/) —
the original skill that proved engineers don't lack achievements, they lack a systematic
way to remember and articulate them.

## License

MIT
