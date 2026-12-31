(()=>{
 "use strict";
 const gate=document.getElementById('palaceGate'),book=document.getElementById('book');
 const button=document.getElementById('openPalace'),audio=document.getElementById('palaceAudio');
 const celebration=document.getElementById('gateCelebration');
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 let opened=false,started=false;
 audio.loop=true;
 function playMusic(){
  audio.volume=.5;
  const result=audio.play();
  if(result?.catch)result.catch(()=>{});
 }
 audio.addEventListener('loadedmetadata',()=>{audio.volume=.5});
 audio.addEventListener('playing',()=>{started=true;audio.volume=.5});
 audio.addEventListener('ended',()=>{if(opened||started){audio.currentTime=0;playMusic()}});
 document.addEventListener('visibilitychange',()=>{
  if(!document.hidden&&started&&audio.paused)playMusic();
 });
 if('mediaSession' in navigator&&'MediaMetadata' in window){
  navigator.mediaSession.metadata=new MediaMetadata({title:'Meri Banogi Kya'});
 }
 // Browsers may block audible autoplay until the visitor opens the gate.
 playMusic();
 function releaseBalloons(){
  if(reduced.matches)return;
  const fragment=document.createDocumentFragment();
  for(let i=0;i<24;i++){
   const b=document.createElement('i');b.className='celebration-balloon';
   b.style.cssText='--x:'+((i*37+4)%97)+'%;--delay:'+(.35+(i%8)*.15)+'s;--dur:'+(3.7+(i%5)*.35)+'s;--hue:'+([0,12,-12,26][i%4])+'deg';
   fragment.appendChild(b);
  }
  celebration.replaceChildren(fragment);
  setTimeout(()=>celebration.replaceChildren(),7000);
 }
 button.addEventListener('click',()=>{
  if(opened)return;
  opened=true;
  // Keep play() in the click handler so the browser receives the user gesture.
  playMusic();
  button.disabled=true;
  gate.classList.add('is-opening');
  releaseBalloons();
  setTimeout(()=>{
   gate.hidden=true;
   book.removeAttribute('inert');book.removeAttribute('aria-hidden');
   const heading=book.querySelector('.slide h1');
   if(heading){heading.tabIndex=-1;heading.focus({preventScroll:true})}
  },reduced.matches?30:1850);
 });
})();
