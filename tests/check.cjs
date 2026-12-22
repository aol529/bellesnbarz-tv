const vm=require('vm'),assert=require('assert'),fs=require('fs'),code=fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
function app(hash){
let el={},ctx={setTimeout(){},clearTimeout(){},window:{scrollTo(){},addEventListener(){}},location:{hash,protocol:'file:'},localStorage:{getItem(){},setItem(){}},document:{body:{style:{setProperty(){}}},getElementById:k=>el[k]??={setAttribute(){},getContext(){return {}},style:{},add(){},replaceChildren(){},append(){},reportValidity(){return true}},createElement:()=>({append(){}})},Option:class{},setInterval(){},confirm:()=>true,opener:hash?{postMessage(){}}:null}
vm.createContext(ctx);vm.runInContext(code,ctx);return s=>vm.runInContext(s,ctx)}
let a=app(''),d=app('#display')
a("restart(1);$('action').onclick();$('kg').value=30;$('action').onclick()")
d('s='+a('JSON.stringify(s)')+';refresh()')
assert(d("$('exercise').textContent").includes('chin'))
a("$('pauseBtn').onclick();$('pauseBtn').onclick();$('undo').onclick()")
assert.equal(a("$('kg').value"),30)
a("$('work').value=20;$('off').value=10;$('rounds').value=8;$('prep').value=0;$('isets').value=1;$('setrest').value=0;$('cool').value=0;$('hi').onclick()")
assert.equal(a("$('move').textContent"),'Work')
a("$('action').onclick();$('rest').value=0;for(let j=0;j<24;j++)$('action').onclick()")
assert(a('s.finish'))
console.log('passed')
assert(a("$('target').textContent.includes('288 reps')"))
a("restart(3);$('action').onclick();$('kg').value=42;$('rest').value=60;$('color').onchange({target:{value:'#69dcff'}});$('loadToggle').onclick();$('action').onclick()")
d('s='+a('JSON.stringify(s)')+';refresh()')
assert.equal(d("$('following').textContent"),'Romanian deadlift')
assert(d("$('target').textContent.includes('42 kg')"))
assert.equal(d("$('timerLabel').textContent"),'Rest')
assert.equal(d("s.color"),'#69dcff')
a("restart(0,'A,Barbell between legs static split squat,3,8')")
assert.equal(a("$('exercise').style.fontSize"),'3.6cqw')
console.log('studio passed')
// Timer buttons: stop/restart rest, intervals and the workout; reset clears to Ready
a("restart(1);$('action').onclick();$('rest').value=90;$('action').onclick()")
assert.equal(a("$('tStop').textContent"),'Stop rest')
a("s.end=Date.now()+5000;$('tRestart').onclick()");assert(a("s.end-Date.now()>85000"))
a("$('tStop').onclick()");assert.equal(a("s.end"),0);assert.equal(a("$('tStop').textContent"),'Stop workout')
a("$('hi').onclick();s.int[3]-=60000;$('tRestart').onclick()");assert(a("Date.now()-s.int[3]<1000"))
a("$('tStop').onclick()");assert(a("!s.int"))
let sid=a("s.sid")
a("$('tStop').onclick()");assert(a("s.stopped&&s.finish"));assert.equal(a("$('move').textContent"),'Workout stopped');assert.equal(a("$('action').textContent"),'Restart')
assert(a(`journal.sessions.some(v=>v.id==='${sid}'&&!v.complete&&v.sets.length===1)`))
a("$('tRestart').onclick()");assert(a("s.start&&!s.finish&&!s.stopped&&s.h.length===0&&s.sid!=='"+sid+"'"))
a("$('action').onclick();$('tReset').onclick()");assert(a("!s.start&&!s.h.length"));assert(a("$('tStop').disabled&&$('tReset').disabled"))
console.log('timer buttons passed')
let b=app('#bar')
b('s='+a('JSON.stringify(s)')+';refresh()')
assert.equal(b("document.body.className"),'tv bar')
assert.equal(b("$('timerLabel').textContent"),'Next rest')
a("$('action').onclick();$('rest').value=60;$('action').onclick()")
b('s='+a('JSON.stringify(s)')+';refresh()')
assert.equal(b("$('timerLabel').textContent"),'Rest')
assert(/^0[01]:[0-5]\d$/.test(b("$('time').textContent"))&&b("$('sesh').textContent").startsWith('Session '))
b("s.plans=[...s.plans];s.plans[s.d]='A,Back squat,3,5\\nB,Bench press,3,8\\nB,Chin-up,3,8';s.h=[];s.end=0;s.int=0;last='';refresh()")
assert(b("$('stage').innerHTML.includes('frame solo')"))
b("s.h=[{r:5,kg:''},{r:5,kg:''},{r:5,kg:''}];last='';refresh()")
assert(!b("$('stage').innerHTML.includes('frame solo')"))
console.log('bar passed')
// Interval phases match the BnB app's timer: no recover before the finish or before a set rest
let ph=a("JSON.stringify(phases([45,15,3,0,10,2,90,30]).map(p=>p[0]+p[1]))")
assert.equal(ph,JSON.stringify(['Get ready10','Work45','Recover15','Work45','Recover15','Work45','Set rest90','Work45','Recover15','Work45','Recover15','Work45','Cool down30']))
assert.equal(a("phases([20,10,8,0]).total"),8*20+7*10)
// Presets fill the form
a("$('preset').onchange({target:{value:'Circuit'}})");assert.equal(a("[$('work').value,$('isets').value,$('setrest').value].join()"),'45,3,90')
// Player buttons: rest −10/+10 and skip; intervals next/back; session +10
a("restart(1);$('action').onclick();$('rest').value=60;$('action').onclick()")
a("$('plus10').onclick()");assert(a("s.end-Date.now()>68000"))
a("$('minus10').onclick();$('minus10').onclick()");assert(a("s.end-Date.now()<51000"))
a("$('fwd').onclick()");assert.equal(a("s.end"),0)
assert(a("$('back').disabled&&!$('plus10').disabled"))
a("$('work').value=20;$('off').value=10;$('rounds').value=2;$('prep').value=5;$('isets').value=1;$('setrest').value=0;$('cool').value=0;$('hi').onclick()")
assert.equal(a("$('move').textContent"),'Get ready')
a("$('fwd').onclick()");assert.equal(a("$('move').textContent"),'Work')
a("$('fwd').onclick()");assert.equal(a("$('move').textContent"),'Recover')
a("$('back').onclick()");assert.equal(a("$('move').textContent"),'Work')   // just begun: back to the phase before
a("$('fwd').onclick()");assert.equal(a("$('move').textContent"),'Recover')
a("s.int[3]-=5000;$('back').onclick()");assert.equal(a("$('move').textContent"),'Recover')
a("$('fwd').onclick();$('fwd').onclick()");assert.equal(a("$('move').textContent"),'Done')
a("$('action').onclick()")   // exit intervals
let st=a("s.start");a("$('plus10').onclick()");assert.equal(a("s.start"),st-10000)
// Sound cues: rest that runs out beeps; a skipped one doesn't (count tones)
a("var tones=[];tone=(f)=>tones.push(f);lastCue={key:'',left:0}")
a("cues('r3',1,60,'');cues('',0,0,'')");assert.equal(a("tones.join()"),'880')
a("tones=[];cues('r4',30,60,'');cues('',0,0,'')");assert.equal(a("tones.join()"),'')
a("tones=[];cues('r5',4,60,'');cues('r5',3,60,'');cues('r5',3,60,'');cues('r5',2,60,'')");assert.equal(a("tones.join()"),'660,660')
// A jump past halfway is silent; restarting the rest brings the halfway beep back
a("tones=[];cues('r6',50,60,'');lastCue.moved=1;cues('r6',10,60,'');cues('r6',9,60,'')");assert.equal(a("tones.join()"),'')
a("lastCue.moved=1;cues('r6',60,60,'');cues('r6',30,60,'')");assert.equal(a("tones.join()"),'784,784')
console.log('interval timer, player buttons and sounds passed')
;(async()=>{
a(`
let marks=[],files=[],ended=0
ctx.fillRect=()=>{}
ctx.fillText=(t,x,y)=>marks.push([t,x,y])
ctx.drawImage=()=>marks.push(['CAM',0,0])
let track={stop(){ended++}}
let fake={getVideoTracks:()=>[track],getTracks:()=>[track],getAudioTracks:()=>[track],addTrack(){}}
screenMix.captureStream=()=>fake
video.play=async()=>{}
video.readyState=4;video.videoWidth=1280;video.videoHeight=720
let navigator={mediaDevices:{getUserMedia:async()=>fake}}
let MediaRecorder=class{
static isTypeSupported(){return true}
start(){this.state='recording'}
pause(){this.state='paused'}
resume(){this.state='recording'}
stop(){this.ondataavailable({data:{size:30,type:'video/webm'}});this.onstop()}
}
let Blob=class{constructor(a,b){this.size=30;this.type=b.type}}
let URL={createObjectURL:()=>'blob:test'}
$('clips').prepend=v=>files.push(v)
`)
await a("$('cam').onclick()")
for(let mode of ['inset','side','wide']){
 a("marks=[];$('layout').value='"+mode+"';draw()")
 assert(a("marks.some(v=>v[0]==='CAM')&&marks.every(([,x,y])=>x>=0&&x<1280&&y>=0&&y<720)"))
}
await a("$('mic').checked=true;$('record').onclick()")
assert(a("!!recorder"))
a("$('hold').onclick()");assert(a("recorder.state==='paused'"))
a("$('hold').onclick();$('stop').onclick()")
assert(a("!recorder&&files[0].download.endsWith('.webm')&&ended===1"))
await a("$('cam').onclick()")
assert(a("!camera&&ended===2"))
await a("navigator.mediaDevices.getUserMedia=async()=>{throw Error('denied')};$('cam').onclick()")
assert(a("!camera&&!busy&&$('mediaStatus').textContent.includes('denied')"))
console.log('simulated camera and recording passed')
})().catch(e=>{console.error(e);process.exitCode=1})
;(async()=>{
const j=app('')
j("restart(0,'A,Squat,1,8');$('action').onclick();s.sid='111';$('kg').value=50;$('action').onclick()")
assert.equal(j("journal.sessions.length"),1)
assert.equal(j("volume(journal.sessions[0].sets)"),400)
j("commit();commit();$('undo').onclick()")
assert.equal(j("journal.sessions.length"),0)
j("$('action').onclick();$('goalKg').value=55;$('goalReps').value=8;$('goalSave').onclick()")
assert(j("$('recordLine').textContent.includes('Goal pending')"))
j("restart();$('action').onclick();s.sid='222';$('kg').value=55;$('action').onclick()")
assert.equal(j("journal.sessions.length"),2)
assert(j("$('recordLine').textContent.includes('Goal met')"))
assert(j("!JSON.stringify(s).includes('goals')&&!JSON.stringify(s).includes('sessions')"))
j("restart(1,'A,Squat,2,8');$('action').onclick();s.sid='333';$('kg').value=100;$('action').onclick();restart(0)")
assert.equal(j("journal.sessions.length"),3)
assert(j("journal.sessions.filter(v=>!v.complete).length===1"))
assert(j("$('recordLine').textContent.includes('55 kg')"))
const backup=j("JSON.stringify(journal)")
const restored=app('')
for(let i=0;i<2;i++)await restored("$('importLog').onchange({target:{files:[{text:async()=>"+JSON.stringify(backup)+"}]}})")
assert.equal(restored("journal.sessions.length"),3)
assert.equal(restored("goalFor('squat').kg"),55)
await restored("$('importLog').onchange({target:{files:[{text:async()=>'{}'}]}})")
assert(restored("$('importNote').textContent.includes('valid')"))
console.log('history, partial sessions, goals, undo and merge passed')
})().catch(e=>{console.error(e);process.exitCode=1})
// Phone camera pages: the link and both inline scripts must at least parse.
for(const f of ['link.js','qrcode.js'])new vm.Script(fs.readFileSync(f,'utf8'),{filename:f})
for(const f of ['cam.html','phone.html']){const html=fs.readFileSync(f,'utf8');const code=html.split(/<script>/)[1].split('</script>')[0];new vm.Script(code,{filename:f})}
assert(fs.readFileSync('link.js','utf8').includes("'bnbtv-link/1:'"))
console.log('phone camera pages parse')
{const g=fs.readFileSync('guide.html','utf8'),ids=new Set([...g.matchAll(/id="([a-z]+)"/g)].map(m=>m[1]))
 for(const [,a] of g.matchAll(/href="#([a-z]+)"/g))assert(ids.has(a),'guide link #'+a)
 console.log('guide links resolve')}
{
 const test=app('')
 test("ctx.save=ctx.scale=ctx.restore=ctx.fillRect=ctx.fillText=()=>{}; $('shape').onchange({target:{value:'vertical'}})")
 assert.strictEqual(test('screenMix.height'),1280)
 test("restart(0)")
 assert.strictEqual(test('s.shape'),'vertical')
 test("$('shape').onchange({target:{value:'square'}})")
 assert.strictEqual(test('screenMix.width'),1080)
 test("$('shape').onchange({target:{value:'landscape'}})")
 assert.strictEqual(test('screenMix.height'),720)
 console.log('shape selection and persistence passed')
}
{
 const t=app('')
 t("let spoken=[];window.speechSynthesis={getVoices:()=>[{localService:true,lang:'en-US'}],speak:m=>spoken.push(m.words),cancel(){}};let SpeechSynthesisUtterance=class{constructor(words){this.words=words}};restart(0);$('action').onclick()")
 assert.equal(t('spoken.length'),0)
 t("coach.enabled=true;restart(0);$('action').onclick();render();render()")
 assert.equal(t('spoken.length'),1)
 assert(t('spoken[0].includes("Set 1")'))
 t("$('rest').value=30;$('action').onclick();s.end=Date.now()+14900;render();render();s.end=Date.now()+2900;render();render()")
 assert.deepEqual([...t('spoken.slice(-3)')],['Rest. 30 seconds.','Halfway.','3'])
 t("$('pauseBtn').onclick();render();$('pauseBtn').onclick();render()")
 assert.equal(t('spoken.length'),4)
 t("s.end=Date.now()+1900;render();s.end=Date.now()+900;render();s.end=Date.now()-10;render();render()")
 assert.deepEqual([...t('spoken.slice(4,6)')],['2','1'])
 assert.equal(t('spoken.length'),7)
 t("s.int=[20,10,2,Date.now(),0,1,0,0];render();step(1);render()")
 assert.deepEqual([...t('spoken.slice(-2)')],['Work','Recover'])
 t("coach.enabled=false;step(1);render()")
 assert.equal(t('spoken.length'),9)
 console.log('voice cue sequence passed')
}
{
 const planApp=app('')
 planApp("restart(0,'A,Squat,2,8\\nA,Press,1,12\\nA,Row,2,8\\nA,Curl,2,12\\nB,Carry,1,10',true)")
 assert.equal(planApp('blockKind(groups[0].length)'),'Circuit')
 assert.equal(planApp('serialize(groups)'),planApp('s.plans[0]'))
 assert.equal(planApp('q.map(t=>t.n).join()'),'Squat,Press,Row,Curl,Squat,Row,Curl,Carry')
 assert.equal(planApp('q.map((t,i)=>Number(restAfter(i))).join("")'),'00010011')
 planApp('restart(0)')
 assert(planApp('s.roundOnly[0]'))
 assert.throws(()=>planApp("parsePlan('A,Row,0,8')"))
 assert.throws(()=>planApp("parsePlan('B,Row,2,0')"))
 console.log('plan parsing, order and round rest passed')
}
