import DefiningClasses
import AiTools

NAMES= {"SBD": "Sales and BD", "PW": "Production and Workflow", "CX": "Client Experience", "DG": "Data and Governance", "BO": "Back Office"}
INDUSTRIES = ["B2B services", "Consumer services", "Trades and home services"]

#converts industry to wording used in the materials
def match_industry(industry):
    """ 
    Turn the team form's industry into the name used in the materials.
    """
    name = (industry or "").lower()
    if name in ("trades", "home services"):
        return "Trades and home services"
    return next((i for i in INDUSTRIES if i.lower() == name), "Any")

#finds k chunks, in closest meaning query
def search(store, query, k):
    """
    The k passage closest in meaning as (id, text) pairs.
    """
    docs = store.similarity_search(query, k=k)
    return [(d.metadata["id"], d.page_content) for d in docs]

#searches for an areas playbook and cautions
def set_guidance(store, area, level):
    """
    The area's playbook for this level and its cautions.
    """
    return search(store, f"Playbook: {NAMES[area]}. {level}. Watch for.",k=3)

#quick wins in area and type of business
def search_win(store, area, industry, query, k=2):
    """
    Quick wins for this area and this kind of business.
    """
    return search(store, f"{match_industry(industry)} quick win, {NAMES[area]}: {query}", k)

#finds line of text saved in Chroma store
def next_steps(store, level):
    """
    The closing message for this readiness level.
    """
    for text in store.get() ["documents"]:
        for line in text.split("\n"):
            if line.startswith(level + ":"):
                return line
    return ""
