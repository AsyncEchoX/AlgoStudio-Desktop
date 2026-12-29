'use strict';
// The same decoder is used for the page and for the independently hashed frame tests.
class BoardReader {
    constructor(raw,stride=128){
        [this.words,this.tape,this.digest]=raw;
        this.stride=stride;this.current=-1;this.cells=[];
        this.quizzes=[];
        for(const [i,record] of this.tape.entries())if(record[2])this.quizzes.push(i);
    }
    question(index){
        const refs=this.tape[index]?.[2];
        if(!refs)return null;
        const [prompt,answer,reason]=refs.map(i=>this.words[i]);return {prompt,answer,reason};
    }
    apply(patch,previous){
        const data=[];
        for(let i=0;i<patch.length;){
            let take=patch[i++];
            if(take<0){
                if(i-take>patch.length)throw Error('数据段不完整');
                for(;take<0;take++)data.push(patch[i++]);
            }else{
                const start=data.length+patch[i++];
                if(!take||start<0||start+take>previous.length)throw Error('图形位置错误');
                for(let j=0;j<take;j++)data.push(previous[start+j]);
            }
        }
        return data;
    }
    unpack(step){
        if(!Number.isInteger(step)||step<0||step>=this.tape.length)throw RangeError('步号无效');
        const origin=step-step%this.stride;
        if(this.current<origin||this.current>step){this.current=origin-1;this.cells=[]}
        while(this.current<step)this.cells=this.apply(this.tape[++this.current][0],this.cells);
        return this.cells;
    }
    frame(step){
        const raw=this.unpack(step);
        let i=0;
        const read=()=>raw[i++];
        const word=()=>{
            const value=this.words[read()];if(typeof value!=='string')throw Error('变量值缺失');return value;
        };
        const items=make=>{
            const result=[],count=read();
            if(count<0||count>raw.length)throw Error('元素数量错误');
            for(let j=0;j<count;j++)result.push(make());
            return result;
        };
        const pointers=()=>items(()=>[word(),read()]);
        const lanes=items(()=>({name:word(),kind:read(),values:items(word),pointers:pointers(),lo:read(),hi:read(),
            active:items(read),done:items(read),deps:items(read),a:read(),b:read()}));
        const grids=items(()=>({name:word(),rows:read(),cols:read(),values:items(word),current:read(),deps:items(read),path:items(read)}));
        const networks=items(()=>({name:word(),shape:read(),nodes:items(()=>({id:read(),text:word(),mark:read()})),
            edges:items(()=>({from:read(),to:read(),text:word(),directed:read()===1,mark:read()})),pointers:pointers()}));
        if(i!==raw.length)throw Error('图形帧解析失败');
        return {lanes,grids,networks,explanation:this.words[this.tape[step][1]]};
    }
}
if(typeof module!=='undefined'&&module.exports)module.exports={BoardReader};
