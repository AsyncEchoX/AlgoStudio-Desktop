const fs=require('fs'),assert=require('assert/strict'),{chromium}=require('playwright');
const errors=[], requests=[];
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE||undefined,headless:true});
 try {
 const p=await browser.newPage({viewport:{width:1440,height:900},offline:true});
 p.setDefaultTimeout(12000);
 p.on('pageerror',e=>errors.push(e.message));
 p.on('request',r=>requests.push(r.url().slice(0,60)));
 p.on('console',m=>{if(m.type()==='error') errors.push(m.text().slice(0,200))});
 const ev=(fn,arg)=>p.evaluate(fn,arg);
 const click=s=>p.locator(s).click();
 const txt=s=>p.locator(s).textContent();
 const choose=async key=>{
    await p.fill('#query',key);await p.press('#query','Enter');
    await p.waitForFunction(()=>active===selection[0]&&document.activeElement.id==='title');
 };
 const count=async n=>assert.equal(await p.locator('.item').count(),n);
 const pos=async()=>ev(()=>[loaded.rank,course.id,lang,step,sample,$('example').selectedIndex]);
 const visible=async()=>{const a=await ev(()=>{
   const div=$('code').getBoundingClientRect(),line=highlighted.getBoundingClientRect();
   return {item:course.id,n:step,l:lang,line:highlighted.querySelector('.lineno').textContent,expected:course.samples[sample].trace[step][lang],visible:line.top>=div.top-1.25&&(line.bottom<=div.bottom+1.25||line.height>div.height),overflow:document.documentElement.scrollWidth>window.innerWidth,code:div.height,deltaTop:line.top-div.top,deltaBottom:div.bottom-line.bottom};
 });assert.equal(+a.line,a.expected);assert(a.visible&&!a.overflow&&a.code>75,JSON.stringify(a))};
 // The HTML is embedded in an offline browser context. Exercise both the initial
 // fragment and later changes, including direct navigation to a second method.
 await ev(()=>{location.hash='segment-tree'});
 await p.setContent(fs.readFileSync(process.argv[2]||'AlgoStudio-Reader.html','utf8'));await p.waitForSelector('.line.on');
 assert.deepEqual(await pos(),[1151,'segment-tree',0,0,0,0]);await visible();
 for(const [hash,rank,id] of [['ct1149',1149,'ct1149-rain'],['ct1149-rain-stack',1149,'ct1149-rain-stack'],
                              ['ct908',908,'ct908-group'],['ct908-window',908,'ct908-window'],['ct1160',1160,'ct1160-recursive'],
                              ['ct1160-levels',1160,'ct1160-levels'],['ct1151',1151,'fenwick'],
                              ['ct9999',1,'unique']]){
    await ev(hash=>{location.hash=hash},hash);
    await p.waitForFunction(id=>course.id===id&&location.hash==='#'+id,id);
    assert.deepEqual(await pos(),[rank,id,0,0,0,0]);await visible();
 }
 await ev(()=>{location.hash=''});await p.waitForFunction(()=>course.id==='unique'&&location.hash==='#unique');
 await count(1160);
 assert.deepEqual(await pos(),[1,'unique',0,0,0,0]);await visible();

 await p.keyboard.press('/');assert(await ev(()=>document.activeElement.id==='query'));
 await p.keyboard.press('Escape');await p.keyboard.press('ArrowRight');await p.keyboard.press('ArrowRight');await p.keyboard.press('ArrowLeft');
 assert.deepEqual(await pos(),[1,'unique',0,1,0,0]);
 await p.keyboard.press('Space');await p.waitForFunction(()=>step>=2);await p.keyboard.press('Space');assert(await ev(()=>!timer));
 for(const n of [100,300,500,-1,0]){
    await click('[data-value="'+n+'"]');await count(n===-1?33:n||1160);
    if(n<0){await click('.item:first-child');await p.waitForFunction(()=>loaded.rank===0);await visible()}
 }
 for(const [lev,n] of [['简单',304],['中等',644],['困难',212],['',1160]]){
    await p.selectOption('#level',lev);await count(n);
 }
 await p.fill('#query','ct9999');await count(0);await click('#reset');await count(1160);
 await choose('ct500');assert.equal((await pos())[0],500);
 await choose('＃１４８４');await count(1);assert.equal((await pos())[0],908);
 assert((await p.getAttribute('#source','href')).endsWith('/group-sold-products-by-the-date/'));
 await click('[data-panel=sql]');assert.match(await txt('#text pre'),/SELECT/i);
 await click('#methods button:nth-child(2)');assert.match(await txt('#text pre'),/SELECT/i);
 await p.fill('#query','sql');assert(await ev(()=>selection.filter(i=>catalog[i].sql).length===21));console.log('SQL matches',await ev(()=>selection.length));
 await choose('ct1000');await click('[data-panel=idea]');assert((await txt('#text')).includes('解法选择'));
 await click('[data-panel=proof]');assert((await txt('#text')).includes('正确性'));
 await choose('直方图的水量');assert.equal((await pos())[0],1149);await click('#methods button:nth-child(2)');await p.selectOption('#example','1');await click('#forward');
 await click('#finish');await visible();assert(await ev(()=>step===course.samples[1].trace.length-1&&!timer));
 await click('#start');await visible();await click('[data-lang="2"]');await visible();
 for(const val of ['0.5','0.75','1','2','4','8']){await p.selectOption('#speed',val);await click('#toggle');assert(await ev(()=>!!timer));await click('#toggle');assert(await ev(()=>!timer))}
 await p.selectOption('#example','0');await p.locator('#scrub').focus();await p.keyboard.press('End');assert(await ev(()=>step===course.samples[0].trace.length-1));await visible();
 await click('#toggle');await p.waitForFunction(()=>step>0&&step<course.samples[0].trace.length-1);await click('#manual');assert(await ev(()=>$('guide').open&&!timer));await p.keyboard.press('Escape');
 await choose('ct1151');await click('.sampleNumbers button:nth-of-type(4)');const old=await ev(()=>course.samples[sample].in);await click('#methods button:nth-child(2)');assert.equal(await ev(()=>course.samples[sample].in),old);assert.equal((await pos())[1],'segment-tree');
 await choose('ct519');await click('#methods button:nth-child(2)');await ev(()=>selectExample(course.samples.findIndex(s=>!payload.methods[0].samples.some(t=>t.in===s.in))));await click('#methods button:nth-child(1)');assert.equal((await pos())[4],0);assert.match(await txt('#toast'),/样例 1/);
 await choose('ct1160');await click('#methods button:nth-child(2)');await click('#finish');await visible();
 for(const w of [1440,1366,1280,1211,1190,1021,1020,840,791,790,600,390,355,320]){
   const h=w===1366?768:w===1021?625:w===1211?675:w>1000?850:740;
   await p.setViewportSize({width:w,height:h});await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   await visible();for(const i of [1,0,2]){await click('[data-lang="'+i+'"]');await visible();assert(await ev(()=>step===course.samples[sample].trace.length-1))}

   const clips=await ev(()=>['.bar','.controls','.judgelabel','.intro','.tabs'].filter(s=>document.querySelector(s).scrollWidth>document.querySelector(s).clientWidth+1));
   assert(!clips.length,[w,...clips].join(','));
 }
 await click('#openNav');await choose('#307');assert((await pos())[0]===1151);assert(!(await p.isVisible('#nav')));await p.keyboard.press('/');await p.waitForSelector('#nav');await p.keyboard.press('Escape');assert(!(await p.isVisible('#nav')));
 await p.setViewportSize({width:1366,height:768});await choose('ct95');await visible();
 const h=await ev(async()=>{await Promise.all([openEntry(1,true),openEntry(4,true),openEntry(1159,true)]);return loaded.rank});
 assert.equal(h,1160);await visible();
 await choose('ct958');await click('[data-panel=idea]');
 for(const language of [0,1,2]){
    await click('[data-lang="'+language+'"]');
    assert(await ev(()=>['idea','pre','variables','trap','pitch'].every(k=>$('text').textContent.includes(course.sources[lang][k]))));
 }
 const v=await ev(async()=>{
   const i=catalog.findIndex(r=>r.ids.includes('min-concat-merge'));
   await openEntry(i,true,catalog[i].ids.indexOf('min-concat-merge'));
   for(let n=0;n<course.samples.length;n++){
     const j=course.samples[n].trace.findIndex(fr=>fr.length===6);
     if(j<0)continue;
     selectExample(n);seek(j);const data=course.samples[n].trace[j];
     selectLanguage(0);const java=$('variables').textContent;
     selectLanguage(2);const py=$('variables').textContent;
     return [java===data[4],py===data[4].slice(0,data[5])+'None'+data[4].slice(data[5]+4),step===j];
   }
 });
 assert.deepEqual(v,[true,true,true]);
 await choose('ct1160');
 await ev(()=>{window.savedCopy='';copy=async v=>{window.savedCopy=v}});
 await click('#copyCode');assert(await ev(()=>savedCopy===course.sources[lang].code));
 await ev(()=>selectExample(1));await click('#text .box:nth-child(3) button');assert(await ev(()=>savedCopy===course.samples[sample].in));
 assert.deepEqual(requests,[]);assert.deepEqual(errors,[]);
 console.log('PASS course links, search, methods, replay, navigation, SQL, samples, 14 screen widths, no network');
 }finally{console.log('errors',errors,'requests',requests);await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
