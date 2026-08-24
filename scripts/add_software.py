import json,sys
from pathlib import Path
from urllib.parse import urlparse
name=sys.argv[1].strip(); u=urlparse(sys.argv[2].strip())
parts=[x for x in u.path.split("/") if x]
if not name or u.scheme!="https" or u.netloc.lower() not in {"github.com","www.github.com"} or len(parts)<2: raise SystemExit("入力を確認してください")
url=f"https://github.com/{parts[0]}/{parts[1]}/releases"
p=Path("software.json"); a=json.loads(p.read_text(encoding="utf-8"))
if any(x["url"].lower()==url.lower() for x in a): raise SystemExit("登録済みです")
a.append({"name":name,"url":url}); a.sort(key=lambda x:x["name"].casefold())
p.write_text(json.dumps(a,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
