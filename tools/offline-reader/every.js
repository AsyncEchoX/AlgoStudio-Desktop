const fs=require('fs'), assert=require('assert/strict'), {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE||undefined,headless:true});
 const errors=[];
 try{
 const p=await b.newPage({viewport:{width:1280,height:790},offline:true});
 p.on('request',r=>errors.push('network'));p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,150))});
 await p.setContent(fs.readFileSync(process.argv[2]||'AlgoStudio-Reader.html','utf8'));await p.waitForSelector('.line.on');
 const totals={};
 for(let start=0;start<1193;start+=40){
    const counts=await p.evaluate(async first=>{
      let entries=0,methods=0,sources=0,samples=0,events=0,sql=0,links=0,visible=0,long=0;
      function ok(value,what){if(!value)throw Error([what,active,method,sample,lang,step,course.id].join(' '))}
      for(let n=first;n<Math.min(first+40,1193);n++){
        await openEntry(n,false);
        ok(active===n&&loaded.names.length===payload.methods.length&&$('title').textContent===loaded.title,'catalog');
        entries++;
        for(let k=0;k<loaded.names.length;k++){
          if(k>0)chooseMethod(k);methods++;ok(course.id===loaded.ids[k],'method id');
          for(const panel of ['problem',...(course.sql?['sql']:[])]){
            tab=panel;renderText();const t=$('text').textContent;
            if(panel==='problem')ok(t.includes(course.body)&&t.includes(course.limits),'problem');
            if(panel==='sql'){ok($('text').querySelector('pre').textContent===course.sql,'sql');sql++}
          }
          if(course.article){ok($('text').querySelector('a').getAttribute('href')===course.article[1],'article');links++}
          tab='problem';renderText();
          for(let l=0;l<3;l++){
            selectLanguage(l);
            const src=course.sources[lang];
            for(const panel of ['idea','proof']){
              tab=panel;renderText();const t=$('text').textContent;
              if(panel==='idea')ok(t.includes(src.idea)&&t.includes(src.trap)&&t.includes(src.variables)&&t.includes(src.pre)&&t.includes(src.boundary),'idea');
              if(panel==='proof')ok(t.includes(src.time)&&t.includes(src.space)&&t.includes(src.proof),'proof');
            }
            tab='problem';renderText();
            const lines=editorLines.map(line=>line.querySelector('code').textContent);
            ok(lines.join('\n')===src.code.replace(/\n$/,''),'source');sources++;
            for(const e of course.samples){
              if(!l){samples++;events+=e.trace.length}
              for(const f of e.trace){
                ok(lines[f[l]-1]?.trim()&&src.notes[f[l]],'event');
                if(f.length===6)ok(f[4].slice(f[5],f[5]+4)==='void','return offset');
              }
            }
            for(const j of [0,Math.floor(course.samples[0].trace.length/2),course.samples[0].trace.length-1]){
              seek(j);const v=$('code').getBoundingClientRect(),u=highlighted.getBoundingClientRect();
              if(v.height<u.height)long++;
              ok(u.top>=v.top-1.25&&(u.bottom<=v.bottom+1.25||u.height>v.height),'in view '+(u.top-v.top)+' '+(u.bottom-v.bottom));
              ok($('note').textContent===src.notes[course.samples[0].trace[j][l]],'note');
              visible++;
            }
          }
          for(let i=0;i<course.samples.length;i++){
            selectExample(i);const e=course.samples[i],boxes=$('text').querySelectorAll('pre');
            ok(boxes[0].textContent===(e.in||'""')&&boxes[1].textContent===(e.out||'""')&&+$('scrub').max===e.trace.length,'cases');
          }
          selectExample(0);
        }
      }
      return {entries,methods,sources,samples,events,sql,links,visible,long};
    },start);for(const [key,value] of Object.entries(counts))totals[key]=(totals[key]||0)+value;
    console.log(totals.entries,totals.methods,totals.sources,totals.events);
 }
 assert.deepEqual(errors,[]);assert.equal(totals.sources,7410);assert.equal(totals.samples,12921);assert.equal(totals.events,940142);assert.equal(totals.links,698);assert.equal(totals.sql,42);
 console.log('PASS full offline load and browser rendering',JSON.stringify(totals));
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
