raw = [{"name": " Anjan ", "age": "25"}, {"name": "Sara", "age": None}, {"name": "Tanvir", "age": "30"}]

def clean(row):
    return {"name": row["name"].strip().title(), "age": int(row["age"]) if row["age"] else 0}

cleaned = [clean(r) for r in raw if r["name"].strip()]
print(cleaned)
