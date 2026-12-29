# The Project

A platform that enables the following:

1. DBLSPC creates a link and sends it to a potential client.
2. the client awnsers questions as found in [This PDF](<ProjectDetalis/AI Readiness Quick Check_ Scoring Model.docx.pdf>)
3. The client recieves a agenticly gerated document (possibly derived from a template / ) outlining tools that could
   a. The PDF and AI follows the rules as outlined in [This document](<ProjectDetalis/AI Readiness Quick Check_ Program Materials.docx.pdf>).
   b. It is possible that this document can be integrated using Chunking and RAG / lexical search

### Additional Capability

Saving the client's progress even after leaving
A progress bar.
limited / short written portion, mostly Multiple choice / ranking questions

# Parts

Challenge project approach
The build has four parts, all in Python.

1. Scoring model (rule-based). dblspc provides a finished scoring model: 20 weighted
   questions across the five areas, five unscored profile questions, three readiness levels, a
   lead fit tag, and the rules AI recommendations must follow. Fellows implement it exactly
   as written, so the same answers always get the same score.
2. Streamlit app. A branded questionnaire with lead capture (name, company, email), live
   scoring, a simple chart by area, and a downloadable one-page PDF report.
3. RAG recommendation engine. Fellows ingest dblspc's program materials with
   LangChain (chunk, embed, store in ChromaDB). For each business, the system retrieves
   the passages most relevant to its lowest-scoring areas and profile, then uses the OpenAI
   SDK to write two or three recommendations grounded in that content. Prompts and
   system instructions keep the output accurate, on-brand, and tied to its sources to limit
   hallucinations.
4. Evaluation. Fellows run 15 to 35 sample business profiles through the tool and compare
   each output to the recommendations dblspc consultants wrote for the same profile. They
   score each one on a simple rubric (relevance, accuracy, specificity, tone), using human
   review and optionally an LLM judge, and use the results to tune chunking, retrieval, and
   prompts

# ToDo

The Milestones are listed here [In the following document](<ProjectDetalis/Brookdale Sprinternship Challenge_ AI Readiness Quick Check.docx.pdf>)

## Week 1: Foundation and first report

● dblspc scoring model implemented in Python and verified against the worked example
(Harbor Point scores 34, Exploring)
● Streamlit questionnaire running with live scoring and lead capture
● dblspc materials chunked, embedded, and loaded into ChromaDB
● First end-to-end report generated for one sample business profile

## Week 2: Grounded recommendations and full test run

● RAG recommendations working, with retrieval targeted to each business's weakest areas
● Downloadable one-page PDF report with score, area chart, and recommendations
● Evaluation rubric agreed with dblspc
● All sample profiles run through the tool, with a first comparison against consultant
recommendations

## Week 3: Tune, prove, and present

● Chunking, retrieval, and prompts improved based on Week 2 results
● Second evaluation run, with a short write-up showing before and after scores
● Polished, demo-ready app and handoff notes so dblspc can take it live
● Final presentation covering how it works, what the evaluation showed, and recommended
next steps
Stretch goal
Adaptive follow-up questions: the AI asks two or three clarifying questions about the
business's weakest areas before it writes the report, then folds the answers into its
recommendations. The cohort can expand from there with dblspc.

# Less Official TODO (personal)

- make pdf template. (and learn how to use it in python) (Don't worry, I can figure it out cuz I'm the G.O.A.T.)
- figure out how to give the user a PDF in Streamlit
- agentic V RAG decision.
- integrate the AI model
