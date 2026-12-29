'use strict';
const fs=require('node:fs'), path=require('node:path'), zlib=require('node:zlib'), crypto=require('node:crypto'), assert=require('node:assert/strict');
const {BoardReader}=require('./decode.js');
const {netLayout}=require('./diagram.js');
const source=process.argv[2]||'AlgoStudio-Reader.html';
const raw=fs.statSync(source).isDirectory();
const body=raw?'':fs.readFileSync(source,'utf8');
const packed=raw?null:JSON.parse(body.match(/^const pictures=(.*);$/m)[1]);
const ids=raw?fs.readdirSync(path.join(source,'boards')).map(f=>f.slice(0,-5)):Object.keys(packed);
const types=raw?['LIST','TREE','GRAPH','RECURSION','TRIE']:JSON.parse(body.match(/^const \{catalog,ops,stride,kinds,shapes,marks\}=(.*);$/m)[1]).shapes;
const cases={}, counts={}, largest={};
function track(name,id,sample,at,value=1){
    counts[name]=(counts[name]||0)+1;
    if(!cases[name]||largest[name]<value){largest[name]=value;cases[name]=[id,sample,at,value]}
}
function geometry(net,id){
    if(!net.nodes.length)return;
    const {positions,boxWidth,width,height}=netLayout(net.nodes,net.edges,types[net.shape]);
    assert.equal(positions.size,net.nodes.length,id);
    const nearby=new Map(),stride=2+Math.ceil(width/boxWidth);
    for(const [x,y] of positions.values()){
        assert(x>=boxWidth/2&&x<=width-boxWidth/2&&y>=17&&y<=height-17,[id,x,y,width,height]);
        const k=Math.floor(y/34)*stride+Math.floor(x/boxWidth);
        for(let i=k-stride;i<=k+stride;i+=stride)for(let j=i-1;j<=i+1;j++){
            const p=nearby.get(j);
            if(p&&Math.abs(x-p[0])<boxWidth&&Math.abs(y-p[1])<34)throw Error('overlap '+[id,types[net.shape],x,y,p,boxWidth].join(','));
        }
        nearby.set(k,[x,y]);
    }
}
const stats={lessons:0,samples:0,steps:0,questions:0,lanes:0,cells:0,grids:0,squares:0,networks:0,vertices:0,edges:0};
let max=0;
for(const id of ids){
    const bytes=raw?fs.readFileSync(path.join(source,'boards',id+'.json')):zlib.gunzipSync(Buffer.from(packed[id],'base64'));
    max=Math.max(max,bytes.length);
    const samples=JSON.parse(bytes);
    let quizzes=0;
    for(const [example,sample] of samples.entries()){
        const reader=new BoardReader(sample),hash=crypto.createHash('sha256');
        if(!reader.quizzes.length)track('noQuiz',id,example,0);
        track('steps',id,example,0,reader.tape.length);
        let tick=0,buf=Buffer.alloc(4096);
        for(const record of reader.tape){
            const view=reader.frame(tick);
            const size=reader.cells.length;
            if(buf.length<4*(size+1))buf=Buffer.alloc(8*(size+1));
            buf.writeInt32LE(size,0);
            for(let j=0;j<size;j++)buf.writeInt32LE(reader.cells[j],4*(j+1));
            hash.update(buf.subarray(0,4*(size+1)));
            assert(view.lanes.length+view.grids.length+view.networks.length>0);
            assert.equal(typeof view.explanation,'string');
            for(const lane of view.lanes){
                stats.lanes++;stats.cells+=lane.values.length;assert(lane.kind>=0&&lane.kind<=10);
            }
            for(const grid of view.grids){
                track('grid',id,example,tick,grid.values.length);
                stats.grids++;stats.squares+=grid.values.length;assert.equal(grid.values.length,grid.rows*grid.cols);
            }
            for(const net of view.networks){
                track(types[net.shape],id,example,tick,net.nodes.length);
                geometry(net,id);
                stats.networks++;stats.vertices+=net.nodes.length;stats.edges+=net.edges.length;
                const nodes=new Set(net.nodes.map(x=>x.id));
                assert.equal(nodes.size,net.nodes.length,id);
                assert(net.shape>=0&&net.shape<=4);
                for(const e of net.edges)assert(nodes.has(e.from)&&nodes.has(e.to),id);
            }
            if(record[2]){
                const q=reader.question(tick);
                assert(q.prompt&&typeof q.answer==='string'&&typeof q.reason==='string',id);
                if(!tick)track('first',id,example,tick);
                if(/^(true|false)$/i.test(q.answer))track('boolean',id,example,tick);
                if(/^-?\d+$/.test(q.answer))track('number',id,example,tick);
                track('answer',id,example,tick,q.answer.length);
                quizzes++;
            }
            tick++;
        }
        assert.equal(hash.digest('hex'),reader.digest,id+' frame data');
        const tail=[...reader.cells];
        reader.frame(0);reader.frame(tick-1);
        assert.deepEqual(reader.cells,tail,id+' seek');
        stats.steps+=tick;stats.samples++;
    }
    assert(quizzes>0,id);stats.questions+=quizzes;stats.lessons++;
}
console.log('Layout and questions',counts,cases);
console.log('All board steps match the Java encoder, max decompressed lesson bytes',max,stats);
assert.deepEqual(stats,{lessons:2470,samples:12921,steps:940142,questions:322610,lanes:2367292,cells:20980124,grids:290114,squares:25068325,networks:276381,vertices:24490573,edges:23609547});
