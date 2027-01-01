#!/usr/bin/env python3

from __future__ import annotations

import datetime as _dt
import bleach
import pathlib
import subprocess
import sys
import tempfile
import DefiningClasses
import xhtml2pdf.pisa as pisa
import AiGeneration
from PDFMaker.Assets.gradients import bar_uri


# inside Generate_html_report, after creating env

from jinja2 import Environment, FileSystemLoader , select_autoescape



def Generate_html_report(form: DefiningClasses.Form):
    env = Environment(
      loader=FileSystemLoader("PDFMaker/Assets"),
      autoescape=select_autoescape(["html", "xml"])
    )
    env.globals["bar_uri"] = bar_uri   # lets the template call bar_uri(score)

    template = env.get_template("Template.html")    
    html = template.render(
        client_name=form.client_name,
        report_date=form.report_date,
        areas=form.areas,
        finalVerdict=form.finalVerdict,
        QuickWins=form.QuickWins
    )
    
    clean_html = bleach.clean(
    html,
    tags=["p", "b", "i", "em", "strong"],
    strip=True
)

    return clean_html


def RenderToPDF(html):
    with open("output.pdf", "wb") as pdf_file:
        pisa.CreatePDF(html, dest=pdf_file)

def GenerateReport(form: DefiningClasses.Form):
    form = AiGeneration.AiInsightGeneration(form)
    html = Generate_html_report(form)
    RenderToPDF(html)
    return "output.pdf"


if __name__ == "__main__":
    RenderToPDF(Generate_html_report(DefiningClasses.test_form))
    
    
    