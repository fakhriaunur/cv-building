#!/usr/bin/env python3
"""
Helper script to render CVs using RenderCV built-in themes.

Usage:
    python render_cv.py --cv-yaml path/to/cv.yaml --themes all --output-dir ./
    python render_cv.py --cv-yaml cv_files/cv.yaml --themes classic,moderncv
    python render_cv.py --cv-yaml cv_files/cv.yaml --all

Available themes (RenderCV v2.8+):
    classic, ember, engineeringclassic, engineeringresumes, harvard,
    ink, moderncv, opal, sb2nov
"""

import argparse
import subprocess
import sys
from pathlib import Path


AVAILABLE_THEMES = [
    "classic",
    "ember",
    "engineeringclassic",
    "engineeringresumes",
    "harvard",
    "ink",
    "moderncv",
    "opal",
    "sb2nov",
]


def render_theme(cv_yaml_path: Path, theme: str, output_dir: Path) -> bool:
    """Render a single theme using RenderCV's --design.theme flag."""
    output_pdf = output_dir / f"cv_{theme}.pdf"

    try:
        cmd = [
            "rendercv",
            "render",
            str(cv_yaml_path),
            "--design.theme", theme,
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=output_dir,
        )

        if result.returncode != 0:
            print(f"Error rendering {theme}: {result.stderr}")
            return False

        # RenderCV outputs to the same directory as the YAML file
        # Find the generated PDF (pattern: *_CV.pdf)
        for pdf_file in output_dir.glob("*_CV.pdf"):
            pdf_file.rename(output_pdf)
            print(f"✓ Rendered: {output_pdf}")
            return True

        # Fallback: check if PDF was created with a different name pattern
        for pdf_file in output_dir.glob("*.pdf"):
            if pdf_file.name != output_pdf.name:
                pdf_file.rename(output_pdf)
                print(f"✓ Rendered: {output_pdf}")
                return True

        print(f"Warning: No PDF found after rendering {theme}")
        return False

    except Exception as e:
        print(f"Error rendering {theme}: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Render CV using RenderCV built-in themes"
    )
    parser.add_argument(
        "--cv-yaml",
        required=True,
        help="Path to the CV YAML file"
    )
    parser.add_argument(
        "--themes",
        default=None,
        help="Comma-separated list of themes (e.g., classic,moderncv)"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Render all available themes"
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Output directory for PDFs (default: current directory)"
    )

    args = parser.parse_args()

    cv_yaml = Path(args.cv_yaml).resolve()
    output_dir = Path(args.output_dir).resolve()

    if not cv_yaml.exists():
        print(f"Error: CV YAML file not found: {cv_yaml}")
        sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Determine themes to render
    if args.all:
        themes_to_render = AVAILABLE_THEMES
    elif args.themes:
        themes_to_render = [t.strip() for t in args.themes.split(",")]
        # Validate themes
        for theme in themes_to_render:
            if theme not in AVAILABLE_THEMES:
                print(f"Error: Unknown theme '{theme}'. Available: {', '.join(AVAILABLE_THEMES)}")
                sys.exit(1)
    else:
        themes_to_render = ["classic"]

    print(f"Rendering {len(themes_to_render)} theme(s)...")
    print(f"CV: {cv_yaml}")
    print(f"Output: {output_dir}")
    print()

    success_count = 0
    for theme in themes_to_render:
        if render_theme(cv_yaml, theme, output_dir):
            success_count += 1

    print()
    print(f"Rendered {success_count}/{len(themes_to_render)} theme(s) successfully")

    if success_count < len(themes_to_render):
        sys.exit(1)


if __name__ == "__main__":
    main()
