import subprocess
from pathlib import Path


def convert_docx_to_tex(docx_path: Path, output_tex_path: Path) -> None:
    cmd = [
        "pandoc",
        str(docx_path),
        "-o",
        str(output_tex_path),
        "--from=docx",
        "--to=latex",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Pandoc failed: {proc.stderr}")

