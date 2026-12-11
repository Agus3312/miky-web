/* Animaciones: Lenis (scroll suave) + GSAP ScrollTrigger. Se desactivan con "reducir movimiento". */
(function(){
  var root = document.documentElement;
  if (!window.gsap || !window.ScrollTrigger || matchMedia('(prefers-reduced-motion: reduce)').matches) { root.classList.remove('fx-wait'); return; }
  var g = gsap; g.registerPlugin(ScrollTrigger);
  document.documentElement.classList.add('fx');

  // Scroll suave
  // lerp en vez de duration: sigue a la rueda sin retraso y se ve parejo a cualquier tasa de refresco
  var lenis = window.Lenis ? new Lenis({lerp: 0.12, smoothWheel: true, wheelMultiplier: 1}) : null;
  if (lenis) {
    lenis.on('scroll', ScrollTrigger.update);
    g.ticker.add(function(t){ lenis.raf(t * 1000); });
    g.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href*="#"]').forEach(function(a){
      a.addEventListener('click', function(ev){
        var u = new URL(a.href, location.href);
        if (u.pathname !== location.pathname || !u.hash) return;
        var t = document.querySelector(u.hash); if (!t) return;
        ev.preventDefault(); lenis.scrollTo(t, {offset: -80});
        // Mover el foco al destino (teclado y lectores de pantalla) y dejar el #ancla en la URL
        if (!t.hasAttribute('tabindex')) t.setAttribute('tabindex', '-1');
        t.focus({preventScroll: true});
        if (history.pushState) history.pushState(null, '', u.hash);
      });
    });
  }

  // Línea de nivel: avanza con el scroll
  var bar = document.createElement('div'); bar.className = 'nivel'; document.body.appendChild(bar);
  g.to(bar, {scaleX: 1, ease: 'none', scrollTrigger: {start: 0, end: 'max', scrub: 0.3}});

  // Hero: la pared se levanta bloque por bloque
  // El título y el texto se ven desde el primer momento (LCP); solo se deslizan
  var heroTxt = g.utils.toArray('.hero h1, .hero .lead, .hero .cta-row');
  var blks = g.utils.toArray('.wall .blk');
  g.set(heroTxt, {y: 24});
  if (blks.length) g.set(blks, {y: -60, autoAlpha: 0});
  root.classList.remove('fx-wait');
  var tl = g.timeline({delay: 0.15});
  tl.to(heroTxt, {y: 0, duration: 0.7, stagger: 0.1, ease: 'power3.out'});
  if (blks.length) tl.to(blks, {y: 0, autoAlpha: 1, duration: 0.55, stagger: {each: 0.07, from: 'start'}, ease: 'back.out(1.6)'}, '-=0.3');

  // Cada sección se "coloca" al entrar en pantalla
  // (se ocultan antes de entrar para que no aparezcan, desaparezcan y vuelvan a aparecer)
  var revSel = '.sec h2, .obra, .trust li, .valor li, .ticks li, details, .chips li, .related li, .prose p, .form';
  g.set(revSel, {y: 28, opacity: 0});
  ScrollTrigger.batch(revSel, {
    start: 'top 88%',
    onEnter: function(els){ g.to(els, {y: 0, opacity: 1, duration: 0.6, stagger: 0.05, ease: 'power3.out', overwrite: true}); },
    once: true
  });
  // Si se llega por un #ancla o con Tab a algo todavía oculto, mostrarlo
  document.addEventListener('focusin', function(ev){
    var el = ev.target.closest && ev.target.closest(revSel);
    if (el) g.to(el, {y: 0, opacity: 1, duration: 0.3, overwrite: true});
  });

  // Al abrir/cerrar preguntas cambia el alto de la página
  document.querySelectorAll('details').forEach(function(d){
    d.addEventListener('toggle', function(){ ScrollTrigger.refresh(); });
  });

  // "Mundo" horizontal: los pasos se recorren de costado (solo en pantallas grandes)
  var mm = g.matchMedia();
  mm.add('(min-width: 821px)', function(){
    var sec = document.querySelector('.recorrido'); if (!sec) return;
    var track = sec.querySelector('.steps');
    var wrap = sec.querySelector('.wrap');
    sec.classList.add('is-h');
    var dist = function(){ return track.scrollWidth - wrap.clientWidth; };
    // La sección se alarga lo que dura el recorrido; el contenido queda "sticky" mientras tanto
    var size = function(){ sec.style.height = ''; sec.style.height = (sec.offsetHeight + dist()) + 'px'; };
    size();
    var tw = g.to(track, {x: function(){ return -dist(); }, ease: 'none',
      scrollTrigger: {trigger: wrap, start: 'top top+=70', end: function(){ return '+=' + dist(); }, scrub: 0.6,
                      invalidateOnRefresh: true, onRefreshInit: size}});
    g.utils.toArray(track.children).forEach(function(li){
      g.from(li.querySelector('strong'), {y: 40, opacity: 0, scrollTrigger: {trigger: li, containerAnimation: tw, start: 'left 75%', toggleActions: 'play none none reverse'}});
    });
    return function(){ sec.classList.remove('is-h'); sec.style.height = ''; };
  });
})();
(function(){
  // Parallax de fotos solo con mouse: en pantallas táctiles el scroll va por otro hilo y las fotos "tiemblan"
  if (!window.gsap || matchMedia('(prefers-reduced-motion: reduce)').matches || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  gsap.utils.toArray('.obra img').forEach(function(img){
    gsap.fromTo(img, {scale: 1.15, yPercent: -6}, {scale: 1.15, yPercent: 6, ease: 'none', scrollTrigger: {trigger: img.parentNode, start: 'top bottom', end: 'bottom top', scrub: true}});
  });
})();
