#!/usr/bin/env python3
"""
Helper script to render CVs using RenderCV built-in themes with suffixed output naming.

Usage:
    python render_cv.py --cv-yaml cv_files/cv_stripe_senior-backend.yaml --all --output-dir .
    python render_cv.py --cv-yaml cv_files/cv_plaid_staff-engineer.yaml --themes classic,moderncv

Available themes (RenderCV v2.8+):
    classic, ember, engineeringclassic, engineeringresumes, harvard,
    ink, moderncv, opal, sb2nov

Output naming:
    cv_<company>_<position>_<theme>.pdf
    (derived from input YAML filename prefix)
"""

import argparse
import shutil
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


def get_output_prefix(cv_yaml_path: Path) -> str:
    """Extract naming prefix from YAML filename.

    cv_files/cv_stripe_senior-backend.yaml -> cv_stripe_senior-backend
    cv_files/cv.yaml -> cv
    """
    stem = cv_yaml_path.stem
    # If stem starts with 'cv_' and has more than just 'cv', use full stem
    # If just 'cv', return 'cv'
    return stem


def render_theme(cv_yaml_path: Path, theme: str, output_dir: Path) -> bool:
    """Render a single theme using RenderCV's --design.theme flag."""
    prefix = get_output_prefix(cv_yaml_path)
    output_pdf = output_dir / f"{prefix}_{theme}.pdf"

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

        # RenderCV may output to the YAML's directory or a subdirectory
        # Find the generated PDF and rename to our suffixed output
        # Check YAML's directory first
        yaml_parent = cv_yaml_path.parent
        for pdf_file in list(yaml_parent.glob("*_CV.pdf")) + list(output_dir.glob("*_CV.pdf")):
            pdf_file.rename(output_pdf)
            print(f"✓ Rendered: {output_pdf}")
            return True

        # Fallback: check for any PDF with different naming
        for search_dir in [yaml_parent, output_dir]:
            for pdf_file in search_dir.glob("*.pdf"):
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
        description="Render CV using RenderCV built-in themes with suffixed output naming"
    )
    parser.add_argument(
        "--cv-yaml",
        required=True,
        help="Path to the CV YAML file (e.g., cv_files/cv_stripe_senior-backend.yaml)"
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

    if not shutil.which("rendercv"):
        print("Error: 'rendercv' not found in PATH.")
        print("Install it with: uv tool install \"rendercv[full]\"")
        sys.exit(1)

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
        for theme in themes_to_render:
            if theme not in AVAILABLE_THEMES:
                print(f"Error: Unknown theme '{theme}'. Available: {', '.join(AVAILABLE_THEMES)}")
                sys.exit(1)
    else:
        themes_to_render = ["classic"]

    prefix = get_output_prefix(cv_yaml)
    print(f"Rendering {len(themes_to_render)} theme(s)...")
    print(f"CV: {cv_yaml}")
    print(f"Prefix: {prefix}")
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
