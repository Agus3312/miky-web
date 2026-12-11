(function(){
  var f=document.getElementById('wa-form'); if(!f) return;
  var d=f.getAttribute('data-default'); var s=f.elements.servicio;
  if(d){for(var i=0;i<s.options.length;i++){if(s.options[i].text===d){s.selectedIndex=i;}}}
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    var t='Hola Miqueas, soy '+f.elements.nombre.value.trim()+'. Necesito presupuesto de '+s.value.toLowerCase()+' en '+f.elements.zona.value+'.';
    var det=f.elements.detalle.value.trim(); if(det) t+=' '+det;
    window.open('https://wa.me/5493484505497?text='+encodeURIComponent(t),'_blank','noopener');
  });
})();
(function(){
  var w=document.querySelector('.wall'), l=w&&w.querySelector('.chalkline');
  function place(){ if(!l) return; var b=w.querySelector('.blk'); l.style.top=(b.offsetTop+b.offsetHeight-6)+'px'; }
  place(); window.addEventListener('resize',place);
  var bar=document.querySelector('.wa-bar'), cta=document.querySelector('.cta-row');
  if(!bar) return;
  if(!cta||!('IntersectionObserver' in window)){bar.classList.add('on');return;}
  new IntersectionObserver(function(es){es.forEach(function(e){bar.classList.toggle('on',!e.isIntersecting&&e.boundingClientRect.top<0);});}).observe(cta);
})();
