'use strict';
let deck,sourceDiagrams,diagramKey='',drawingRevision=0,questionKey='',lastQuestion=-1,questionIndex=-1;
const deckCache=new Map();
async function fetchDiagrams(id){
    if(deckCache.has(id))return deckCache.get(id);
    const binary=Uint8Array.from(atob(pictures[id]),c=>c.charCodeAt(0));
    const data=await new Response(new Blob([binary]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
    if(deckCache.size>=2)deckCache.delete(deckCache.keys().next().value);
    deckCache.set(id,data);return data;
}
async function visualStep(){
    if(tab!=='visual'||!course)return;
    const key=course.id+'/'+sample;
    boardControls();
    $('vcount').textContent=(step+1)+' / '+course.samples[sample].trace.length;
    if(diagramKey!==key){
        const revision=++drawingRevision;
        diagramKey=key;deck=null;
        $('draw').replaceChildren(element('div','loading','正在载入本题图解…'));
        $('vdesc').scrollTop=0;
        $('vexplain').textContent='';$('vname').textContent='';
        $('predict').disabled=true;$('predict').textContent='载入图解';
        $('predict').title='正在读取本课图解';
        delete $('draw').dataset.step;delete $('draw').dataset.lesson;
        delete $('draw').dataset.example;
        try{
            const data=await fetchDiagrams(course.id);
            if(revision!==drawingRevision||course.id+'/'+sample!==key){if(revision===drawingRevision)diagramKey='';return}
            sourceDiagrams=data;
            deck=new BoardReader(sourceDiagrams[sample],stride);
            if(deck.tape.length!==course.samples[sample].trace.length)throw Error('画面步数有误');
            lastQuestion=-1;questionKey=key;
            $('draw').scrollTop=0;
        }catch(err){
            if(revision===drawingRevision){
                diagramKey='';deck=null;
                $('draw').replaceChildren(element('p','empty','图解未能载入。请使用完整文件和新版浏览器。'));
            }
            console.error(err);return;
        }
    }
    if(!deck||tab!=='visual')return;
    const state=deck.frame(step), area=$('draw'),oldTop=area.scrollTop;
    const places=new Map(Array.from(area.querySelectorAll('.part'),item=>{
        const host=item.querySelector('.partBody');
        return [item.querySelector('strong').textContent,[host.scrollLeft,host.scrollTop]];
    }));
    const pieces=[...state.lanes.map(lanePart),...state.grids.map(gridPart),...state.networks.map(networkPart)];
    area.replaceChildren(...pieces);
    for(const part of pieces){
        const pos=places.get(part.querySelector('strong').textContent);
        if(pos){const host=part.querySelector('.partBody');host.scrollLeft=pos[0];host.scrollTop=pos[1]}
    }
    area.scrollTop=oldTop;
    $('vname').textContent=ops[course.samples[sample].trace[step][3]]+'  ·  样例 '+(sample+1);
    $('vexplain').textContent=state.explanation;$('vdesc').scrollTop=0;
    $('predict').disabled=!deck.quizzes.length;
    $('predict').textContent=deck.quizzes.length?'预测下一步':'本例无预测';
    $('predict').title=deck.quizzes.length?'本例可预测 '+deck.quizzes.length+' 次':'选择其他样例参加预测';
    area.dataset.step=step;area.dataset.lesson=course.id;area.dataset.example=sample;
    centerActive(false);
}
function boardControls(){
    if(tab!=='visual'||!course)return;
    $('vt').disabled=course.samples[sample].trace.length<2;
    $('vb').disabled=step===0;
    $('vf').disabled=step>=course.samples[sample].trace.length-1;
    $('vt').replaceChildren(icon(timer?'pause':'play'));
    const action=timer?'暂停':'播放';
    $('vt').title=action;$('vt').setAttribute('aria-label',action);
}
function focusWithin(host,target,horizontal=false,force=false){
    const a=host.getBoundingClientRect(), b=target.getBoundingClientRect();
    const extent=horizontal?host.clientWidth:host.clientHeight;
    const start=horizontal?b.left-a.left:b.top-a.top,side=horizontal?b.width:b.height;
    if(force||start<0||start+side>extent){
        const change=start-Math.max(0,(extent-side)*.46);
        if(horizontal)host.scrollLeft+=change;else host.scrollTop+=change;
    }
}
function centerActive(force=true){
    const area=$('draw');let best=null;
    const priority=['.active','.focus','.pointed','.dep','.range'];
    for(const part of area.querySelectorAll('.partBody')){
        const cell=priority.map(key=>part.querySelector(key)).find(Boolean);
        if(!cell)continue;
        const target=cell.closest('.col')||cell;
        focusWithin(part,target,true,force);focusWithin(part,target,false,force);
    }
    for(const key of priority){if((best=area.querySelector(key)))break}
    if(best)focusWithin(area,best.closest('.col')||best,false,force);
    else if(force)area.scrollTop=0;
    if(best&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches&&best.animate){
        best.animate([{opacity:.62},{opacity:1}],{duration:Math.min(160,600/Number($('speed').value))});
    }
}
function normalizeAnswer(value){
    const cleaned=value.trim().replace(/[\t\n\r\f\v ]+/g,'').replaceAll('，',',').replaceAll('−','-').replaceAll('＜','<').replaceAll('＝','=').replaceAll('＞','>');
    if(['是','对','正确'].includes(cleaned))return 'true';
    if(['否','错','错误'].includes(cleaned))return 'false';
    return cleaned.toLowerCase();
}
function prepareQuestion(){
    if(!deck||!deck.quizzes.length)return;
    pause();
    let q=deck.quizzes.find(i=>i>step||(step===0&&i===0&&lastQuestion!==0));
    if(q===undefined)q=deck.quizzes[0];
    questionIndex=q;lastQuestion=q;
    seek(Math.max(0,q-1));
    const item=deck.question(q),isBool=['true','false'].includes(normalizeAnswer(item.answer));
    $('qposition').textContent='样例 '+(sample+1)+'   ·   第 '+(q+1)+' 步   ·   预测 '+(deck.quizzes.indexOf(q)+1)+' / '+deck.quizzes.length;
    $('qinput').textContent=course.samples[sample].in||'""';$('qdata').open=q===0;
    $('qanswer').hidden=isBool;$('qanswer').value='';$('qanswer').disabled=false;$('qbool').hidden=!isBool;
    for(const b of $('qbool').children){b.disabled=false;b.removeAttribute('aria-pressed')}
    $('qprompt').textContent=item.prompt;
    $('qresult').replaceChildren();$('qresult').className='';
    $('qsubmit').hidden=isBool;$('qreveal').hidden=false;$('qdone').hidden=true;
    $('guess').classList.toggle('firstStep',q===0);
    $('guess').showModal();
    (isBool?$('qbool').firstElementChild:$('qanswer')).focus();
}
function checkPrediction(guess){
    if(!deck||questionKey!==course.id+'/'+sample||questionIndex<0||$('qdone').hidden===false)return;
    const item=deck.question(questionIndex),skip=guess===null;
    const correct=!skip&&normalizeAnswer(item.answer)===normalizeAnswer(guess);
    $('qresult').className=skip?'given':correct?'correct':'wrong';
    $('qresult').replaceChildren(element('strong','',skip?'参考答案':correct?'答对了':'再想一想'),
        element('p','', (skip?'':'正确答案为 ')+(item.answer||'""')),element('div','reason',item.reason));
    $('qdone').hidden=false;$('qsubmit').hidden=true;$('qreveal').hidden=true;
    $('qanswer').disabled=true;
    for(const b of $('qbool').children){
        b.disabled=true;if(b.dataset.answer===guess)b.setAttribute('aria-pressed','true');
    }
    seek(questionIndex);$('qdone').focus();
}
function setupDiagrams(){

    $('vb').onclick=()=>seek(step-1);$('vf').onclick=()=>seek(step+1);$('vt').onclick=play;
    $('predict').onclick=prepareQuestion;
    $('qform').onsubmit=e=>{e.preventDefault();checkPrediction($('qanswer').value)};
    for(const b of $('qbool').children)b.onclick=()=>checkPrediction(b.dataset.answer);
    $('qreveal').onclick=()=>checkPrediction(null);
    $('cancelGuess').onclick=$('qdone').onclick=()=>$('guess').close();
    $('guess').onclose=()=>{
        if($('guess').open)return;
        questionIndex=-1;
        if(tab==='visual')($('qdone').hidden?$('predict'):$('draw')).focus({preventScroll:true});
    };
    function detail(e){
        const t=e.target.closest('[data-information]');if(!t)return;
        e.preventDefault();pause();
        $('vname').textContent='查看元素  ·  再次定位即可返回步骤说明';
        $('vexplain').textContent=t.dataset.information;$('vdesc').scrollTop=0;
    }
    $('draw').onclick=detail;
    $('draw').onkeydown=e=>{
        if((e.key==='Enter'||e.key===' ')&&e.target.closest('[data-information]')){
            detail(e);e.stopPropagation();
        }
    };
    $('vfocus').onclick=()=>{if(deck){visualStep();centerActive()}};
}
