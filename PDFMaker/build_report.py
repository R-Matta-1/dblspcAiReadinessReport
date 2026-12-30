#!/usr/bin/env python3

from __future__ import annotations

import datetime as _dt
import pathlib
import subprocess
import sys
import tempfile
import DefiningClasses

#DefiningClasses.Area
#DefiningClasses.AreaType
# [ Area -> {score: "", name:  DefiningClasses.AreaType, dict(Questions)}]
from jinja2 import Environment, FileSystemLoader



def Generate_html_report(form: DefiningClasses.Form):
    env = Environment(
      loader=FileSystemLoader("PDFMaker/Assets")
    )

    template = env.get_template("Template.html")    

    html = template.render(
        client_name=form.client_name,
        report_date=form.report_date,
        areas=form.areas,
        overall_statement="Your organization demonstrates...",
        finalVerdict=form.finalVerdict
    )
    return html

with open("example.html", "w", encoding="utf-8") as file:
    file.write(Generate_html_report(DefiningClasses.test_form))


def RenderToPDF():
    ...

    
    
    