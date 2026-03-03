from pathlib import Path


def basic_qa_checks(work_dir: Path, compile_ok: bool, log_path: Path):
    page_count = "unknown"
    unresolved_cites = []
    missing_figures = []
    warnings = []

    if log_path.exists():
        log_text = log_path.read_text(encoding="utf-8")
        if "LaTeX Warning" in log_text:
            warnings.append("Compiler produced warnings; please review.")

    return {
        "page_count": page_count,
        "unresolved_cites": unresolved_cites,
        "missing_figures": missing_figures,
        "warnings": warnings,
    }

