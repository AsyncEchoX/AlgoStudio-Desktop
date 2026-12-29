'use strict';
// Exercise the shipped single file offline. No application server or build directory is used.
const fs=require('node:fs'), assert=require('node:assert/strict'), {chromium}=require('playwright');
(async()=>{
    const browser=await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE||undefined,headless:true});
    const errors=[];
    try{
        const p=await browser.newPage({viewport:{width:1366,height:768},offline:true,reducedMotion:'reduce'});
        p.setDefaultTimeout(12000);
        p.on('request',r=>errors.push('request '+r.url().slice(0,60)));
        p.on('pageerror',e=>errors.push(e.message));
        p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,140))});
        await p.setContent(fs.readFileSync(process.argv[2]||'AlgoStudio-Reader.html','utf8'));
        await p.waitForSelector('.line.on');
        const ev=(fn,arg)=>p.evaluate(fn,arg),click=s=>p.locator(s).click(),key=s=>p.keyboard.press(s);
        const ready=()=>p.waitForFunction(()=>deck&&diagramKey===course.id+'/'+sample&&
            $('draw').dataset.lesson===course.id&&+$('draw').dataset.example===sample&&+$('draw').dataset.step===step);
        const show=async(id,n=0,at=0)=>{
            await ev(async([id,n,at])=>{
                const i=catalog.findIndex(e=>e.ids.includes(id));
                if(i<0)throw Error(id);
                await openEntry(i,false,catalog[i].ids.indexOf(id));
                selectExample(n);seek(at);document.querySelector('[data-panel=visual]').click();
            },[id,n,at]);
            await ready();
            assert.deepEqual(await ev(()=>[course.id,sample]),[id,n]);
        };
        const modal=async (selector='#predict')=>{await click(selector);await p.waitForSelector('#guess[open]')};
        const close=async()=>{
            await click('#qdone');
            await p.waitForFunction(()=>!$('guess').open&&questionIndex===-1&&document.activeElement.id==='draw');
        };
        await show('unique');
        await click('#vf');await key('ArrowRight');assert.equal(await ev(()=>step),2);
        await click('#vb');await key('ArrowLeft');assert.equal(await ev(()=>step),0);
        await modal();
        const position=await ev(()=>questionIndex);
        const correct=await ev(()=>deck.question(questionIndex).answer);
        assert.equal(position,3);assert.equal(await ev(()=>step),position-1);
        assert.equal(await ev(()=>$('qprompt').textContent===deck.question(questionIndex).prompt),true);
        await p.fill('#qanswer','不是答案');await key('Enter');
        assert.equal(await ev(()=>$('qresult').className),'wrong');
        assert((await p.textContent('#qresult')).includes(correct));
        assert.equal(await ev(()=>step),position);await close();
        await key(' ');await p.waitForFunction(()=>timer!==0);await key(' ');await p.waitForFunction(()=>timer===0);
        await ev(()=>seek(0));await modal();
        await p.fill('#qanswer',' '+correct+' ');await click('#qsubmit');
        assert.equal(await ev(()=>$('qresult').className),'correct');await close();
        await modal();await key('Escape');await p.waitForFunction(()=>!$('guess').open&&questionIndex<0);
        await click('#methods button:nth-child(2)');await ready();assert.equal(await ev(()=>course.id),'unique-set');
        await modal();assert(await p.isVisible('#qbool'));
        await click('#qbool [data-answer="'+await ev(()=>deck.question(questionIndex).answer.toLowerCase())+'"]');
        assert.equal(await ev(()=>$('qresult').className),'correct');await close();
        await show('kth-largest-bfprt');await modal();
        assert(await ev(()=>questionIndex===0&&$('qdata').open&&$('guess').classList.contains('firstStep')&&
            $('qresult').textContent===''&&getComputedStyle($('guess'),'::backdrop').backdropFilter.includes('blur')));
        await click('#qreveal');assert.equal(await ev(()=>$('qresult').className),'given');await close();
        await show('unique',2);assert(await p.isDisabled('#predict'));
        await p.selectOption('#example','0');await ready();assert(await p.isEnabled('#predict'));
        await click('#vt');await p.waitForFunction(()=>step>0);await click('#vt');assert(await ev(()=>!timer));
        await ev(()=>seek(23));
        const pointed=await ev(()=>$('draw').querySelector('.pointed').dataset.information);
        await p.locator('#draw .pointed').first().focus();await key('Enter');
        assert.equal(await p.textContent('#vexplain'),pointed);
        await click('#vfocus');assert(await ev(()=>$('vexplain').textContent===deck.frame(step).explanation));
        for(const k of [1,2,0]){
            await click('[data-lang="'+k+'"]');await ready();
            assert(await ev(()=>step===23&&editorLines[course.samples[sample].trace[step][lang]-1]===highlighted));
        }
        console.log('PASS predictions, feedback, playback and keyboard');
        for(const [id,n,at,count] of [
            ['queen-count-halves',8,17240,17241],['ct641-pair',5,2,11411],['make24-merge',1,1442],
            ['ct698-split',0,136],['clone-graph-depth',0,37],['odd-even-divide',0,170],['trie',0,16],['lock-meet',0,3]
        ]){
            await show(id,n,at);
            const result=await ev(()=>[step,deck.tape.length,$('draw').querySelectorAll('.matrix .cell').length,
                $('draw').querySelectorAll('.vertex').length]);
            assert.equal(result[0],at,id);
            if(count)assert.equal(result[1],count,id);
            if(id==='ct641-pair')assert(result[2]>=1024,id);
            if(id==='make24-merge')assert(result[3]>=180,id);
            if(result[3]){
                await p.locator('#draw .vertex').first().focus();await key(' ');
                assert(await ev(()=>!timer&&$('vexplain').textContent.includes('#')));
            }
            for(const pos of [0,Math.floor(result[1]/2),result[1]-1,1]){
                await ev(i=>seek(i),pos);await ready();
                assert(await ev(()=>$('vexplain').textContent===deck.frame(step).explanation&&
                    $('vcount').textContent===$('counter').textContent));
            }
        }
        // Change the selected method and sample during asynchronous decompression.
        await ev(async()=>{
            await openEntry(0,false);
            document.querySelector('[data-panel=visual]').click();
            chooseMethod(1);chooseMethod(2);selectExample(1);selectExample(0);seek(Infinity);
        });
        await ready();assert(await ev(()=>course.id===loaded.ids[2]&&sample===0&&step===deck.tape.length-1));
        console.log('PASS long seeks, large drawings and rapid changes');
        for(const w of [1440,1366,1280,1211,1190,1021,1020,840,791,790,600,390,355,320]){
            const h=w===1366?768:w===1021?625:w===1211?675:w>1000?850:740;
            await p.setViewportSize({width:w,height:h});
            const id=await ev(()=>catalog[420].ids[0]);await show(id,0,29);
            await click('#vfocus');
            const layout=await ev(()=>{
                const overflow=['.bar','.controls','#toolbar','#legend','.tabs','.intro','#visual'].filter(
                    s=>document.querySelector(s).scrollWidth>document.querySelector(s).clientWidth+1);
                const c=$('draw').querySelector('.active'),b=c.getBoundingClientRect(),box=$('draw').getBoundingClientRect();
                return {overflow,width:document.documentElement.scrollWidth,
                    shown:b.left>=box.left-1&&b.right<=box.right+1&&b.top>=box.top-1&&b.bottom<=box.bottom+1};
            });
            assert(layout.width<=w&&layout.shown&&!layout.overflow.length,JSON.stringify([w,layout]));
            await click('[data-panel=sql]');assert(await ev(()=>$('text').querySelector('pre').textContent===course.sql));
            await click('[data-panel=visual]');await ready();await modal();await click('#qreveal');
            assert(await ev(()=>$('guess').scrollWidth<=$('guess').clientWidth+1),'dialog clipped at '+w);
            await close();
            await show('ct641-pair',5,11410);
            assert(await ev(()=>$('toolbar').scrollWidth<=$('toolbar').clientWidth+1&&
                document.documentElement.scrollWidth<=window.innerWidth),'long position clipped at '+w);
        }
        console.log('PASS 14 visual layouts and SQL tab navigation');
        assert.deepEqual(errors,[]);
        if(process.argv.includes('--quick'))return;
        await p.setViewportSize({width:1320,height:820});
        let methods=0,frames=0;
        for(let start=0;start<1193;start+=30){
            const result=await ev(async from=>{
                let methods=0,frames=0;
                function check(condition,msg){if(!condition)throw Error(msg+' '+[course.id,sample,step].join('/'))}
                for(let i=from;i<Math.min(1193,from+30);i++){
                    await openEntry(i,false);
                    for(let j=0;j<loaded.ids.length;j++){
                        if(j)chooseMethod(j);
                        tab='visual';renderText();
                        const until=performance.now()+10000;
                        while(!deck||diagramKey!==course.id+'/'+sample){
                            check(performance.now()<until,'unloaded');
                            await new Promise(resolve=>setTimeout(resolve,1));
                        }
                        methods++;
                        const end=course.samples[sample].trace.length-1;
                        for(const at of [0,Math.floor(end/2),end]){
                            seek(at);
                            const data=deck.frame(at),draw=$('draw'),meta=draw.dataset;
                            const f=course.samples[sample].trace[at];
                            check(step===at&&meta.lesson===course.id&&+meta.step===at&&+meta.example===sample,'sync');
                            check($('counter').textContent===$('vcount').textContent&&
                                $('vcount').textContent===(at+1)+' / '+(end+1),'position');
                            check($('vexplain').textContent===data.explanation&&$('vname').textContent.startsWith(ops[f[3]]),'text');
                            check(highlighted===editorLines[f[lang]-1]&&highlighted.classList.contains('on'),'line');
                            check($('predict').disabled===(deck.quizzes.length===0),'quiz');
                            check(draw.children.length===data.lanes.length+data.grids.length+data.networks.length,'sections');
                            check(draw.querySelectorAll('.vertex').length===data.networks.reduce((s,n)=>s+n.nodes.length,0),'nodes');
                            check(draw.querySelectorAll('.matrix .cell').length===data.grids.reduce((s,g)=>s+g.values.length,0),'table');
                            check(draw.querySelectorAll('.col:not(.outside)').length===data.lanes.reduce((s,l)=>s+l.values.length,0),'cells');
                            for(const svg of draw.querySelectorAll('.network')){
                                check(Math.abs(svg.clientWidth-svg.width.baseVal.value)<=1&&Math.abs(svg.clientHeight-svg.height.baseVal.value)<=1,'svg');
                            }
                            frames++;
                        }
                    }
                }
                return [methods,frames];
            },start);
            methods+=result[0];frames+=result[1];
            if(start%150===0)console.log('Reviewed',methods,frames);
        }
        assert.equal(methods,2470);assert.equal(frames,7410);assert.deepEqual(errors,[]);
        console.log('PASS all lessons shown offline',methods,frames);
    }finally{if(errors.length)console.error(errors.slice(0,3));await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
