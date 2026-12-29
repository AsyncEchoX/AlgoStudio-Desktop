'use strict';
// Build each view from the desktop lesson's Board, including source IDs and zero-based pointers.
const laneTypes={ARRAY:'数组',STRING:'字符串',STACK:'栈',QUEUE:'队列',DEQUE:'双端队列',HASH:'哈希表',HEAP:'堆',DP:'动态规划',PATH:'路径',RESULT:'结果',DISTANCE:'距离'};
const shapeTypes={LIST:'链表',TREE:'树',GRAPH:'图',RECURSION:'递归树',TRIE:'前缀树'};
function compactValue(value,n=14){
    const chars=Array.from(value);
    if(chars.length>n)return chars.slice(0,n-1).join('')+'…';
    return value===''?'""':value===' '?'␣':value;
}
function cellValue(value,cls,size=14,caption=''){
    const short=compactValue(value,size),node=element('span','cell '+cls,short);
    node.title=caption+value;
    if(short!==value||Array.from(value).length>6){
        node.classList.add('inspect');node.dataset.information=caption+value;
        node.tabIndex=0;node.setAttribute('role','button');node.setAttribute('aria-label',caption+value);
    }
    return node;
}
function diagramPart(name,kind,info){
    const part=element('section','part'),head=element('div','partTitle'),body=element('div','partBody');
    const label=element('strong','',name||kind);
    label.title=name||kind;head.append(label);
    if(name&&name!==kind)head.append(element('span','type',kind));
    head.append(element('span','metaCount',info));part.append(head,body);return [part,body];
}
function compactPointer(labels){
    const title=labels.join(' · ');
    return title.length>14?title.slice(0,13)+'…':title;
}
function lanePart(lane){
    const n=lane.values.length,active=new Set(lane.active),done=new Set(lane.done),deps=new Set(lane.deps);
    const [part,body]=diagramPart(lane.name,lane.name==="当前状态"?"当前状态":laneTypes[kinds[lane.kind]],n+' 项');
    const list=element('div','lane');
    const tags=new Map();
    for(const [key,i] of lane.pointers){
        if(!tags.has(i))tags.set(i,[]);
        tags.get(i).push(key);
    }
    // Pointers just outside an array describe half-open intervals and empty searches.
    const marks=[...tags.keys()].sort((a,b)=>a-b);
    function item(i,beyond){
        const col=element('div','col'+(beyond?' outside':''));
        const labels=tags.get(i)||[];
        if(tags.size>0){
            const pointer=element('b','pointer',compactPointer(labels));
            pointer.title=labels.join(' · ');col.append(pointer);
        }
        const swap=lane.a>=0&&(lane.a===i||lane.b===i);
        const state=active.has(i)||swap?'active':deps.has(i)?'dep':(lane.lo>=0&&lane.lo<=i&&i<lane.hi)?'range':done.has(i)?'done':'';
        const value=beyond?'∅':lane.values[i];
        const field=cellValue(value,state,22,(labels.length?labels.join('、')+'   ':'')+lane.name+' ['+i+']  ');
        if(labels.length){
            field.classList.add('pointed','inspect');
            field.dataset.information=field.title;field.tabIndex=0;field.setAttribute('role','button');field.setAttribute('aria-label',field.title);
        }
        col.append(field,element('small','index',(swap?'⇄ ':'')+i));
        list.append(col);
    }
    for(const i of marks)if(i<0)item(i,true);
    for(let i=0;i<n;i++)item(i,false);
    for(const i of marks)if(i>=n)item(i,true);
    if(!list.childElementCount)list.append(element('span','empty','空'));
    body.append(list);return part;
}
function gridPart(g){
    const [part,body]=diagramPart(g.name,'表格',g.rows+' × '+g.cols);
    if(g.values.length===0){body.append(element('div','empty','空表'));return part}
    const table=element('div','matrix');
    const deps=new Set(g.deps),path=new Set(g.path);
    table.style.gridTemplateColumns='minmax(18px,auto) repeat('+g.cols+',minmax(30px,max-content))';
    table.append(element('span'));
    for(let j=0;j<g.cols;j++)table.append(element('small','axis',j));
    for(let i=0;i<g.rows;i++){
        table.append(element('small','axis',i));
        for(let j=0;j<g.cols;j++){
            const k=i*g.cols+j;
            table.append(cellValue(g.values[k],g.current===k?'active':deps.has(k)?'dep':path.has(k)?'range':'',12,'['+i+', '+j+']  '));
        }
    }
    body.append(table);return part;
}
function svgElement(tag,attrs={},label){
    const svg=document.createElementNS('http://www.w3.org/2000/svg',tag);
    for(const [key,value] of Object.entries(attrs))svg.setAttribute(key,String(value));
    if(label!==undefined)svg.textContent=label;
    return svg;
}
function netLayout(nodes,edges,shape){
    const positions=new Map(),count=nodes.length;
    let wide=0;
    for(const v of nodes)wide=Math.max(wide,Array.from(compactValue(v.text,16)).reduce((a,c)=>a+(c.charCodeAt(0)>255?14:8),0));
    const boxWidth=Math.max(36,wide+18),pitchX=boxWidth+(shape==='LIST'?42:18),pitchY=86;
    if(shape==='GRAPH'&&count>2){
        // Input order fixes vertex positions even as edge highlights change.
        const radius=Math.max(80,pitchX*count/(2*Math.PI));
        nodes.forEach((node,i)=>{
            const a=2*Math.PI*i/count-Math.PI/2;
            positions.set(node.id,[radius+radius*Math.cos(a),radius+radius*Math.sin(a)]);
        });
    }else if(shape==='LIST'||shape==='GRAPH'){
        nodes.forEach((v,i)=>positions.set(v.id,[i*pitchX,0]));
    }else{
        const children=new Map(nodes.map(v=>[v.id,[]])),incoming=new Set();
        for(const e of edges)if(e.to!==e.from){children.get(e.from).push(e);incoming.add(e.to)}
        const seen=new Set();let cursor=0;
        function layout(id,depth){
            seen.add(id);
            const targets=children.get(id).filter(e=>!seen.has(e.to));
            if(shape==='TREE'&&targets.some(e=>e.text==='L'||e.text==='R'))targets.sort((a,b)=>a.text==='L'?-1:b.text==='L'?1:0);
            const cols=[];
            for(const edge of targets){
                if(seen.has(edge.to))continue;
                if(targets.length===1&&edge.text==='R')cursor+=.52;
                cols.push(layout(edge.to,depth+1));
                if(targets.length===1&&edge.text==='L')cursor+=.52;
            }
            let col=cols.length?(cols[0]+cols.at(-1))/2:cursor++;
            if(cols.length===1&&targets[0].text==='L')col+=.35;
            if(cols.length===1&&targets[0].text==='R')col-=.35;
            positions.set(id,[col*pitchX,depth*pitchY]);return col;
        }
        for(const node of [...nodes.filter(v=>!incoming.has(v.id)),...nodes]){
            if(!seen.has(node.id)){layout(node.id,0);cursor+=.42}
        }
    }
    const xx=Array.from(positions.values(),p=>p[0]),yy=Array.from(positions.values(),p=>p[1]);
    const left=Math.min(...xx),right=Math.max(...xx),top=Math.min(...yy),bottom=Math.max(...yy);
    const side=boxWidth/2+24;
    for(const [id,p] of positions)positions.set(id,[p[0]-left+side,p[1]-top+54]);
    return {positions,boxWidth,width:Math.ceil(right-left+2*side),height:Math.ceil(bottom-top+105)};
}
function networkPart(net){
    const shape=shapes[net.shape],n=net.nodes.length;
    const [part,body]=diagramPart(net.name,shapeTypes[shape],n+' 节点');
    if(n===0){body.append(element('div','empty','空结构'));return part}
    const {positions,boxWidth,width,height}=netLayout(net.nodes,net.edges,shape);
    const chart=svgElement('svg',{class:'network',viewBox:'0 0 '+width+' '+height,width,height,role:'group','aria-label':net.name});
    const ptr=new Map();
    for(const [label,id] of net.pointers){
        if(!ptr.has(id))ptr.set(id,[]);ptr.get(id).push(label);
    }
    const paired=new Set(net.edges.map(e=>e.from+':'+e.to));
    for(const e of net.edges){
        const color=['#8b9fae','#cf6c10','#649685','#069278','#196eb2','#ced7dd','#c74543','#23394a'][e.mark];
        const [x,y]=positions.get(e.from),[xx,yy]=positions.get(e.to);
        const dx=xx-x,dy=yy-y,len=Math.hypot(dx,dy)||1;
        const loop=e.from===e.to;
        const bend=shape==='LIST'&&Math.abs(dx)>boxWidth*1.8+42?Math.sign(dx)*65:paired.has(e.to+':'+e.from)?29:0;
        const cx=(x+xx)/2-bend*dy/len,cy=(y+yy)/2+bend*dx/len;
        let x1,y1,x2,y2,lastX=cx,lastY=cy,line,lx,ly;
        if(loop){
            x1=x-11;y1=y-14;x2=x+11;y2=y-14;lastX=x+33;lastY=y-53;
            line='M'+x1+' '+y1+' C'+(x-33)+' '+(y-53)+' '+lastX+' '+lastY+' '+x2+' '+y2;
            lx=x;ly=y-42;
        } else{
            function clip(ax,ay){
                const ux=cx-ax,uy=cy-ay;
                const t=Math.min(1,(boxWidth/2+1)/Math.abs(ux),18/Math.abs(uy));
                return [ax+t*ux,ay+t*uy];
            }
            [x1,y1]=clip(x,y);[x2,y2]=clip(xx,yy);
            line='M'+x1+' '+y1+' Q'+cx+' '+cy+' '+x2+' '+y2;
            lx=(x1+2*cx+x2)/4;ly=(y1+2*cy+y2)/4;
        }
        chart.append(svgElement('path',{d:line,stroke:color,'stroke-width':e.mark===1||e.mark===3?2.5:1.45}));
        if(e.directed){
            const angle=Math.atan2(y2-lastY,x2-lastX)*180/Math.PI;
            chart.append(svgElement('path',{d:'M-7 -3.4 L0 0 L-7 3.4 Z',transform:'translate('+x2+' '+y2+') rotate('+angle+')',fill:color,stroke:'none'}));
        }
        if(e.text&&!(shape==='LIST'&&e.text==='next')){
            const label=svgElement('text',{x:lx,y:ly-4,class:'edgeName'},compactValue(e.text,9));
            label.append(svgElement('title',{},e.text));chart.append(label);
        }
    }
    for(const node of net.nodes){
        const [x,y]=positions.get(node.id);
        const tags=ptr.get(node.id)||[];
        const label=node.text,short=compactValue(label,16);
        const title=net.name+'  #'+node.id+'  '+label+(tags.length?'   '+tags.join(' · '):'');
        const group=svgElement('g',{transform:'translate('+x+' '+y+')',class:'vertex '+marks[node.mark].toLowerCase()+(tags.length?' pointed':''),role:'button',tabindex:0,'aria-label':title});
        group.dataset.information=title;
        group.append(svgElement('title',{},title));
        group.append(svgElement('rect',{x:-boxWidth/2,y:-17,width:boxWidth,height:34,rx:boxWidth===36?17:8}));
        group.append(svgElement('text',{y:4},short));
        if(tags.length)group.append(svgElement('text',{y:-26,class:'pinName'},compactValue(tags.join(' · '),Math.max(7,Math.round(boxWidth/7)))));
        chart.append(group);
    }
    body.append(chart);
    const outside=[...ptr].filter(([id])=>!positions.has(id));
    if(outside.length)body.after(element('div','extraPtrs',outside.map(([id,names])=>names.join('、')+' → '+(id<0?'∅':id)).join('   ·   ')));
    return part;
}
if(typeof module!=='undefined'&&module.exports)module.exports={netLayout};
