const {spawn}=require('node:child_process');
const fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {pathToFileURL}=require('node:url');
const chrome='C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const profile=fs.mkdtempSync(path.join(os.tmpdir(),'rusmlai-pages-'));
const proc=spawn(chrome,['--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:['ignore','ignore','pipe']});
let stderr='';
proc.stderr.on('data',async data=>{
 stderr+=data;const m=stderr.match(/DevTools listening on (ws:\/\/[^\s]+)/);
 if(!m||proc.started)return;proc.started=true;
 try{
 const port=new URL(m[1]).port,tabs=await(await fetch('http://127.0.0.1:'+port+'/json/list')).json();
 const ws=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
 await new Promise((ok,fail)=>{ws.onopen=ok;ws.onerror=fail});
 let id=0;const pending=new Map(),errors=[];
 ws.onmessage=e=>{const r=JSON.parse(e.data);if(r.method==='Runtime.exceptionThrown')errors.push(r.params.exceptionDetails.text);if(r.id&&pending.has(r.id)){const [ok,fail]=pending.get(r.id);pending.delete(r.id);r.error?fail(r.error):ok(r.result)}};
 const send=(method,params={})=>new Promise((ok,fail)=>{const n=++id;pending.set(n,[ok,fail]);ws.send(JSON.stringify({id:n,method,params}))});
 const evaluate=async expression=>{const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.text);return r.result.value};
 const sleep=ms=>new Promise(r=>setTimeout(r,ms));
 await send('Page.enable');await send('Runtime.enable');
 for(const [label,width,height,mobile] of [['desktop',1440,900,false],['mobile',440,956,true],['small',320,568,true],['landscape',844,390,true]]){
 await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile});
 await send('Page.navigate',{url:pathToFileURL(path.resolve('index.html')).href});
 await sleep(850);
 if(label==='desktop'||label==='mobile'){
  const shot=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(label+'-gate.png',Buffer.from(shot.data,'base64'));
 }
 const button=await evaluate('document.querySelector("#openPalace").getBoundingClientRect().toJSON()');
 const x=button.x+button.width/2,y=button.y+button.height/2;
 await send('Input.dispatchMouseEvent',{type:'mouseMoved',x,y});
 await send('Input.dispatchMouseEvent',{type:'mousePressed',x,y,button:'left',clickCount:1});
 await send('Input.dispatchMouseEvent',{type:'mouseReleased',x,y,button:'left',clickCount:1});
 await sleep(2050);
 console.log(label,'audio',await evaluate('JSON.stringify({volume:document.querySelector("#palaceAudio").volume,loop:document.querySelector("#palaceAudio").loop,paused:document.querySelector("#palaceAudio").paused,time:document.querySelector("#palaceAudio").currentTime,ready:document.querySelector("#palaceAudio").readyState,error:document.querySelector("#palaceAudio").error?.code,gateHidden:document.querySelector("#palaceGate").hidden})'));
 const bounds=await evaluate('JSON.stringify({width:innerWidth,height:innerHeight,scrollW:document.documentElement.scrollWidth,scrollH:document.documentElement.scrollHeight,stage:document.querySelector(".stage").getBoundingClientRect().toJSON(),copy:document.querySelector(".copy").getBoundingClientRect().toJSON(),nav:document.querySelector(".navigation").getBoundingClientRect().toJSON(),image:document.querySelector(".artwork img").naturalWidth})');
 console.log(label,bounds);
 if(label==='desktop'||label==='mobile'){const shot=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(label+'-check.png',Buffer.from(shot.data,'base64'))}
 await evaluate('location.hash="forever"');await sleep(200);
 await evaluate('document.querySelector("#next").click()');await sleep(730);
 if(label==='desktop'||label==='mobile'){
  await sleep(2300);
  const shot=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(label+'-finale.png',Buffer.from(shot.data,'base64'));
 }
 console.log(label,'last',await evaluate('JSON.stringify({title:document.querySelector(".slide h1").textContent,button:document.querySelector("#nextLabel").textContent,scroll:document.documentElement.scrollHeight,copyBottom:document.querySelector(".finale-copy").getBoundingClientRect().bottom,stageBottom:document.querySelector(".stage").getBoundingClientRect().bottom})'));
 await evaluate('document.querySelector("#previous").click()');await sleep(730);
 console.log(label,'previous',await evaluate('document.querySelector("#pageNumber").textContent'));
 if(label==='mobile'){await evaluate('location.hash="memories"');await sleep(850);const shot=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync('mobile-memory.png',Buffer.from(shot.data,'base64'))}
 }
 console.log('runtime errors',errors);ws.close();
 }catch(e){console.error(e);process.exitCode=1}finally{proc.kill()}
});
setTimeout(()=>{if(!proc.killed){proc.kill();console.error('Test timed out');process.exitCode=1}},60000).unref();
