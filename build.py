from datetime import datetime, timezone
from pathlib import Path
from test_calc import add

#result = add(2, 3)
result = fac(7)
built = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

html = f"""<!DOCTYPE html>
<html>
<head><title>My CI/CD Practice, LWA !  Dec 30, 2026 ???  MBW</title></head>
<body>
  <h1>Hello from my pipeline!  MBW !!!!</h1>
  <p>Python says, factorials:  = {result}</p>
  <p>Built: {built}</p>
</body>
</html>
"""

Path("site").mkdir(exist_ok=True)
Path("site/index.html").write_text(html)
