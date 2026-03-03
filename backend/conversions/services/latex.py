import subprocess
from pathlib import Path
import zipfile


def _run_latex_once(tex_path: Path, work_dir: Path):
    cmd = ["pdflatex", "-interaction=nonstopmode", tex_path.name]
    proc = subprocess.run(
        cmd,
        cwd=str(work_dir),
        capture_output=True,
        text=True,
    )
    return proc.returncode == 0, proc.stdout + "\n" + proc.stderr


def compile_latex_with_retry(tex_path: Path, work_dir: Path, max_attempts: int, debug_agent):
    log_path = work_dir / "compile.log"
    for _ in range(max_attempts):
        ok, log = _run_latex_once(tex_path, work_dir)
        log_path.write_text(log, encoding="utf-8")
        if ok:
            _run_latex_once(tex_path, work_dir)
            return True, log_path

        tex_source = tex_path.read_text(encoding="utf-8")
        fixed_source = debug_agent(tex_source=tex_source, compile_log=log)
        tex_path.write_text(fixed_source, encoding="utf-8")

    return False, log_path


def store_outputs(work_dir: Path):
    pdf_path = work_dir / "main.pdf"
    zip_path = work_dir / "project.zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in work_dir.iterdir():
            if path.is_file():
                zf.write(path, arcname=path.name)

    return zip_path, pdf_path

