# RenderCV YAML Schema Reference

A RenderCV input has four sections. Only `cv` is required — the others have sensible defaults.

```yaml
cv:         # Your content: name, contact info, and all sections
design:     # Visual styling: theme, colors, fonts, margins, spacing
locale:     # Language: month names, phrases, translations (optional)
settings:   # Behavior: output paths, bold keywords, current date (optional)
```

All four sections can live in one YAML file, or each can be a separate file:

```bash
# Single self-contained file
rendercv render cv.yaml

# Separate files: CV content + design + locale loaded independently
rendercv render cv.yaml --design design.yaml --locale-catalog locale.yaml
```

When using separate files, each file contains only its section (e.g., `design.yaml` has `design:` as the top-level key). CLI-loaded files override values in the main YAML.

## CV Content (`cv`)

The `cv.sections` field is a dictionary where keys are section titles (any string) and values are lists of entries.

```yaml
cv:
  name: "Full Name"
  headline: "Positioning Phrase 1 | Phrase 2 | Phrase 3"
  location: "City, State/Country"
  email: user@example.com
  phone: "+15551234567"  # E.164 format only
  social_networks:
    - network: LinkedIn
      username: handle
  custom_connections:
    - placeholder: "Book a call"
      url: "https://cal.com/johndoe"
      fontawesome_icon: "calendar-days"
  sections:
    What I Bring:
      - bullet: "**Bold Header:** Description with metrics."
    Experience:
      - company: Company Name
        position: Role Title
        location: City, Country
        start_date: 2023-07
        end_date: present
        highlights:
          - "**Category:** Achievement with numbers and tech."
    Education:
      - institution: University Name
        area: "Field (with honors)"
        degree: MEng
        start_date: 2011
        end_date: 2016
```

## Entry Types

`cv.sections` is a dictionary: keys are section titles, values are lists of entries. Each section must use a **single** entry type — you cannot mix different entry types within the same section. The entry type is auto-detected from the fields present.

**Shared fields** (available on ExperienceEntry, EducationEntry, NormalEntry, PublicationEntry):

| Field | Type | Notes |
|---|---|---|
| `date` | `str \| int \| null` | Free-form: `"2020-09"`, `"Fall 2023"`. Mutually exclusive with `start_date`/`end_date`. |
| `start_date` | `str \| int \| null` | Strict: YYYY-MM-DD, YYYY-MM, or YYYY. |
| `end_date` | `str \| int \| "present" \| null` | Same formats as `start_date`, or `"present"`. Omitting defaults to `"present"` when `start_date` is set. |
| `location` | `str \| null` | |
| `summary` | `str \| null` | |
| `highlights` | `list[str] \| null` | Bullet points. Supports nested sub-bullets via indentation. |

**9 entry types:**

| Entry Type | Required Fields | Typical Use |
|---|---|---|
| **ExperienceEntry** | `company`, `position` | Jobs, positions |
| **EducationEntry** | `institution`, `area` | Degrees, schools |
| **PublicationEntry** | `title`, `authors` | Papers, articles |
| **NormalEntry** | `name` | Projects, awards, certifications |
| **OneLineEntry** | `label`, `details` | Skills, languages, tools |
| **BulletEntry** | `bullet` | Simple bullet points |
| **NumberedEntry** | `number` | Numbered list items |
| **ReversedNumberedEntry** | `reversed_number` | Reverse-numbered items (5, 4, 3...) |
| **TextEntry** | *(plain string)* | Free-form paragraphs |

Entries accept arbitrary extra keys (silently ignored during rendering). A typo in a field name will NOT cause an error.

## Design

All built-in themes share the same structure. Set `design.theme` to pick a theme, then override any field.

For complete design field reference with all defaults, see the [rendercv-skill](https://github.com/rendercv/rendercv-skill/) official documentation.

## Locale

Built-in locales: `english`, `arabic`, `danish`, `dutch`, `french`, `german`, `hebrew`, `hindi`, `hungarian`, `indonesian`, `italian`, `japanese`, `korean`, `mandarin_chinese`, `norwegian_bokmål`, `norwegian_nynorsk`, `persian`, `portuguese`, `russian`, `spanish`, `turkish`, `vietnamese`.

Set `locale.language` to use a built-in locale. Override any field to customize. Set `language` to any string and provide all translations for a fully custom locale.

## Important Patterns

See the main SKILL.md Step 3d "Key Rules" section for: YAML quoting, phone validation, bullet characters, date handling, section titles, publication authors, nested highlights, and text formatting.

## JSON Schema

For YAML editor autocompletion and validation, add this to the top of your YAML file:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/rendercv/rendercv/refs/tags/v2.8/schema.json
```
