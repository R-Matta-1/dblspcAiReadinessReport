#!/usr/bin/env python3

from __future__ import annotations

import datetime as _dt
import pathlib
import subprocess
import sys
import tempfile
import DefiningClasses
import xhtml2pdf.pisa as pisa
#import AiGeneration
from PDFMaker.Assets.gradients import bar_uri


# inside Generate_html_report, after creating env

#DefiningClasses.Area
#DefiningClasses.AreaType
# [ Area -> {score: "", name:  DefiningClasses.AreaType, dict(Questions)}]
from jinja2 import Environment, FileSystemLoader



def Generate_html_report(form: DefiningClasses.Form):
    env = Environment(
      loader=FileSystemLoader("PDFMaker/Assets")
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
    return html


def RenderToPDF(html):
    with open("output.pdf", "wb") as pdf_file:
        pisa.CreatePDF(html, dest=pdf_file)

def GenerateReport(form: DefiningClasses.Form):
   # AiGeneration.AiInsightGeneration(form)
    html = Generate_html_report(form)
    RenderToPDF(html)
    return "output.pdf"

RenderToPDF(Generate_html_report(DefiningClasses.test_form))
    