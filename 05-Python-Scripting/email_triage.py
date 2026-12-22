"""Inspect an offline EML file without opening attachments or visiting URLs."""
import argparse
import hashlib
import re
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from html.parser import HTMLParser
from pathlib import Path
from common import output

# Collect links from HTML attributes without loading remote content.
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
    def handle_starttag(self, tag, attrs):
        self.urls.extend(v for k,v in attrs if k in ("href","src","action") and v and v.startswith(("http://","https://")))

# Defang URLs, compare sender addresses, and fingerprint decoded attachment bytes.
def inspect(path):
    msg = BytesParser(policy=policy.default).parsebytes(Path(path).read_bytes())
    sender = parseaddr(str(msg.get("From","")))[1]
    reply = parseaddr(str(msg.get("Reply-To","")))[1]
    links, attachments = set(), []
    for part in msg.walk():
        if part.is_multipart():
            continue
        if part.get_filename() or part.get_content_disposition() == "attachment":
            data = part.get_payload(decode=True) or b""
            attachments.append({"filename":part.get_filename(),"size":len(data),"sha256":hashlib.sha256(data).hexdigest()})
        elif part.get_content_type() in ("text/plain","text/html"):
            body = part.get_payload(decode=True) or b""
            body = body.decode(part.get_content_charset() or "utf-8", errors="replace")
            links.update(re.findall(r'https?://[^\s<>"\']+',body))
            if part.get_content_type() == "text/html":
                parser=Links()
                parser.feed(body)
                links.update(parser.urls)
    return {"subject":str(msg.get("Subject","")),"from":sender,"reply_to":reply,
            "reply_to_differs":bool(reply and sender.casefold()!=reply.casefold()),
            "links":sorted(x.replace("https://","hxxps://").replace("http://","hxxp://").replace(".","[.]") for x in links),
            "attachments":attachments,"note":"Address differences warrant review; they do not prove phishing."}

# Accept a local message and emit a JSON summary.
if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("eml")
    output(inspect(p.parse_args().eml))
