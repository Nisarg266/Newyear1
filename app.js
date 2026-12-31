"use strict";
const $=id=>document.getElementById(id);
const pages=[
 {id:'welcome',tag:'A New Year love story',title:'Happy New Year',accent:'My Rusmlai',en:'For the one who makes my world softer, brighter, and infinitely more beautiful.',hi:'तुम्हारे साथ हर नया साल खूबसूरत है।',roman:'Tumhare saath har naya saal khoobsurat hai.',art:'01-bear'},
 {id:'letter',tag:'A love letter',title:'Dear',accent:'my love',en:'If I could wrap every happy moment into a letter, it would still be too small to hold my love for you.',hi:'तुम मेरी दुआओं का सबसे खूबसूरत जवाब हो।',roman:'Tum meri duaon ka sabse khoobsurat jawab ho.',art:'02-letter'},
 {id:'smile',tag:'Your smile',title:'My favorite',accent:'sunshine',en:'Your smile has a magic of its own. Even on the busiest day, it feels like a warm little sunrise.',hi:'तुम्हारी मुस्कान मेरी सबसे प्यारी खुशी है।',roman:'Tumhari muskaan meri sabse pyaari khushi hai.',art:'03-smile'},
 {id:'memories',tag:'Our album',title:'Our sweet',accent:'memories',en:'Every little moment with you is a treasure I want to keep close, today and always.',hi:'हमारी यादें मेरा अनमोल खज़ाना हैं।',roman:'Hamari yaadein mera anmol khazana hain.',art:'04-memory'},
 {id:'promises',tag:'My promise',title:'I choose',accent:'you, always',en:'Through every season, every change, and every new beginning, I will keep choosing you.',hi:'हर कदम पर मैं तुम्हारे साथ रहूँगा।',roman:'Har kadam par main tumhare saath rahunga.',art:'05-promise'},
 {id:'wishes',tag:'New Year wishes',title:'A wish',accent:'for you',en:'May the new year bring you peaceful mornings, joyful surprises, and all the happiness your heart can hold.',hi:'नया साल तुम्हारे लिए ढेरों खुशियाँ लाए।',roman:'Naya saal tumhare liye dheron khushiyan laaye.',art:'06-wish'},
 {id:'dreams',tag:'Our dreams',title:'A future',accent:'together',en:'More sunsets, little adventures, long conversations, and beautiful places to discover with you.',hi:'चलो, साथ मिलकर नए सपने सजाएँ।',roman:'Chalo, saath milkar naye sapne sajayein.',art:'07-dream'},
 {id:'flowers',tag:'For you',title:'A bouquet',accent:'of love',en:'These flowers are for the person who fills my days with warmth. May they remind you how cherished you are.',hi:'ये फूल और मेरा प्यार, दोनों तुम्हारे लिए।',roman:'Ye phool aur mera pyaar, dono tumhare liye.',art:'08-flower'},
 {id:'together',tag:'Hand in hand',title:'Always',accent:'beside you',en:'Whatever tomorrow brings, we will face it together. Your hand is the one I want to hold.',hi:'तुम्हारा हाथ थामकर हर राह खूबसूरत है।',roman:'Tumhara haath thaamkar har raah khoobsurat hai.',art:'09-heart'},
 {id:'forever',tag:'Forever',title:'Here’s to',accent:'our forever',en:'Happy New Year, my Rusmlai. Of all the beautiful things in this world, being yours is my favorite.',hi:'तुम मेरी आज भी हो और मेरा आने वाला कल भी।',roman:'Tum meri aaj bhi ho aur mera aane wala kal bhi.',art:'10-bear'},
 {id:'finale',tag:'A final surprise',title:'My Rusmlai',accent:'my forever',en:'Every memory with you is my favorite. In every lifetime, I’d choose you again.',hi:'तुम्हारे साथ ही मेरी दुनिया पूरी लगती है। हमेशा तुम्हारा।'}
];
const artSrc=name=>window.SCENE_ASSETS?.[name] || 'assets/scenes/'+name+'.svg';
const stage=$('stage'),prev=$('previous'),next=$('next'),motion=matchMedia('(prefers-reduced-motion: reduce)');
let current=0,transitioning=false,transitionTimer=0,galleryTimer=0,swapTimer=0;
const imageCache=new Map();
function preloadAdjacent(){
 const index=current;
 setTimeout(()=>{
  if(current!==index)return;
  const page=pages[index+1];
  if(!page?.art)return;
  const src=artSrc(page.art);
  if(imageCache.has(src))return;
  const image=new Image();image.src=src;imageCache.set(src,image);
  if(imageCache.size>3)imageCache.delete(imageCache.keys().next().value);
  image.decode?.().catch(()=>{});
 },150);
}
const pad=n=>String(n).padStart(2,'0');
function indexFromHash(){
 const id=location.hash.slice(1);const n=pages.findIndex(p=>p.id===id);return n<0?0:n;
}
function flower(){
 return '<svg viewBox="0 0 40 40" aria-hidden="true"><g fill="#f5a6be" stroke="#e879a2" stroke-width=".7">'+Array.from({length:6},(_,i)=>'<ellipse cx="20" cy="11" rx="6.5" ry="9" transform="rotate('+i*60+' 20 20)"/>').join('')+'</g><circle cx="20" cy="20" r="5" fill="#f4cc88"/></svg>';
}
function decorations(){
 let html='<div class="ornaments" aria-hidden="true">';
 for(let i=0;i<16;i++){
  const x=(i*37+9)%100,delay=(i%7)*.18,dur=3.7+(i%5)*.48;
  html+='<i class="petal" style="--x:'+x+'%;--delay:'+delay+'s;--dur:'+dur+'s;--spin:'+(i%2?260:-240)+'deg"></i>';
 }
 for(let i=0;i<5;i++){
  html+='<i class="fall-flower" style="--x:'+((i*23+7)%95)+'%;--delay:'+(i*.28)+'s;--dur:'+(4.2+i*.35)+'s">'+flower()+'</i>';
 }
 for(let i=0;i<4;i++){
  html+='<i class="balloon" style="--x:'+([1,3,94,98][i])+'%;--delay:'+(i*.21)+'s;--dur:'+(3.8+i*.45)+'s"></i>';
 }
 return html+'</div>';
}
const desktopPositions=[[9,17,-9],[28,15,6],[50,14,-4],[72,15,7],[91,17,-8],[9,83,7],[28,85,-6],[50,86,4],[72,85,-7],[91,83,9]];
const mobilePositions=[[17,14,-9],[50,12,5],[83,15,-6],[17,85,7],[50,88,-5],[83,85,8]];
const gallerySources=()=>{
 const files=window.FINALE_PHOTOS||[];
 const photos=files.map((src,i)=>({src,photo:true,last:!!window.FINALE_LAST&&i===files.length-1}));
 const illustrations=pages.filter(p=>p.art).map(p=>({src:artSrc(p.art),photo:false}));
 return photos.length>=10?photos:[...photos,...illustrations].slice(0,10);
};
function finaleSlide(direction){
 const p=pages[pages.length-1],el=document.createElement('section'),sources=gallerySources();
 el.className='slide night finale enter '+(direction<0?'from-left':'from-right');
 el.setAttribute('aria-label','Final surprise, page '+pages.length+' of '+pages.length);
 const cards=Array.from({length:10},(_,i)=>{
  const [x,y,r]=desktopPositions[i], [mx,my,mr]=mobilePositions[i%6],s=sources[i%sources.length];
  return '<div class="photo-drop '+(s.photo?'is-photo':'is-illustration')+(s.last?' is-special':'')+'" style="--x:'+x+'%;--y:'+y+'%;--rot:'+r+'deg;--mx:'+mx+'%;--my:'+my+'%;--mrot:'+mr+'deg;--delay:'+(i*.115)+'s"><div class="photo-card"><img src="'+s.src+'" alt="" decoding="async"></div></div>';
 }).join('');
 el.innerHTML=decorations()+'<div class="finale-glow" aria-hidden="true"></div><div class="photo-rain" aria-hidden="true">'+cards+'</div><div class="finale-copy"><div class="finale-heart" aria-hidden="true">♥</div><p class="kicker">A final surprise</p><h1>'+p.title+' <em>'+p.accent+'</em></h1><p class="english">'+p.en+'</p><p class="hindi" lang="hi">'+p.hi+'</p><span class="finale-signoff">With all my love, always</span></div>';
 return el;
}
function stopGallery(){clearInterval(galleryTimer);clearTimeout(swapTimer);galleryTimer=0}
function startGallery(){
 if(current!==pages.length-1||motion.matches)return;
 const sources=gallerySources(),gallery=stage.querySelector('.finale:not(.leaving)');
 if(!gallery)return;
 let offset=0;
 galleryTimer=setInterval(()=>{
  const visible=matchMedia('(max-width:760px) and (orientation:portrait)').matches?6:10;
  if(sources.length<=visible)return;
  offset=(offset+visible)%sources.length;
  gallery.classList.add('swapping');
  swapTimer=setTimeout(()=>{
   gallery.querySelectorAll('.photo-drop').forEach((card,i)=>{
    const s=sources[(offset+i)%sources.length];
    card.classList.toggle('is-photo',s.photo);card.classList.toggle('is-illustration',!s.photo);
    card.classList.toggle('is-special',!!s.last);
    card.querySelector('img').src=s.src;
   });
   gallery.classList.remove('swapping');
   if(window.FINALE_LAST&&offset+visible>=sources.length)clearInterval(galleryTimer);
  },350);
 },7000);
}
function slide(i,direction){
 if(i===pages.length-1)return finaleSlide(direction);
 const p=pages[i],el=document.createElement('section');
 el.className='slide '+(i===0||i===9?'night ':'day ')+(i===0?'welcome ':'')+(window.PHOTO_PAGES?.includes(p.id)?'has-photo ':'')+'enter '+(direction<0?'from-left':'from-right');
 el.setAttribute('aria-label','Page '+(i+1)+' of '+pages.length);
 el.innerHTML=decorations()+'<div class="slide-inner"><div class="artwork"><img src="'+artSrc(p.art)+'" alt="'+(window.PHOTO_PAGES?.includes(p.id)?'Our photograph in a rose-gold frame':i===0||i===9?'Teddy holding a heart among roses and moonlight':'Decorative illustration')+'"></div><div class="copy"><p class="kicker"><span aria-hidden="true">✦</span> '+p.tag+'</p><h1>'+p.title+' <em>'+p.accent+'</em></h1><p class="english">'+p.en+'</p><p class="hindi" lang="hi">'+p.hi+'</p><p class="roman">'+p.roman+'</p></div></div>';
 return el;
}
function updateNav(){
 const night=current===0||current===pages.length-1;
 $('book').classList.toggle('nav-night',night);
 $('pageNumber').textContent=pad(current+1)+' / '+pad(pages.length);
 $('pageDots').innerHTML=pages.map((_,i)=>'<i class="'+(i===current?'active':i<current?'read':'')+'"></i>').join('');
 prev.disabled=current===0;
 $('nextLabel').textContent=current===pages.length-1?'Start again':current===pages.length-2?'Final surprise':'Next page';
 next.querySelector('.button-icon').textContent=current===pages.length-1?'↻':'→';
 $('announcement').textContent='Page '+(current+1)+' of '+pages.length+'. '+pages[current].tag;
}
function show(i,direction=1,writeHistory=true,instant=false){
 if(i<0||i>=pages.length||(!instant&&transitioning)||(!instant&&i===current))return;
 const old=stage.querySelector('.slide');
 stopGallery();
 current=i;
 const incoming=slide(i,direction);
 if(writeHistory)history.pushState(null,'','#'+pages[i].id);
 updateNav();
 preloadAdjacent();
 if(instant||motion.matches||!old){
  stage.replaceChildren(incoming);incoming.classList.remove('enter');transitioning=false;startGallery();return;
 }
 transitioning=true;
 old.classList.remove('enter','from-left','from-right');
 old.classList.add('leaving',direction<0?'to-right':'to-left');
 old.setAttribute('aria-hidden','true');
 stage.appendChild(incoming);
 startGallery();
 transitionTimer=setTimeout(()=>{
  old.remove();incoming.classList.remove('enter','from-left','from-right');transitioning=false;
 },700);
}
prev.addEventListener('click',()=>show(current-1,-1));
next.addEventListener('click',()=>show(current===pages.length-1?0:current+1,current===pages.length-1?-1:1));
addEventListener('keydown',e=>{
 if(e.altKey||e.ctrlKey||e.metaKey)return;
 if(e.key==='ArrowRight'){e.preventDefault();if(current<pages.length-1)show(current+1,1)}
 if(e.key==='ArrowLeft'){e.preventDefault();show(current-1,-1)}
});
function syncLocation(){
 const i=indexFromHash();if(i!==current){clearTimeout(transitionTimer);stage.replaceChildren();transitioning=false;show(i,i<current?-1:1,false,true)}
}
addEventListener('popstate',syncLocation);addEventListener('hashchange',syncLocation);
show(indexFromHash(),1,false,true);
if(!motion.matches){
 const first=stage.querySelector('.slide');
 first.classList.add('enter','from-right');
 setTimeout(()=>first.classList.remove('enter','from-right'),900);
}
