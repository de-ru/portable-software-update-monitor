import html,json
from datetime import datetime,timezone
from pathlib import Path
from urllib.request import Request,urlopen
from xml.etree import ElementTree as ET
N={"a":"http://www.w3.org/2005/Atom"}
def get(x):
 try:
  with urlopen(Request(x["url"]+".atom",headers={"User-Agent":"update-monitor"}),timeout=20) as q: z=ET.fromstring(q.read())
  e=z.find("a:entry",N); d=datetime.fromisoformat(e.findtext("a:updated",namespaces=N).replace("Z","+00:00")); l=e.find("a:link",N)
  return {**x,"date":d.date().isoformat(),"ts":d.timestamp(),"link":l.get("href"),"err":""}
 except Exception as ex:return {**x,"date":"取得失敗","ts":-1,"link":x["url"],"err":str(ex)}
def h(v):return html.escape(str(v),quote=True)
a=[get(x) for x in json.loads(Path("software.json").read_text(encoding="utf-8"))];a.sort(key=lambda x:-x["ts"])
rows="".join(f'<tr><td><a href="{h(x["link"])}">{h(x["name"])}</a></td><td title="{h(x["err"])}">{h(x["date"])}</td></tr>' for x in a) or '<tr><td colspan="2">まだ登録されていません</td></tr>'
now=datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M %Z")
doc=f"""<!doctype html><html lang='ja'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width'><title>ポータブルソフト更新確認</title><style>body{{font-family:system-ui;max-width:800px;margin:40px auto;padding:0 16px;background:#f6f8fa}}table{{width:100%;border-collapse:collapse;background:white}}th,td{{padding:14px;border:1px solid #ddd;text-align:left}}a{{color:#0969da}}</style></head><body><h1>ポータブルソフト更新確認</h1><p>最終確認: {h(now)}</p><table><tr><th>ソフト</th><th>最終アップデート日</th></tr>{rows}</table></body></html>"""
Path("public").mkdir(exist_ok=True);Path("public/index.html").write_text(doc,encoding="utf-8")
