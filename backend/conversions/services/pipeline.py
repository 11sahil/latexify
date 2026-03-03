from textwrap import dedent

from .anthropic_client import get_client


def _sonnet():
    return get_client()


def _haiku():
    return get_client()


def run_structure_cleanup_agent(pandoc_output: str) -> str:
    client = _sonnet()
    prompt = dedent(
        """
        You are a LaTeX formatting expert. You will receive raw LaTeX output 
        from Pandoc (converted from a Word document). Your job is to:

        1. Fix heading hierarchy (\\section, \\subsection, \\subsubsection) — 
           ensure logical nesting, no skipped levels.
        2. Clean up caption formatting for figures and tables 
           (\\caption{} must be grammatically complete).
        3. Normalise whitespace: remove double blank lines, fix spacing 
           around environments.
        4. Wrap any bare URLs in \\url{}.
        5. Do NOT change any mathematical content.
        6. Do NOT add, remove, or fabricate any citations.
        7. Return ONLY the corrected LaTeX source. No explanation. No markdown fences.

        RAW LATEX INPUT:
        {pandoc_output}
        """
    ).format(pandoc_output=pandoc_output)

    msg = client.messages.create(
        model="claude-3.5-sonnet-20241022",
        max_tokens=8000,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text


def run_citation_agent(structured_tex: str, bib_content: str, template_name: str):
    client = _sonnet()
    prompt = f"""
You are a BibTeX and citation expert. You will receive:
- A LaTeX document with inline citation markers (may be in Word citation 
  style, numbered, or author-year)
- Optionally: a BibTeX or RIS file

Your job is to:
1. Identify all citation references in the document.
2. If a BibTeX file is provided, map citations to their BibTeX keys 
   and replace with \\cite{{key}}.
3. If no BibTeX file is provided, convert any structured reference list 
   at the end of the document into valid BibTeX entries in a refs.bib file.
4. Replace all inline citations with \\cite{{}} commands.
5. Add \\bibliography{{refs}} and \\bibliographystyle{{}} appropriate for 
   the template: {template_name}.
6. Return TWO blocks separated by ===SPLIT===:
   Block 1: The updated .tex content
   Block 2: The refs.bib content
   No explanation. No markdown fences.

LATEX DOCUMENT:
{structured_tex}

BIBTEX FILE (may be empty):
{bib_content}

TARGET TEMPLATE: {template_name}
"""
    msg = client.messages.create(
        model="claude-3.5-sonnet-20241022",
        max_tokens=8000,
        messages=[{"role": "user", "content": prompt}],
    )
    full = msg.content[0].text
    tex, _, bib = full.partition("===SPLIT===")
    return tex.strip(), bib.strip()


def run_template_compliance_agent(
    tex_with_citations: str, template_name: str, template_rules: str
) -> str:
    client = _sonnet()
    prompt = f"""
You are a LaTeX template compliance specialist. You will receive a LaTeX 
document and must adapt it to fully comply with the target template.

Target template: {template_name}
Template rules:
- {template_rules}

Your job is to:
1. Replace the \\documentclass line with the correct class for this template.
2. Restructure the preamble to match template requirements 
   (required packages, correct options).
3. Fix author/affiliation blocks to match template macros.
4. Ensure abstract is in the correct environment.
5. Add any required boilerplate sections the template mandates.
6. Do NOT alter the body text, equations, or citations.
7. Return ONLY the corrected LaTeX. No explanation. No markdown fences.

LATEX INPUT:
{tex_with_citations}
"""
    msg = client.messages.create(
        model="claude-3.5-sonnet-20241022",
        max_tokens=8000,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text


def run_debug_agent(tex_source: str, compile_log: str) -> str:
    client = _sonnet()
    prompt = f"""
You are a LaTeX compilation debugger. The LaTeX document below failed 
to compile. You will receive the .tex source and the pdflatex error log.

Your job is to:
1. Read the error log carefully and identify the root causes.
2. Make the MINIMAL changes to fix each error.
3. Common fixes: add missing \\usepackage{{}}, fix unclosed environments, 
   escape special characters (%, &, $, #, _), fix broken \\ref{{}} or 
   \\cite{{}} commands, fix figure paths.
4. Do NOT rewrite sections. Do NOT change content.
5. Return ONLY the corrected LaTeX. No explanation. No markdown fences.

ERROR LOG:
{compile_log}

LATEX SOURCE:
{tex_source}
"""
    msg = client.messages.create(
        model="claude-3.5-sonnet-20241022",
        max_tokens=8000,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text


def run_qa_agent(
    filename,
    template_name,
    compile_status,
    page_count,
    unresolved_cites,
    missing_figures,
    warnings,
):
    client = _haiku()
    prompt = f"""
You are a technical QA analyst for LaTeX documents. Based on the 
compilation results and checks below, write a clear QA report for 
the user (a researcher, not a developer).

Format the report as markdown with these sections:
## Conversion Summary
## What Was Done Well
## Issues Found (if any)
## Warnings (non-blocking)
## Recommendations

Tone: professional, concise, helpful. Max 400 words.

JOB DETAILS:
- Source file: {filename}
- Target template: {template_name}
- Compile status: {compile_status}
- Page count: {page_count}
- Unresolved citations: {unresolved_cites}
- Missing figures: {missing_figures}
- Compile warnings: {warnings}
"""
    msg = client.messages.create(
        model="claude-3-haiku-20241022",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text

