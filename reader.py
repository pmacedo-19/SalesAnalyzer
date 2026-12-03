import csv , re

SEEN_IDS = set()

def read_csv(csv_file = "Data/sales.csv"):
    rows = {}
    with open(csv_file, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        row_number = 1
        for row in reader:
            key = str(row_number)  # Assuming "row_number" is a unique identifier for each row
            rows[key] = row
            row_number += 1
            #print(row)
    return rows



def validate_row(rows):
    required_fields = ["transaction_id", "date","product", "quantity", "unit_price"]
    for field in required_fields:
        if field not in rows or not rows[field] or not rows[field].strip():
            return False
        if field == "quantity":
            try:
                if int(rows[field]) <= 0:
                    return False
            except ValueError:
                return False
        if field == "unit_price":
            try:
                if float(rows[field]) < 0 and float(rows[field]) != float('nan') and float(rows[field]) != float('inf'):
                    return False
            except ValueError:
                return False
        if field == "date":
            try:
                import datetime
                datetime.datetime.strptime(rows[field], "%Y-%m-%d")
                if not re.fullmatch(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$", rows[field]):
                    return False
            except ValueError:
                return False
        if field == "transaction_id":
            if rows[field] in SEEN_IDS:
                return False
            SEEN_IDS.add(rows[field])

    
    return True

rows = read_csv()
for key, row in rows.items():
    print(f"Row {key} valid: {validate_row(row)}")