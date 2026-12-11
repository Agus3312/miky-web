/* Animaciones: Lenis (scroll suave) + GSAP ScrollTrigger. Se desactivan con "reducir movimiento". */
(function(){
  if (!window.gsap || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var g = gsap; g.registerPlugin(ScrollTrigger);
  document.documentElement.classList.add('fx');

  // Scroll suave
  var lenis = window.Lenis ? new Lenis({duration: 1.1, smoothWheel: true}) : null;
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
      });
    });
  }

  // Línea de nivel: avanza con el scroll
  var bar = document.createElement('div'); bar.className = 'nivel'; document.body.appendChild(bar);
  g.to(bar, {scaleX: 1, ease: 'none', scrollTrigger: {start: 0, end: 'max', scrub: 0.3}});

  // Hero: la pared se levanta bloque por bloque
  var blks = g.utils.toArray('.wall .blk');
  if (blks.length) {
    var tl = g.timeline({delay: 0.15});
    tl.from('.hero h1, .hero .lead, .hero .cta-row', {y: 24, opacity: 0, duration: 0.7, stagger: 0.1, ease: 'power3.out'})
      .from(blks, {y: -60, opacity: 0, duration: 0.55, stagger: {each: 0.07, from: 'start'}, ease: 'back.out(1.6)'}, '-=0.3')
      .from('.chalkline', {scaleX: 0, transformOrigin: 'left center', duration: 0.7, ease: 'power2.out'}, '-=0.1');
  } else {
    g.from('.hero h1, .hero .lead, .hero .cta-row', {y: 24, opacity: 0, duration: 0.7, stagger: 0.1, ease: 'power3.out'});
  }

  // Cada sección se "coloca" al entrar en pantalla
  ScrollTrigger.batch('.sec h2, .obra, .trust li, .valor li, .ticks li, details, .chips li, .related li, .prose p, .form', {
    start: 'top 88%',
    onEnter: function(els){ g.from(els, {y: 28, opacity: 0, duration: 0.6, stagger: 0.05, ease: 'power3.out', overwrite: true}); },
    once: true
  });

  // Pared de fondo con parallax suave
  g.utils.toArray('.wall .half').forEach(function(h, i){
    g.to(h, {yPercent: (i % 2 ? -18 : 18), ease: 'none', scrollTrigger: {trigger: '.wall', start: 'top bottom', end: 'bottom top', scrub: true}});
  });

  // "Mundo" horizontal: los pasos se recorren de costado (solo en pantallas grandes)
  var mm = g.matchMedia();
  mm.add('(min-width: 821px)', function(){
    var sec = document.querySelector('.recorrido'); if (!sec) return;
    var track = sec.querySelector('.steps');
    sec.classList.add('is-h');
    var dist = function(){ return track.scrollWidth - sec.querySelector('.wrap').clientWidth; };
    var tw = g.to(track, {x: function(){ return -dist(); }, ease: 'none',
      scrollTrigger: {trigger: sec, pin: true, start: 'top top+=70', end: function(){ return '+=' + dist(); }, scrub: 0.6, invalidateOnRefresh: true}});
    g.utils.toArray(track.children).forEach(function(li){
      g.from(li.querySelector('strong'), {y: 40, opacity: 0, scrollTrigger: {trigger: li, containerAnimation: tw, start: 'left 75%', toggleActions: 'play none none reverse'}});
    });
    return function(){ sec.classList.remove('is-h'); };
  });
})();
(function(){
  if (!window.gsap || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  gsap.utils.toArray('.obra img').forEach(function(img){
    gsap.fromTo(img, {scale: 1.15, yPercent: -6}, {scale: 1.15, yPercent: 6, ease: 'none', scrollTrigger: {trigger: img.parentNode, start: 'top bottom', end: 'bottom top', scrub: true}});
  });
})();
