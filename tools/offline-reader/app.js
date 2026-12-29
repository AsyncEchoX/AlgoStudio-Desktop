'use strict';
const $=id=>document.getElementById(id);
function element(tag,cls='',label=''){
    const node=document.createElement(tag);if(cls)node.className=cls;
    if(label!==undefined)node.textContent=label;return node;
}
function icon(name){
    const glyph=document.createElementNS('http://www.w3.org/2000/svg','svg');
    const ref=document.createElementNS(glyph.namespaceURI,'use');
    ref.setAttribute('href','#'+name);glyph.setAttribute('aria-hidden','true');glyph.append(ref);return glyph;
}
function button(cls,label,click,title){
    const node=element('button',cls,label);node.type='button';node.onclick=click;if(title)node.title=title;return node;
}
function link(label,url){
    const node=element('a','',label);node.href=url;node.target='_blank';node.rel='noopener noreferrer';
    node.append(icon('external'));return node;
}
const searchNames=entry=>[entry.title,entry.slug,entry.source,entry.ref,entry.topic,...entry.ids,...entry.names,entry.sql?'SQL 数据库':''].join(' ').toLowerCase();
const keys=catalog.map(searchNames);
let timer=0,flash=0,token=0,scope=0,lang=0,active=-1,method=0,sample=0,step=0,tab='problem';
let course,loaded,payload,selection=[],highlighted,editorLines=[],lastButton;
const memory=new Map();
function toast(text){$('toast').textContent=text;clearTimeout(flash);flash=setTimeout(()=>$('toast').textContent='',1900)}
async function copy(text){
    try{
        if(!navigator.clipboard)throw new Error('clipboard');
        await navigator.clipboard.writeText(text);toast('已复制');return;
    }catch(_){}
    const box=element('textarea');box.value=text;box.style.position='fixed';box.style.top='0';box.style.left='-10000px';
    document.body.append(box);box.select();let ok=false;
    try{ok=document.execCommand('copy')}catch(_){}box.remove();
    toast(ok?'已复制':'请选中文字后手动复制');
}
function nav(on){
    document.body.classList.toggle('navOpen',on);$('openNav').setAttribute('aria-expanded',String(on));
    if(on){pause();$('query').focus();$('query').select();reveal()}
}
$('openNav').onclick=()=>nav(true);
$('closeNav').onclick=$('curtain').onclick=()=>nav(false);
$('manual').onclick=()=>{pause();$('guide').showModal()};
$('hideHelp').onclick=()=>$('guide').close();
const topics=new Map();
for(const r of catalog)if(r.rank)topics.set(r.topic,(topics.get(r.topic)||0)+1);
function setTopics(){
    const choices=scope===-1?[...new Set(catalog.filter(x=>!x.rank).map(x=>x.topic))]:[...topics.keys()].sort((a,b)=>topics.get(b)-topics.get(a)||a.localeCompare(b,'zh'));
    const keep=$('topic').value;
    $('topic').replaceChildren(new Option('全部分类',''),...choices.map(t=>new Option(t,t)));
    if(choices.includes(keep))$('topic').value=keep;
}
function resultRow(i){
    const r=catalog[i], b=button('item','',()=>openEntry(i,true),r.title);
    const main=element('span','main');const meta=element('span','sub');
    meta.append(element('span','',r.topic+(r.rank?' · '+r.frequency+' 次':'')));
    const level=element('span','',r.level);level.dataset.level=r.level;meta.append(level);
    main.append(element('span','name',r.title),meta);
    b.id='r'+i;b.append(element('span','num',r.rank?String(r.rank).padStart(3,'0'):'—'),main);
    b.setAttribute('aria-current',String(active===i));return b;
}
function reveal(){
    const n=$('r'+active);
    if(!n)return;
    const list=$('results'),offset=n.getBoundingClientRect().top-list.getBoundingClientRect().top;
    if(offset<0||offset+n.offsetHeight>list.clientHeight)list.scrollTop+=offset-(list.clientHeight-n.offsetHeight)/2;
}
function filter(){
    const q=$('query').value.normalize('NFKC').trim().toLowerCase(), topic=$('topic').value, level=$('level').value;
    const number=q.match(/^(?:ct|codetop)\s*(?:第\s*)?(\d{1,4})(?:\s*名)?$/);
    const lc=q.match(/^(?:#|力扣\s*)\s*(.+)$/);
    const freq=q.match(/^(?:频度\s*)?(\d+)\s*次$/);
    selection=[];
    for(let i=0;i<catalog.length;i++){
        const r=catalog[i];
        if((scope===-1?r.rank>0:!r.rank||scope>0&&r.rank>scope)||topic&&topic!==r.topic||level&&level!==r.level)continue;
        if(number?r.rank!==Number(number[1]):lc?r.ref.toLowerCase()!==lc[1]:freq?!r.rank||r.frequency!==Number(freq[1]):q&&!keys[i].includes(q))continue;
        selection.push(i);
    }
    if(q)selection.sort((a,b)=>Number(catalog[b].title.toLowerCase()===q)-Number(catalog[a].title.toLowerCase()===q));
    $('amount').textContent=selection.length.toLocaleString('zh-CN')+' 个结果';
    const list=$('results');
    if(!selection.length){
        const blank=element('div','muted','没有匹配项。可切回全榜或清空筛选。');
        blank.style.padding='16px';blank.append(button('','查看全榜',reset));list.replaceChildren(blank);
    }else list.replaceChildren(...selection.map(resultRow));
    list.scrollTop=0;lastButton=$('r'+active);
}
function setScope(v){
    scope=v;
    for(const b of $('scope').children)b.setAttribute('aria-pressed',String(+b.dataset.value===v));
    setTopics();filter();
}
function reset(){
    $('topic').value=$('level').value=$('query').value='';setScope(0);reveal();
}
for(const b of $('scope').children)b.onclick=()=>{
    $('topic').value='';setScope(+b.dataset.value);
};
$('query').oninput=$('topic').onchange=$('level').onchange=filter;
$('reset').onclick=reset;
$('query').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing&&selection.length){e.preventDefault();openEntry(selection[0],true)}};
async function loadEntry(i){
    if(memory.has(i))return memory.get(i);
    const bytes=Uint8Array.from(atob(encoded[catalog[i].ids[0]]),ch=>ch.charCodeAt(0));
    const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
    const body=await new Response(stream).json();
    if(memory.size>=4)memory.delete(memory.keys().next().value);
    memory.set(i,body);return body;
}
function syncLink(){
    if(!course)return;
    const next='#'+course.id;
    if(location.hash!==next)try{history.replaceState(null,'',next)}catch(_){}
}
async function openEntry(i,clear,part=0){
    if(!Number.isInteger(i)||i<0||i>=catalog.length)return;
    pause();if($('guess').open)$('guess').close();const revision=++token;
    try{
        const pkg=await loadEntry(i);if(revision!==token)return;
        payload=pkg;loaded=catalog[i];active=i;
        lastButton?.setAttribute('aria-current','false');lastButton=$('r'+i);lastButton?.setAttribute('aria-current','true');
        $('title').textContent=loaded.title;document.title=loaded.title+' · AlgoStudio';
        $('badge').textContent=payload.badge;$('badge').title=payload.detail;
        $('difficulty').textContent=loaded.level;$('difficulty').dataset.level=loaded.level;
        $('category').textContent=loaded.topic;
        $('source').href='https://leetcode.cn/problems/'+loaded.slug+'/';
        $('source').replaceChildren((loaded.related?'关联练习 ':'力扣 ')+loaded.ref,icon('external'));
        if(clear){nav(false);$('query').blur();window.scrollTo(0,0);$('title').focus({preventScroll:true})}
        $('methods').replaceChildren(...loaded.names.map((name,index)=>{
            const b=button('',name,()=>chooseMethod(index));if(index===0&&loaded.rank)b.prepend(element('span','','首选'));return b;
        }));
        tab='problem';chooseMethod(part);reveal();
    }catch(err){
        console.error(err);
        if(revision===token)$('title').textContent='未能读取本地课件，请使用新版 Edge、Chrome、Firefox 或 Safari 打开完整文件。';
    }
}
function chooseMethod(k){
    pause();method=k;
    for(const [i,b] of Array.from($('methods').children).entries())b.setAttribute('aria-pressed',String(i===method));
    const old=course?.samples[sample]?.in;const keep=course&&payload.methods.includes(course);
    course=payload.methods[k];step=0;
    const matched=keep?course.samples.findIndex(e=>e.in===old):0;
    sample=Math.max(0,matched);
    if(matched<0)toast('此解法没有相同的内置输入，已切到样例 1');
    $('example').replaceChildren(...course.samples.map((ex,i)=>new Option('样例 '+(i+1),i)));
    $('example').value=String(sample);
    document.querySelector('[data-panel=sql]').hidden=!course.sql;
    if(tab==='sql'&&!course.sql)tab='problem';
    renderText();renderCode();paint();syncLink();
}
function selectExample(i){
    pause();sample=i;step=0;$('example').value=String(i);
    if(tab==='problem')renderText(true);
    paint();
}
$('example').onchange=()=>selectExample(+$('example').value);
function snippet(title,body){
    const box=element('div','box'), top=element('div','row',title);
    const b=button('','复制',()=>copy(body));b.prepend(icon('copy'));
    top.append(b);box.append(top,element('pre','',body||'""'));return box;
}
function renderText(keepScroll=false){
    const area=$('text'), last=area.scrollTop, fragment=document.createDocumentFragment();
    const para=(str,cls='')=>{if(str)fragment.append(element('p',cls,str))};
    function group(title,body){if(body){fragment.append(element('h3','',title));para(body)}}
    for(const b of $('topics').children)b.setAttribute('aria-pressed',String(b.dataset.panel===tab));
    $('text').hidden=tab==='visual';$('visual').hidden=tab!=='visual';
    if(tab==='visual'){visualStep();return}
    const item=course.samples[sample], guide=course.sources[lang];
    if(tab==='problem'){
        para(course.body);
        const c=element('div','sampleNumbers');c.append(element('b','','样例'));
        course.samples.forEach((e,n)=>{
            const b=button('',String(n+1),()=>selectExample(n),'回放样例 '+(n+1));
            b.setAttribute('aria-pressed',String(n===sample));c.append(b);
        });
        fragment.append(c,snippet('输入',item.in),snippet('预期输出',item.out));
        if(sample===0)para(course.first,'muted');
        group('输入与输出',course.sources[lang].format);group('范围与约定',course.limits);
    }else if(tab==='idea'){
        group('解题思路',guide.idea);group('先备知识',guide.pre);group('解法选择',payload.rationale);group('变量',guide.variables);group('边界情况',guide.boundary);group('易错点',guide.trap);group('面试表达',guide.pitch);
    }else if(tab==='proof'){
        group('时间复杂度',guide.time);group('空间复杂度',guide.space);group('不变量',guide.invariant);group('正确性',guide.proof);
    }else if(tab==='sql'&&course.sql){
        para(course.notice||'请在独立的 SQLite 练习数据库中运行。');
        fragment.append(snippet('SQL 参考解法',course.sql));
    }
    const links=element('div','links');
    if(course.article)links.append(link(course.article[0]+' · '+course.article[2],course.article[1]));
    links.append(element('span','muted',payload.detail),element('code','muted','练习目录  '+course.id+'/'));
    fragment.append(links);area.replaceChildren(fragment);area.scrollTop=keepScroll?last:0;
}
for(const b of $('topics').children)b.onclick=()=>{if(course){tab=b.dataset.panel;renderText()}};
const reserved=[
    'abstract assert boolean break byte case catch char class const continue default do double else enum extends final finally float for if implements import instanceof int interface long native new package private protected public record return short static strictfp super switch synchronized this throw throws transient try var void volatile while true false null yield',
    'alignas alignof and and_eq asm auto bitand bitor bool break case catch char char16_t char32_t char8_t class compl concept const consteval constexpr constinit const_cast continue co_await co_return co_yield decltype default delete do double dynamic_cast else enum explicit export extern false float for friend goto if inline int long mutable namespace new noexcept not not_eq nullptr operator or or_eq private protected public register reinterpret_cast requires return short signed sizeof static static_assert static_cast struct switch template this thread_local throw true try typedef typeid typename union unsigned using virtual void volatile wchar_t while xor xor_eq',
    'False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case'
].map(s=>new Set(s.split(' ')));
function syntax(row,line){
    const re=lang===2?/("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(#.*)|(\b(?:0x[\da-f]+|\d[\d_.]*(?:e[+-]?\d+)?)\b)|([a-z_$][\w$]*)/gi:/("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(\/\/.*|\/\*.*?\*\/)|(\b(?:0x[\da-f]+|\d[\d_.]*(?:e[+-]?\d+)?)[ful]*\b)|([a-z_$][\w$]*|#include)/gi;
    let p=0;
    for(const match of line.matchAll(re)){
        const word=match[0];
        const cls=match[1]?'str':match[2]?'comment':match[3]?'digit':reserved[lang].has(word)||word==='#include'?'kw':/^\s*\(/.test(line.slice(match.index+word.length))?'fn':'';
        if(!cls)continue;
        if(p<match.index)row.append(line.slice(p,match.index));
        row.append(element('span',cls,word));p=match.index+word.length;
    }
    if(p<line.length)row.append(line.slice(p));
}
function renderCode(){
    const page=course.sources[lang];highlighted=null;
    editorLines=page.code.replace(/\n$/,'').split('\n').map((line,i)=>{
        const row=element('div','line'), src=element('code'), label=element('span','lineno',String(i+1));
        label.setAttribute('aria-hidden','true');
        if(page.notes[i+1])row.title=page.notes[i+1];
        syntax(src,line);row.append(label,src);return row;
    });
    $('code').replaceChildren(...editorLines);$('code').scrollTop=0;
}
function scrollLine(center=false){
    if(!highlighted)return;
    const box=$('code'), space=box.clientHeight, top=highlighted.offsetTop, height=highlighted.offsetHeight, y=top-box.scrollTop;
    if(center||y<0||y+height>space){
        box.scrollTop=Math.max(0,top-Math.max(0,(space-height)*0.41));
    }
}
function paint(center=false){
    if(!course)return;
    const ex=course.samples[sample], max=ex.trace.length, frame=ex.trace[step], n=frame[lang];
    const current=editorLines[n-1], guide=course.sources[lang];
    if(!current)throw Error(course.id+' '+lang+' '+n);
    if(highlighted!==current){
        highlighted?.classList.remove('on');highlighted?.removeAttribute('aria-current');
        current.classList.add('on');current.setAttribute('aria-current','step');highlighted=current;
    }
    scrollLine(center);
    $('action').textContent=ops[frame[3]];
    $('line').textContent='第 '+n+' 行';
    $('note').textContent=course.sources[lang].notes[n]||(step===max-1?'查看本组样例的输出。':guide.idea);
    $('note').scrollTop=0;
    const displayed=lang===2&&frame.length===6?frame[4].slice(0,frame[5])+'None'+frame[4].slice(frame[5]+4):frame[4];
    const vars=displayed||(step===max-1?'结果 = '+(ex.out||'""'):'此步骤没有记录变量');
    $('variables').textContent=vars;$('variables').title=vars;$('variables').scrollLeft=0;$('variables').scrollTop=0;
    $('scrub').max=max;$('scrub').value=step+1;$('counter').textContent=(step+1)+' / '+max;
    $('scrub').setAttribute('aria-valuetext','第 '+(step+1)+' 步，共 '+max+' 步');
    $('back').disabled=$('start').disabled=step===0;
    $('forward').disabled=$('finish').disabled=step===max-1;
    $('toggle').disabled=$('scrub').disabled=max<2;
    if(max===step+1)pause();
    if(tab==="visual")visualStep();
}
function pause(){
    if(timer)clearTimeout(timer);
    timer=0;$('toggle').setAttribute('aria-label','播放');$('toggle').replaceChildren(icon('play'));boardControls();
}
function tick(){
    if(timer)clearTimeout(timer);
    timer=setTimeout(()=>{
        if(step+1<course.samples[sample].trace.length){step++;paint()}
        else pause();
        if(timer)tick();
    },950/Number($('speed').value));
}
function play(){
    if(!course||$('toggle').disabled)return;
    if(timer){pause();return}
    if(step+1>=course.samples[sample].trace.length){step=0;paint(true)}
    $('toggle').setAttribute('aria-label','暂停');$('toggle').replaceChildren(icon('pause'));tick();boardControls();
}
function seek(n){
    if(!course)return;
    pause();const end=course.samples[sample].trace.length-1;
    step=Math.max(0,Math.min(n,end));paint();
}
function selectLanguage(i){
    if(!course||i===lang)return;
    lang=i;for(const b of $('languages').children)b.setAttribute('aria-pressed',String(+b.dataset.lang===lang));
    renderText(true);
    renderCode();paint(true);
}
for(const b of $('languages').children)b.onclick=()=>selectLanguage(+b.dataset.lang);
$('copyCode').onclick=()=>{if(course)copy(course.sources[lang].code)};
$('start').onclick=()=>seek(0);
$('back').onclick=()=>seek(step-1);
$('forward').onclick=()=>seek(step+1);
$('finish').onclick=()=>seek(Infinity);
$('toggle').onclick=play;$('scrub').oninput=e=>seek(+e.target.value-1);
$('speed').onchange=()=>{if(timer)tick()};
window.addEventListener('keydown',e=>{
    if(e.isComposing||e.ctrlKey||e.altKey||e.metaKey||$('guide').open||$('guess').open)return;
    if(e.key==='Escape'){
        const open=document.body.classList.contains('navOpen');
        nav(false);$('query').blur();if(open)$('openNav').focus();
        return;
    }
    if(document.body.classList.contains('navOpen')&&e.key==='Tab'){
        const inputs=Array.from($('nav').querySelectorAll('button,select,input')).filter(n=>n.offsetWidth&&!n.disabled);
        if(e.shiftKey&&e.target===inputs[0]){e.preventDefault();inputs.at(-1)?.focus()}
        else if(!e.shiftKey&&e.target===inputs.at(-1)){e.preventDefault();inputs[0]?.focus()}
        return;
    }
    if(e.target.matches('input,select,textarea'))return;
    if(e.key==='/'){
        e.preventDefault();
        if(matchMedia('(max-width: 1020px)').matches){pause();nav(true)}
        else{$('query').focus();$('query').select()}
        return;
    }
    if(document.body.classList.contains('navOpen'))return;
    if(e.key===' '&&(!e.target.closest('button')||e.target.id==='toggle'||e.target.id==='vt')){e.preventDefault();if(!e.repeat)play()}
    else if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();seek(step+(e.key==='ArrowLeft'?-1:1))}
});
new ResizeObserver(()=>scrollLine()).observe($('code'));
addEventListener('resize',()=>{if(innerWidth>1020)nav(false)});
document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()});
function fromHash(){
    const name=location.hash.slice(1);
    let i=catalog.findIndex(r=>r.ids.includes(name)),k=0;
    if(i>=0)k=catalog[i].ids.indexOf(name);
    else if(/^ct\d{1,4}$/i.test(name))i=catalog.findIndex(r=>r.rank===+name.slice(2)&&r.rank>0);
    if(i<0)i=0;
    $('topic').value=$('level').value=$('query').value='';
    setScope(catalog[i].rank?0:-1);openEntry(i,false,k);
}
setupDiagrams();
addEventListener('hashchange',fromHash);
fromHash();
