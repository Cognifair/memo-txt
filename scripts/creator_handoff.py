"""Consume a live, purpose-bound Memo-Cardest creator handoff, not user consent."""
import hashlib
import http.client
import json
from pathlib import Path
import re


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def fingerprints(files):
    return [[path.name, file_sha(path)] for path in map(Path, files)]


def require_receipt(path, *, purpose, txt_sha, count, bindings=None):
    if path is None:
        raise ValueError("缺少检查平台写前回执；请先逐卡验收并把同批平台链接交给用户。")
    try:
        row = json.loads(Path(path).read_text(encoding="utf-8-sig"))
        match = re.fullmatch(r"http://127\.0\.0\.1:([1-9][0-9]{0,4})/", row["preview_url"])
        if (row["schema"] != 2 or row["purpose"] != purpose or row["txt_sha256"] != txt_sha
                or type(row["reviewed_cards"]) is not int or row["reviewed_cards"] != count or count < 1
                or row["bindings"] != (bindings if bindings is not None else {})
                or not match or int(match[1]) > 65535
                or not all(re.fullmatch(r"[0-9a-f]{64}", row[key]) for key in ("proof_sha256", "painted_media"))
                or not re.fullmatch(r"[0-9a-f]{32}", row["token"])):
            raise ValueError
        scope = {key: row[key] for key in ("purpose", "proof_sha256", "reviewed_cards", "bindings")}
        stamp = sha(json.dumps(scope, sort_keys=True, separators=(",", ":")).encode("ascii"))
    except (OSError, ValueError, TypeError, KeyError) as error:
        raise ValueError("检查平台回执无效或不匹配当前稿件、卡数、附件或操作；请按当前批次重新验收。") from error
    # No redirects, proxies, cookies, or requests to hosts from the receipt.
    connection = http.client.HTTPConnection("127.0.0.1", int(match[1]), timeout=2)
    try:
        connection.request("GET", "/handoff-health")
        response = connection.getresponse()
        if response.status != 200 or json.loads(response.read(1024)) != dict(
                txt_sha256=txt_sha, token=row["token"], media_sha256=row["painted_media"], scope_sha256=stamp):
            raise ValueError
    except (OSError, ValueError, http.client.HTTPException) as error:
        raise ValueError("同批检查平台不可访问或未加载已验收的稿件；请重新启动并交接后再试。") from error
    finally:
        connection.close()
    return row["preview_url"]


def require_txt_receipt(path, *, txt_sha, count):
    if path is None:
        raise ValueError("缺少检查平台写前回执；请先逐卡验收并交接。")
    try:
        paste = Path(path).resolve().with_name("web-paste.txt").read_bytes()
        text = paste.decode("utf-8")
    except (OSError, UnicodeError) as error:
        raise ValueError("找不到与回执同目录的已验收网页粘贴稿。") from error
    url = require_receipt(path, purpose="txt-import", txt_sha=txt_sha, count=count,
                          bindings={"web_paste_sha256": sha(paste)})
    return url, text
