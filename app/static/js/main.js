(function(){
  const toggle = document.querySelector('[data-menu-toggle]');
  const nav = document.querySelector('[data-site-nav]');
  if(toggle && nav){toggle.addEventListener('click',()=>nav.classList.toggle('open'));}
  const header = document.querySelector('[data-header]');
  const onScroll=()=>{if(!header)return; header.classList.toggle('is-scrolled', window.scrollY>18)};
  onScroll(); window.addEventListener('scroll',onScroll,{passive:true});
  document.querySelectorAll('a[href^="#"], a[href^="/#"]').forEach(a=>{
    a.addEventListener('click',()=>{ if(nav) nav.classList.remove('open'); });
  });
})();
