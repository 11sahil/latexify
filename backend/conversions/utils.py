from django.core.files.storage import default_storage


def build_download_urls(job):
    urls = {}
    if job.output_pdf:
        urls["pdf_url"] = default_storage.url(job.output_pdf.name)
    if job.output_zip:
        urls["zip_url"] = default_storage.url(job.output_zip.name)
    return urls

