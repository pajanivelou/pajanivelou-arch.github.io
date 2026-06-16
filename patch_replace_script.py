from pathlib import Path
p=Path('index.html')
text=p.read_text(encoding='utf-8')
start = text.find('<script>')
end = text.find('</script>', start)
if start==-1 or end==-1:
    print('script block not found')
else:
    new_script = '''<script>
    (function(){
      const nav = document.querySelector('.topnav');
      function navHeight(){ return nav ? nav.offsetHeight : 64; }
      function updateNavVar(){ document.documentElement.style.setProperty('--nav-height', navHeight() + 'px'); }
      updateNavVar(); window.addEventListener('resize', updateNavVar);

      // reveal observer
      const observer = new IntersectionObserver((entries)=>{
        entries.forEach(entry=>{
          if(entry.isIntersecting){
            entry.target.classList.add('active');
            observer.unobserve(entry.target);
          }
        });
      },{root:null,rootMargin:'0px 0px -10% 0px',threshold:0.12});

      const reveals = Array.from(document.querySelectorAll('.card, .gallery img, .section'));
      reveals.forEach((el,i)=>{
        el.classList.add('reveal');
        el.style.transitionDelay = (i * 80) + 'ms';
        observer.observe(el);
      });

      // scrollspy with offset
      const navLinks = Array.from(document.querySelectorAll('.nav-link'));
      const sectionObserver = new IntersectionObserver((entries)=>{
        entries.forEach(entry=>{
          if(entry.isIntersecting){
            const id = entry.target.id;
            navLinks.forEach(l=> l.classList.toggle('active', l.getAttribute('href') === '#'+id));
          }
        });
      },{root:null, rootMargin: `-${navHeight()}px 0px -40% 0px`, threshold:0});

      navLinks.forEach(link=>{
        const target = document.querySelector(link.getAttribute('href'));
        if(target) sectionObserver.observe(target);
        link.addEventListener('click', function(e){
          e.preventDefault();
          const t = document.querySelector(this.getAttribute('href'));
          if(!t) return;
          const y = t.getBoundingClientRect().top + window.pageYOffset - navHeight() - 8;
          window.scrollTo({top: y, behavior:'smooth'});
        });
      });

      // back-to-top
      const back = document.createElement('button');
      back.id = 'backToTop';
      back.title = 'Back to top';
      back.innerHTML = '↑';
      document.body.appendChild(back);
      back.addEventListener('click', ()=> window.scrollTo({top:0, behavior:'smooth'}));
      window.addEventListener('scroll', ()=>{ back.classList.toggle('show', window.scrollY > 300); });

      // equalize header-left min-height (capped)
      function equalizeHeader(){
        const left = document.querySelector('.header-left.card');
        const sidebar = document.querySelector('.sidebar');
        if(!left || !sidebar) return;
        if(window.innerWidth <= 920){ left.style.minHeight = ''; return; }
        const sidebarH = sidebar.offsetHeight;
        const leftH = left.offsetHeight;
        if(sidebarH > leftH){
          const cap = 600;
          const newH = Math.min(sidebarH, cap);
          left.style.minHeight = newH + 'px';
        } else {
          left.style.minHeight = '';
        }
      }

      window.addEventListener('load', ()=>{ updateNavVar(); equalizeHeader(); setTimeout(equalizeHeader,300); });
      window.addEventListener('resize', ()=>{ document.querySelector('.header-left.card').style.minHeight = ''; setTimeout(()=>{ updateNavVar(); equalizeHeader(); },120); });

    })();
  </script>'''
    new_text = text[:start] + new_script + text[end+9:]
    p.write_text(new_text, encoding='utf-8')
    print('script replaced')
