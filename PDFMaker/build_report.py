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

## Testy test data
areas = [
    DefiningClasses.Area(
        name="Business Development & Sales",
        score=85,
        AIstatement=(
            "Your organization demonstrates strong potential for AI "
            "integration in sales and business development. Existing "
            "customer acquisition processes could benefit from automated "
            "lead qualification and AI-assisted communication."
        )
    ),

    DefiningClasses.Area(
        name="Production and Workflow",
        score=62,
        AIstatement=(
            "Some production workflows are already structured, but "
            "significant opportunities remain for automation. Repetitive "
            "administrative tasks could be streamlined through AI-powered "
            "workflow tools."
        )
    ),

    DefiningClasses.Area(
        name="Client Experience",
        score=45,
        AIstatement=(
            "Customer interactions currently rely heavily on manual "
            "processes. AI-powered support systems, automated follow-ups, "
            "and personalized communication could improve responsiveness "
            "and customer satisfaction."
        )
    ),

    DefiningClasses.Area(
        name="Back Office",
        score=90,
        AIstatement=(
            "Your back-office operations demonstrate a high level of "
            "readiness for AI adoption. Existing digital processes provide "
            "a strong foundation for document processing, reporting, "
            "and administrative automation."
        )
    ),

    DefiningClasses.Area(
        name="Data And Governance",
        score=35,
        AIstatement=(
            "Data organization and governance represent areas requiring "
            "attention before broader AI adoption. Establishing consistent "
            "data management practices and clear usage policies should "
            "be a priority."
        )
    ),

    DefiningClasses.Area(
        name="Profile",
        score=0,
        AIstatement=(
            "Your organization has a reasonable foundation for AI "
            "implementation. With targeted improvements to existing "
            "infrastructure and staff familiarity, adoption could be "
            "expanded across multiple departments."
        )
    )
]

# Test Form
form = DefiningClasses.Form(
    report_date="December 29, 2026",
    client_name="Example Company",
    Industry="Technology",
    NumEmployees=500,
    BiggestGoal="Expand AI capabilities",
    TimeFrame="Next 12 months",
    areas=areas
)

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
        recommendations="Consider beginning with..."
    )
    return html

with open("example.html", "w", encoding="utf-8") as file:
    file.write(Generate_html_report(form))


def RenderToPDF():
    ...

    
    
    