from pathlib import Path
import base64
page=Path('index.html').read_text()
for name in ('road','car','garden'):
    page=page.replace(name+'.png','data:image/png;base64,'+base64.b64encode(Path(name+'.png').read_bytes()).decode())
Path('碰碰锤.html').write_text(page)
