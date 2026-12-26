# Scenario - Document Versioning and Secure Enterprise retrieval

records = [
    {"doc_id":'B', "version":2, "active":True, "title":"Beta 2"},
    {"doc_id":'A', "version":3, "active":False, "title":"Archieved"},
    {"doc_id":'B', "version":1, "active":True, "title":"Beta 1"},
    {"doc_id":'A', "version":2, "active":True, "title":"Alpha"},
    {"doc_id":'C', "version":1, "active":True, "title":"Gamma"},
]

def latest_records(n):
    out = []
    i = n[0]
    for j in range(1, len(n)):
        if i['active'] == True:
            if i['version'] > n[j]['version'] :
                out.append((i))
            else:
                i = n[j]
    return out
print(latest_records(records))