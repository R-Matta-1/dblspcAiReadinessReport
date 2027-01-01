import DefiningClasses
from DefiningClasses import AreaType

Playbooks = {
    DefiningClasses.AreaType.BDAndSales.value: """
## Sales and Business Development

**What good looks like:** every lead is captured in one place, followed up on time, and prioritized by fit, so the owner isn't the bottleneck for growth.

**Writing the AI statement:**
Evaluate how the business currently handles lead generation, tracking, follow-ups, prospect research, and proposals based on the provided answers.

Consider the company's industry and business model when interpreting its sales process. For example, a business that relies on repeat customers and referrals may have very different sales needs from one that actively pursues new prospects.

Identify the most important strengths and gaps in the current process. Consider whether:
- Leads are tracked centrally or scattered across inboxes, notebooks, and personal memory.
- Follow-ups are consistent or depend on individual employees remembering.
- A CRM or spreadsheet is being used effectively.
- Proposals and quotes are standardized or rebuilt each time.
- AI or automation is already being used to support sales activities.

Use the answers to describe the company's current situation and explain where AI could realistically improve its sales process.

Recommendations should follow the company's actual level of organization. For example, recommend establishing a simple CRM before introducing AI-powered lead scoring if leads are not currently tracked. A CRM the team actually uses beats a powerful one nobody opens.

Where appropriate, consider recommendations such as:
- Using AI to draft follow-up email templates so inquiries receive timely responses.
- Creating a shared proposal and quote template library, with AI drafting first versions using prospect details.
- Establishing written criteria for prioritizing leads.
- Using the business's own closed deals to inform lead scoring.
- Automating follow-up sequences and AI-assisted prospect research before first calls.

**Watch for:** businesses that want AI to "find more leads" before they can track the ones they already receive. Address the tracking process first.

""",

    DefiningClasses.AreaType.ProductionWorkflow.value: """
## Production and Workflow

**What good looks like:** the team's core work is written down, repetitive tasks are handled by templates, automation, or AI, and people spend their time on work that needs judgment.

**Writing the AI statement:**
Evaluate how the business performs its day-to-day work, including process documentation, repetitive tasks, internal communication, and existing automation.

Consider the company's industry and the nature of its actual work. A production company, consulting firm, and service provider will have different workflows and different opportunities for AI.

Identify the most important strengths and gaps in the current workflow. Consider whether:
- Core processes are documented or exist primarily in employees' heads.
- Repetitive tasks are performed manually or supported by templates and automation.
- Employees use AI tools, and whether that usage is consistent across the business.
- Existing software and systems work together or require employees to repeatedly transfer information.
- Employees have clear processes to follow when completing common tasks.

Use the answers to explain where AI could reduce repetitive work, improve consistency, or free employees to focus on tasks requiring human judgment.

Recommendations should build on the processes and tools the business already has. AI cannot reliably improve a process that nobody can clearly describe.

Where appropriate, consider recommendations such as:
- Documenting the most frequently performed processes step by step.
- Using approved AI tools for high-volume writing tasks, such as reminder emails, job summaries, and first drafts.
- Creating a shared prompt library so employees can use consistent AI workflows.
- Tracking time spent on tasks being improved to measure actual results.
- Connecting existing tools so information passes between systems without retyping.
- Automating multi-step workflows, such as intake to job to invoice, while keeping people involved in important approval steps.

**Watch for:** automating a broken process. If the steps are unclear or inconsistent, recommend documenting and simplifying them before introducing automation.

""",

    DefiningClasses.AreaType.ClientExperience.value: """
## Client Experience

**What good looks like:** clients get timely answers and updates without chasing one specific person, and the business hears what clients think.

**Writing the AI statement:**
Evaluate how the business communicates with clients, handles incoming questions, provides updates, and collects feedback.

Consider the company's industry, customer relationships, and typical client interactions. For example, a business providing ongoing professional services may need a different communication approach from one completing individual customer jobs.

Identify the most important strengths and gaps in the current client experience. Consider whether:
- Client communication depends on one particular employee or is handled through shared channels.
- Common questions have consistent answers and response procedures.
- Clients receive timely updates about jobs, orders, or engagements.
- The business uses templates, portals, or automated communication.
- Client feedback is actively collected and reviewed.

Use the answers to describe the current client experience and identify opportunities where AI could improve responsiveness, consistency, and communication.

Recommendations should prioritize reliable communication before introducing more complicated customer-facing AI.

Where appropriate, consider recommendations such as:
- Establishing a shared inbox or phone line and a clear response standard.
- Using AI to draft reply templates for common client questions.
- Providing automated status updates at important points in a job or engagement.
- Using AI to draft client reports and summaries.
- Routing incoming requests based on their type and urgency.
- Reviewing client feedback to identify recurring problems and trends.

**Watch for:** recommending customer-facing AI chat before the basics are solid. Reliable responses from people come first; chatbots come later, if at all.

""",

    DefiningClasses.AreaType.BackOffice.value: """
## Back Office

**What good looks like:** invoicing, scheduling, finances, and onboarding run on connected software with little retyping.

**Writing the AI statement:**
Evaluate how the business handles its internal administrative operations, including invoicing, scheduling, finances, employee onboarding, and recordkeeping.

Consider the company's size, industry, and operational complexity. A small business with a handful of employees may have very different administrative needs from a larger organization with multiple departments.

Identify the most important strengths and gaps in the current back-office processes. Consider whether:
- Administrative work is handled primarily through paper, spreadsheets, or dedicated software.
- Accounting, scheduling, payment, and job management systems are connected.
- Employees repeatedly enter the same information into different systems.
- Financial and operational reporting is performed manually or automatically.
- Employee onboarding and training have documented procedures.

Use the answers to explain how the business could reduce administrative overhead and improve the reliability of its internal operations.

Recommendations should consider the tools and processes already in place. Introducing AI is not necessarily the first priority if basic administrative software is missing.

Where appropriate, consider recommendations such as:
- Moving from paper-based administration to standard accounting and scheduling software.
- Connecting accounting systems to banking and payment platforms.
- Linking scheduling or job management tools to invoicing so completed work can generate invoices automatically.
- Using AI to summarize financial reports in plain language for the owner.
- Creating self-service onboarding and training materials.
- Using AI to turn an informal onboarding process into a documented new-hire checklist.

**Watch for:** back office is rarely where a small business wants to start. Recommend improvements here when it is clearly a significant gap or blocks progress in another area.

""",

    DefiningClasses.AreaType.DataAndGovernance.value: """
## Data and Governance

**What good looks like:** the team knows which AI tools are approved, what information must never go into them, where business data lives, and who makes technology decisions.

**Writing the AI statement:**
Evaluate how the business manages its information, technology decisions, AI usage, and data security.

Consider the company's industry and the type of information it handles. Insurance, legal, accounting, healthcare, staffing, and education businesses may handle regulated or sensitive personal information, making data governance particularly important.

Identify the most important strengths and gaps in the company's current approach. Consider whether:
- Employees have clear guidance on which AI tools they can use.
- There are rules about what business, client, or employee information can be entered into AI tools.
- Employees are already using AI tools independently without organizational oversight.
- Business data is stored in organized, accessible locations.
- Important systems and data have clearly identified owners.
- Someone is responsible for technology decisions and oversight.

Use the answers to explain how the business can adopt AI while maintaining appropriate control over its information and technology.

Recommendations should prioritize practical safeguards that allow employees to use AI confidently rather than presenting governance as a list of restrictions.

Where appropriate, consider recommendations such as:
- Establishing a one-page AI use policy covering approved tools, prohibited data, and who employees should ask for guidance.
- Providing employees with an approved, business-grade AI tool rather than leaving them to choose their own.
- Organizing shared business data and identifying who is responsible for maintaining it.
- Naming an employee or outside provider responsible for technology decisions.
- Providing short annual training on appropriate AI usage.
- Periodically reviewing whether employees are following established policies.
- Creating a simple technology plan that includes priorities and a budget.

For businesses handling regulated or sensitive information, recommend confirming the requirements specific to their industry before adopting AI tools.

**Watch for:** governance advice that sounds like a lecture. Frame it as what lets the team use AI confidently, not as a list of restrictions.

""",

    DefiningClasses.AreaType.CustomArea.value: """
## Custom Area

This area is dynamically generated for the individual business and does not have predefined playbook guidance.

Use the provided business information and multiple-choice answers to understand what this area covers, how the business currently handles it, and where AI could provide meaningful improvements.

Write an AI statement that:
- Accurately reflects the business's answers and current situation.
- Considers the company's industry, size, location, and other relevant business information.
- Identifies meaningful strengths and weaknesses in this area.
- Explains realistic opportunities for AI, automation, or process improvements.
- Provides recommendations that are appropriate for the company's circumstances.

Avoid generic recommendations. The statement should address the specific subject of the dynamically generated questions and remain relevant to the individual business.

"""
}



