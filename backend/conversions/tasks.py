import shutil
import tempfile
from pathlib import Path

from celery import shared_task
from django.utils import timezone

from .models import ConversionJob
from .services.pandoc import convert_docx_to_tex
from .services.latex import compile_latex_with_retry, store_outputs
from .services.pipeline import (
    run_structure_cleanup_agent,
    run_citation_agent,
    run_template_compliance_agent,
    run_debug_agent,
    run_qa_agent,
)
from .services.qa import basic_qa_checks


@shared_task(bind=True)
def run_conversion_pipeline(self, job_id: str):
    job = ConversionJob.objects.get(id=job_id)
    job.status = ConversionJob.STATUS_PROCESSING
    job.last_error = ""
    job.save(update_fields=["status", "last_error"])

    work_dir = Path(tempfile.mkdtemp(prefix=f"job_{job_id}_"))

    try:
        docx_path = work_dir / "input.docx"
        with job.docx_file.open("rb") as src, open(docx_path, "wb") as dst:
            dst.write(src.read())

        bib_path = None
        if job.bib_file:
            bib_path = work_dir / "input.bib"
            with job.bib_file.open("rb") as src, open(bib_path, "wb") as dst:
                dst.write(src.read())

        raw_tex_path = work_dir / "raw.tex"
        convert_docx_to_tex(docx_path, raw_tex_path)

        raw_tex = raw_tex_path.read_text(encoding="utf-8")

        structured_tex = run_structure_cleanup_agent(raw_tex)

        bib_content = ""
        if bib_path and bib_path.exists():
            bib_content = bib_path.read_text(encoding="utf-8")

        tex_with_citations, refs_bib = run_citation_agent(
            structured_tex,
            bib_content,
            template_name=job.template_choice.name,
        )

        (work_dir / "refs.bib").write_text(refs_bib, encoding="utf-8")

        templated_tex = run_template_compliance_agent(
            tex_with_citations,
            template_name=job.template_choice.name,
            template_rules="Template rules to be defined per template.",
        )

        main_tex_path = work_dir / "main.tex"
        main_tex_path.write_text(templated_tex, encoding="utf-8")

        compile_ok, compile_log_path = compile_latex_with_retry(
            main_tex_path, work_dir, max_attempts=3, debug_agent=run_debug_agent
        )

        qa_data = basic_qa_checks(work_dir, compile_ok, compile_log_path)

        qa_report = run_qa_agent(
            filename=job.docx_file.name,
            template_name=job.template_choice.name,
            compile_status="success" if compile_ok else "failed",
            **qa_data,
        )

        zip_path, pdf_path = store_outputs(work_dir)

        with open(pdf_path, "rb") as f:
            job.output_pdf.save(f"{job.id}.pdf", f, save=False)

        with open(zip_path, "rb") as f:
            job.output_zip.save(f"{job.id}.zip", f, save=False)

        job.qa_report = qa_report
        job.completed_at = timezone.now()
        job.status = (
            ConversionJob.STATUS_READY if compile_ok else ConversionJob.STATUS_QA
        )
        job.save()

    except Exception as exc:
        job.status = ConversionJob.STATUS_FAILED
        job.last_error = str(exc)
        job.completed_at = timezone.now()
        job.save()
        raise
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)

