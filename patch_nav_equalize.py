from pathlib import Path
p = Path('index.html')
text = p.read_text(encoding='utf-8')

# Replace topnav CSS block
old = '/* top navigation (sticky) */\n    .topnav { position: sticky; top: 18px; z-index: 60; display:flex; align-items:center; padding:10px 16px; margin:0 0 14px 0; border-radius:12px; background:var(--card); box-shadow:0 6px 20px rgba(10,20,40,0.06);}    \n    .topnav .nav-link{ color:var(--text); text-decoration:none; display:inline-flex; align-items:center; justify-content:center; padding:10px 16px; border-radius:999px; font-weight:700; margin-right:8px; background:rgba(15,76,255,0.04); border:1px solid transparent; transition: background .25s ease, color .25s ease, border-color .25s ease; }\n    .topnav .nav-link:hover{ background:rgba(15,76,255,0.12); }\n    .topnav .nav-link.active{ background:var(--accent); color:#ffffff; border-color:rgba(15,76,255,0.18); }\n'
if old in text:
    new = """/* top navigation (fixed) */
    :root{--nav-height:64px}
    .topnav{ position:fixed; top:0; left:0; right:0; z-index:1000; display:flex; justify-content:center; padding:6px 0; background:transparent; }
    .topnav .topnav-inner{ width:100%; max-width:1100px; padding:8px 16px; border-radius:12px; background:var(--card); box-shadow:0 6px 20px rgba(10,20,40,0.06); display:flex; align-items:center; }
    .topnav .topnav-buttons{ display:flex; gap:8px; flex-wrap:wrap; align-items:center; }
    .topnav .nav-link{ color:var(--text); text-decoration:none; display:inline-flex; align-items:center; justify-content:center; padding:10px 16px; border-radius:999px; font-weight:700; margin-right:8px; background:rgba(15,76,255,0.04); border:1px solid transparent; transition: background .25s ease, color .25s ease, border-color .25s ease; }
    .topnav .nav-link:hover{ background:rgba(15,76,255,0.12); }
    .topnav .nav-link.active{ background:var(--accent); color:#ffffff; border-color:rgba(15,76,255,0.18); }
    /* reserve space for fixed top nav via CSS var (JS updates var on load/resize) */
    body{ padding-top: calc(var(--nav-height) + 12px); }
"""
    text = text.replace(old, new, 1)
else:
    print('topnav CSS block not found')

# Wrap nav inner divs
old_nav = '<nav class="topnav card" aria-label="Primary navigation">\n    <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">'
if old_nav in text:
    new_nav = '<nav class="topnav" aria-label="Primary navigation">\n    <div class="topnav-inner">\n      <div class="topnav-buttons" style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">'
    text = text.replace(old_nav, new_nav, 1)
    # replace closing
    text = text.replace('\n  </nav>\n  <div class="container">', '\n      </div>\n    </div>\n  </nav>\n  <div class="container">', 1)
else:
    print('nav opening pattern not found or already wrapped')

# Improve equalizeHeader
old_eq = "      // equalize header-left min-height to sidebar height for visual balance\r\n      function equalizeHeader(){\r\n        const left = document.querySelector('.header-left.card');\r\n        const sidebar = document.querySelector('.sidebar');\r\n        if(!left || !sidebar) return;\r\n        left.style.minHeight = sidebar.offsetHeight + 'px';\r\n      }\r\n      window.addEventListener('load', equalizeHeader);\r\n      window.addEventListener('resize', ()=>{ document.querySelector('.header-left.card').style.minHeight = ''; setTimeout(equalizeHeader,120); });\r\n"
if old_eq in text:
    new_eq = """      // equalize header-left min-height to sidebar height for visual balance (limited)\r\n      function equalizeHeader(){\r\n        const left = document.querySelector('.header-left.card');\r\n        const sidebar = document.querySelector('.sidebar');\r\n        if(!left || !sidebar) return;\r\n        if(window.innerWidth <= 920){ left.style.minHeight = ''; return; }\r\n        const sidebarH = sidebar.offsetHeight;\r\n        const leftH = left.offsetHeight;\r\n        if(sidebarH > leftH){\r\n          const cap = 800; // prevent excessive empty space\r\n          const newH = Math.min(sidebarH, cap);\r\n          left.style.minHeight = newH + 'px';\r\n        } else {\r\n          left.style.minHeight = '';\r\n        }\r\n      }\r\n      window.addEventListener('load', ()=>{ equalizeHeader(); setTimeout(equalizeHeader,300); });\r\n      window.addEventListener('resize', ()=>{ document.querySelector('.header-left.card').style.minHeight = ''; setTimeout(equalizeHeader,120); });\r\n"""
    text = text.replace(old_eq, new_eq, 1)
else:
    print('equalize block not found')

p.write_text(text, encoding='utf-8')
print('patched file')
