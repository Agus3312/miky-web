(function(){
  // Menú en celular
  var top=document.querySelector('.top'), btn=top&&top.querySelector('.menu-btn');
  if(!btn) return;
  function set(open){top.classList.toggle('open',open);btn.setAttribute('aria-expanded',open?'true':'false');}
  btn.addEventListener('click',function(){set(!top.classList.contains('open'));});
  top.querySelectorAll('.nav a').forEach(function(a){a.addEventListener('click',function(){set(false);});});
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&top.classList.contains('open')){set(false);btn.focus();}});
  document.addEventListener('click',function(ev){if(!top.contains(ev.target))set(false);});
})();
(function(){
  var f=document.getElementById('wa-form'); if(!f) return;
  var d=f.getAttribute('data-default'); var s=f.elements.servicio;
  if(d){for(var i=0;i<s.options.length;i++){if(s.options[i].text===d){s.selectedIndex=i;}}}
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    var t='Hola Miqueas, soy '+f.elements.nombre.value.trim()+'. Necesito presupuesto de '+s.value.toLowerCase()+' en '+f.elements.zona.value+'.';
    var det=f.elements.detalle.value.trim(); if(det) t+=' '+det;
    var url=f.action+'?text='+encodeURIComponent(t);
    var w=window.open(url,'_blank');
    if(w){w.opener=null;}else{location.href=url;}
  });
})();
(function(){
  var bar=document.querySelector('.wa-bar'), cta=document.querySelector('.cta-row');
  if(!bar) return;
  if(!cta||!('IntersectionObserver' in window)){bar.classList.add('on');return;}
  new IntersectionObserver(function(es){es.forEach(function(e){bar.classList.toggle('on',!e.isIntersecting&&e.boundingClientRect.top<0);});}).observe(cta);
})();
