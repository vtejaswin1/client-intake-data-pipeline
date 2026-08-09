"""
TODO: Implement clean_enrollments().
"""


def clean_enrollments(raw_rows: list[str]) -> list[dict]:
    """
    Each item in raw_rows is a raw CSV-style line, e.g.:

        "  Jordan Lee , jordan@email.com, Product Manager , Interested in the AI course \\n"

    Return a list of dicts:
        {"name": ..., "email": ..., "role": ..., "message": ...}

    Requirements:
    - Strip whitespace from every field (and the trailing newline).
    - Title-case the name.
    - Lowercase the email.
    - Skip blank/empty lines entirely.
    - Skip rows that don't have exactly 4 comma-separated fields.
    - Skip rows where the cleaned name or cleaned email is empty.
    - The role and message fields may legitimately be empty after
      cleaning -- don't skip a row just because of that.
    """
    #raise NotImplementedError("Implement clean_enrollments")
    cleaned_leads = []
    if not isinstance(raw_rows, list):
        return cleaned_leads

    for row in raw_rows:
        if not isinstance(row, str):
            continue
        
        if not row.strip():
            continue
        fields = row.split(",")

        if len(fields)!=4:
            continue
        name, email, role, message = [ field.strip() for field in fields]
        name = name.title()
        email=email.lower()

        if not name or not email:
            continue
        cleaned_leads.append(
            {
                "name":name,
                "email":email,
                "role":role,
                "message":message,
            }
        )
    return cleaned_leads
