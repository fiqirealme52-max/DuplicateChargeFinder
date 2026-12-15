"""Duplicate Charge Finder entry writer.

Writes the entry text verbatim, plus one trailing newline.
"""

_ENTRY_TEXT = """PAID TWICE? ONE CELL FINDS DUPLICATE VENDOR CHARGES (Sheets)

Paste in F1, beside invoices A:D (Invoice|Vendor|Amount|Date):
=QUERY(A2:D,"select B,C,count(A),sum(C) where A is not null group by B,C having count(A)>1 label B 'Vendor',C 'Amount',count(A) 'Times',sum(C) 'At risk'",0)

Input:
INV-101|Acme Print|240|03 Dec
INV-118|Northwind|89|05 Dec
INV-104|Acme Print|240|04 Dec
INV-121|Acme Print|240|09 Dec
Result (spills itself):
Vendor|Amount|Times|At risk
Acme Print|240|3|720

Use before every payment run: instead of eyeballing 500 rows for an hour, you see only vendor+amount pairs billed twice+, money at risk totalled.

Checklist:
- Amounts as text ("240") won't group with numbers: Format>Number.
- "Acme Print " (trailing space) is another vendor: TRIM the import.
- Rent/subscriptions repeat legitimately: check invoice no./date first.
- Blank invoice numbers are skipped: fill column A or rows stay invisible.
- Exact amounts only: a duplicate with tax added needs a vendor-level look."""


def _pick_destination():
    import os

    preferred_dir = "/output"
    try:
        os.makedirs(preferred_dir, exist_ok=True)
        probe = os.path.join(preferred_dir, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join(preferred_dir, "entry.txt")
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main():
    destination = _pick_destination()
    payload = _ENTRY_TEXT + "\n"
    try:
        with open(destination, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)
    except OSError:
        fallback = "entry.txt"
        with open(fallback, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)


if __name__ == "__main__":
    main()
