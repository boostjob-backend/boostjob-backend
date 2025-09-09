import os, datetime
def create_email_draft_placeholder(to_email: str, subject: str, body: str, attachments: list[str] = None, out_dir: str = "storage"):
    os.makedirs(out_dir, exist_ok=True)
    ts = datetime.datetime.utcnow().strftime("%Y%m%d%H%M%S")
    fname = os.path.join(out_dir, f"draft_{ts}.eml")
    lines = [f"To: {to_email}", f"Subject: {subject}", "", body, ""]
    if attachments:
        lines.append("Attachments:"); lines += [f" - {a}" for a in attachments]
    with open(fname, "w", encoding="utf-8") as f: f.write("\n".join(lines))
    return fname
