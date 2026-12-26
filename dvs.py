# Scenario - Document Versioning and Secure Enterprise retrieval

def latest_active(records):
    latest = {}
    for record in records:
        doc_id = record["doc_id"]
        if doc_id not in latest or record["version"] > latest[doc_id]["version"]:
            latest[doc_id] = record

    out = []
    for doc_id in sorted(latest):
        record = latest[doc_id]
        if record["active"]:
            out.append((doc_id, record["version"], record["title"]))
    return out


records = [
    {"doc_id": "B", "version": 2, "active": True, "title": "Beta 2"},
    {"doc_id": "A", "version": 3, "active": False, "title": "Archived"},
    {"doc_id": "B", "version": 1, "active": True, "title": "Beta 1"},
    {"doc_id": "A", "version": 2, "active": True, "title": "Alpha"},
    {"doc_id": "C", "version": 1, "active": True, "title": "Gamma"},
]

assert latest_active(records) == [("B", 2, "Beta 2"), ("C", 1, "Gamma")]

assert latest_active([
    {"doc_id": "X", "version": 1, "active": True, "title": "Old"},
    {"doc_id": "X", "version": 2, "active": False, "title": "New"},
]) == []

assert latest_active([]) == []

print(latest_active(records))