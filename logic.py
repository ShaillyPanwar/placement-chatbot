from data import DEFAULT_PLACEMENT_DATA

companies = DEFAULT_PLACEMENT_DATA

def find_company(query):
    query = query.lower()
    for c in companies:
        if c["company_name"].lower() in query:
            return c
    return None


def handle_company_query(company):
    return (
        f"Company: {company['company_name']}\n"
        f"CTC: {company['ctc']}\n"
        f"CGPA Required: {company['cgpa_requirement']}\n"
        f"Branches: {', '.join(company['eligible_branches'])}\n"
        f"Stipend: {company['stipend']}\n"
        f"Drive Date: {company['drive_date']}\n"
        f"Deadline: {company['application_deadline']}\n"
        f"Process: {' → '.join(company['selection_process'])}"
    )


def handle_highest_salary():
    c = max(companies, key=lambda x: float(x["ctc"].split()[0]))
    return f"Highest paying company is {c['company_name']} with {c['ctc']}"


def handle_lowest_salary():
    c = min(companies, key=lambda x: float(x["ctc"].split()[0]))
    return f"Lowest paying company is {c['company_name']} with {c['ctc']}"


def handle_cgpa_query(query):
    for c in companies:
        if str(c["cgpa_requirement"]) in query:
            return f"{c['company_name']} requires {c['cgpa_requirement']} CGPA"
    return None


def handle_branch_query(query):
    result = []
    for c in companies:
        for b in c["eligible_branches"]:
            if b.lower() in query:
                result.append(c["company_name"])
    if result:
        return f"Eligible companies: {', '.join(set(result))}"
    return None


def handle_stipend_query(query):
    for c in companies:
        if c["company_name"].lower() in query:
            return f"{c['company_name']} stipend is {c['stipend']}"
    return None


def handle_drive_query(query):
    for c in companies:
        if c["company_name"].lower() in query:
            return f"{c['company_name']} drive date is {c['drive_date']}"
    return None


def handle_process_query(query):
    for c in companies:
        if c["company_name"].lower() in query:
            return f"{c['company_name']} process: {' → '.join(c['selection_process'])}"
    return "Most companies have 3 rounds: Test → Technical → HR"


def handle_stats():
    best = max(companies, key=lambda x: x["placement_stats"]["2023"]["total_offers"])
    return f"Most offers: {best['company_name']} ({best['placement_stats']['2023']['total_offers']} offers)"


def chatbot_response(query):
    q = query.lower()

    # Direct company
    company = find_company(q)
    if company:
        return handle_company_query(company)

    # Salary
    if "highest" in q:
        return handle_highest_salary()
    if "lowest" in q:
        return handle_lowest_salary()

    # CGPA
    if "cgpa" in q:
        res = handle_cgpa_query(q)
        if res: return res

    # Branch
    if "eligible" in q:
        res = handle_branch_query(q)
        if res: return res

    # Stipend
    if "stipend" in q:
        res = handle_stipend_query(q)
        if res: return res

    # Drive date
    if "drive" in q:
        res = handle_drive_query(q)
        if res: return res

    # Process
    if "process" in q or "interview" in q:
        return handle_process_query(q)

    # Stats
    if "offers" in q:
        return handle_stats()

    return None