SALES = AreaType.BDAndSales.value
OPS = AreaType.ProductionWorkflow.value
CLIENT = AreaType.ClientExperience.value
OFFICE = AreaType.BackOffice.value
DATA = AreaType.DataAndGovernance.value

ExampleQuickWins = [
    {"industry_group": group, "quick_win": win, "area": area, "measure": measure}
    for group, win, area, measure in [
        ("B2B services", "Draft proposals and engagement letters from a shared template", SALES, "Time per proposal"),
        ("B2B services", "Summarize meeting notes into client follow-up emails", CLIENT, "Time from meeting to follow-up"),
        ("B2B services", "Draft renewal reminders and quote comparison summaries", OPS, "Hours saved per month"),
        ("B2B services", "Turn intake forms into first-draft client documents for review", OPS, "Drafting time per matter or client"),
        ("B2B services", "Write first-pass job descriptions and candidate summaries", OPS, "Time per placement"),
        ("Consumer services", "Write listing descriptions and social posts from a standard template", OPS, "Time per listing or post"),
        ("Consumer services", "Automated rebooking reminders and post-visit follow-ups", CLIENT, "Rebooking rate"),
        ("Consumer services", "Personalized win-back messages to inactive customers", SALES, "Customers who return"),
        ("Consumer services", "Turn staff notes into progress updates for customers or parents", CLIENT, "Time per update, retention"),
        ("Consumer services", "Reply templates for common inquiries and event or service proposals", SALES, "Response time to new inquiries"),
        ("Trades and home services", "Turn inspection notes and photos into written estimates", SALES, "Time from visit to estimate sent"),
        ("Trades and home services", "Service plan renewal and seasonal tune-up campaigns", SALES, "Renewals and booked jobs"),
        ("Trades and home services", "Review request texts after every completed job", CLIENT, "New reviews per month"),
        ("Trades and home services", "Follow-up messages on estimates that didn't book", SALES, "Estimates converted"),
        ("Trades and home services", "Plain-language job summaries on invoices", CLIENT, "Billing questions received"),
        ("Any", "One-page AI use policy and approved tool list", DATA, "Policy in place, staff acknowledged"),
        ("Any", "One-page new hire checklist from existing onboarding steps", OFFICE, "Time to onboard"),
    ]
]

