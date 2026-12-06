(function(){
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-visible');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(el){io.observe(el);});
  } else { els.forEach(function(el){el.classList.add('is-visible');}); }
  document.querySelectorAll('.js-year').forEach(function(el){el.textContent=new Date().getFullYear();});
  /* Vorher-Nachher-Regler */
  document.querySelectorAll('.ba').forEach(function(ba){
    var r=ba.querySelector('.ba-range');
    if(!r) return;
    var set=function(){ba.style.setProperty('--pos',r.value+'%');};
    r.addEventListener('input',set); set();
  });
})();
