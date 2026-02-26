import xml.etree.ElementTree as ET
import csv

def strip_ns(tag: str) -> str:
    return tag.split("}")[-1] if "}" in tag else tag

def parse_iso20022(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    payments = []

    for tx in root.iter():
        if strip_ns(tx.tag).lower() == "cdttrftxinf":
            amount = endtoend = uetr = None

            for node in tx.iter():
                t = strip_ns(node.tag).lower()
                if t == "instdamt":
                    amount = (node.text or "").strip()
                elif t == "endtoendid":
                    endtoend = (node.text or "").strip()
                elif t == "uetr":
                    uetr = (node.text or "").strip()

            payments.append({
                "Amount": amount,
                "EndToEndId": endtoend,
                "UETR": uetr
            })

    return payments

def key(p):
    # Matching key for recon
    return (p.get("UETR"), p.get("EndToEndId"), p.get("Amount"))

def reconcile(list1, list2):
    set2 = {key(p) for p in list2}

    matched = []
    unmatched_1 = []

    for p in list1:
        if key(p) in set2:
            matched.append(p)
        else:
            unmatched_1.append(p)

    set1 = {key(p) for p in list1}
    unmatched_2 = [p for p in list2 if key(p) not in set1]

    return matched, unmatched_1, unmatched_2

def export_csv(filename, rows):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["UETR", "EndToEndId", "Amount"])
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    file1 = r"test_data\sample1.xml"
    file2 = r"test_data\sample2.xml"

    p1 = parse_iso20022(file1)
    p2 = parse_iso20022(file2)

    matched, unmatched_1, unmatched_2 = reconcile(p1, p2)

    print("\n====== RECON SUMMARY ======")
    print(f"File1 total: {len(p1)}")
    print(f"File2 total: {len(p2)}")
    print(f"Matched:     {len(matched)}")
    print(f"Unmatched in File1: {len(unmatched_1)}")
    print(f"Unmatched in File2: {len(unmatched_2)}")

    export_csv("matched.csv", matched)
    export_csv("unmatched_file1.csv", unmatched_1)
    export_csv("unmatched_file2.csv", unmatched_2)

    print("\nCSV files created:")
    print(" - matched.csv")
    print(" - unmatched_file1.csv")
    print(" - unmatched_file2.csv")