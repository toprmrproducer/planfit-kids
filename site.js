const g=document.getElementById('grid'),m=document.getElementById('more');
m.onclick=()=>{g.classList.toggle('all');m.textContent=g.classList.contains('all')?'Show fewer':'Show all 90 pictures'};
const lb=document.getElementById('lb'),li=lb.querySelector('img'),lp=lb.querySelector('p');
g.addEventListener('click',e=>{const b=e.target.closest('.gi');if(!b)return;li.src=b.dataset.full;li.alt=b.dataset.cap;lp.textContent=b.dataset.cap;lb.hidden=false});
lb.onclick=()=>lb.hidden=true;addEventListener('keydown',e=>{if(e.key==='Escape')lb.hidden=true});
