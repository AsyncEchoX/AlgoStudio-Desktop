"""Optional Windows verification for trusted AlgoStudio lesson exports.
Compare teaching line groups with JDI, DWARF or CPython execution and return stops.
Uses separate packages for javac and private namespaces for GCC.
"""
import argparse, atexit, csv, os, re, shutil, subprocess, sys, tempfile, zipfile
from itertools import groupby
from collections import defaultdict
from pathlib import Path
from hashlib import sha256

here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("--app",type=Path,default=here.parents[1]/"dist/AlgoStudio")
parser.add_argument("--zip",type=Path,default=here.parents[1]/"dist/AlgoStudio-Exercises.zip")
parser.add_argument("--work",type=Path,default=here.parents[1]/"build")
parser.add_argument("--index",type=Path,help="Optional index produced by FrameIndex from the same version")
parser.add_argument("--batch",type=int,default=21)
parser.add_argument("--debug-timeout",type=int,default=10800,
                    help="Maximum seconds for JDI or GDB per batch, including large recursive inputs")
parser.add_argument("--language",choices=["cpp","java","python"],default="cpp")
parser.add_argument("--only",help="Comma-separated lesson IDs")
args=parser.parse_args()
app=args.app.resolve()
home=app/'cpp'
java=app/'runtime/bin/java.exe'
args.work.mkdir(parents=True,exist_ok=True)
root=Path(tempfile.mkdtemp(prefix="native-lines-",dir=args.work.resolve()))
print("Reports",root,flush=True)
if args.debug_timeout <= 0:
    raise ValueError("Choose a positive timeout in seconds")
if not 1 <= args.batch <= 60:
    raise ValueError("Choose a batch size between 1 and 60")
def alias_for(path):
    if str(path).isascii(): return path
    import _winapi
    base=Path(tempfile.gettempdir())
    if not str(base).isascii(): base=Path(os.environ["SystemRoot"])/"Temp"
    holder=Path(tempfile.mkdtemp(prefix="algostudio-lines-",dir=base))
    link=holder/"files"
    def clear():
        # Delete only the junction and its empty, dedicated parent.
        if link.exists() and link.samefile(path): link.rmdir()
        holder.rmdir()
    atexit.register(clear)
    _winapi.CreateJunction(str(path),str(link))
    if not link.samefile(path):raise ValueError("Compiler alias verification failed")
    return link
home=alias_for(home)
root=alias_for(root)
win=os.environ.get("SystemRoot",r"C:\Windows")
def invoke(cmd,cwd,budget=240):
    env=dict(SystemRoot=win,WINDIR=win,TEMP=str(cwd),TMP=str(cwd),HOME=str(cwd),
             PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',LC_ALL='C.UTF-8',LANG='C.UTF-8',
             PATH=os.pathsep.join([str(home/'bin'),str(Path(win)/'System32'),win]))
    p=subprocess.run(cmd,cwd=cwd,env=env,capture_output=True,timeout=budget,creationflags=subprocess.CREATE_NO_WINDOW)
    if p.returncode:
        raise RuntimeError(f"{Path(cmd[0]).name} exited with {p.returncode}: "+p.stderr.decode('utf8','replace')[-1500:])
index=root/'expected.tsv'
if args.index:
    shutil.copyfile(args.index,index)
else:
    jars=os.pathsep.join(str(f) for f in (app/'app').glob('*.jar'))
    invoke([java,'-m','jdk.compiler/com.sun.tools.javac.Main','-encoding','UTF-8','-cp',jars,'-d',root,here/'FrameIndex.java'],root)
    subset=[args.only] if args.only else []
    invoke([java,'-Xmx768m','-XX:ActiveProcessorCount=3','-Dalgostudio.cpp.home='+str(home),'-Dalgostudio.cpp.runner='+str(home/'algostudio-lessons.exe'),'-cp',str(root)+os.pathsep+jars,'FrameIndex',index,*subset],root,5400)
frames=defaultdict(list)
cases=defaultdict(list)
for line in index.read_text('utf8').splitlines():
    name,case,step,op,j,cpp,py=line.split('\t')
    if not re.fullmatch('[a-z0-9-]+',name): raise ValueError('invalid lesson name')
    k=name,int(case)
    if int(step)==1: cases[name].append(k)
    frames[k].append((int(cpp),op,int(step),int(j),int(py)))
ids=args.only.split(',') if args.only else list(cases)
if not ids or not set(ids).issubset(cases): raise ValueError("Unknown lesson")
def java_batch(z,d,ids):
    d.mkdir()
    shutil.copyfile(here/'JavaLines.java',d/'JavaLines.java')
    files=['JavaLines.java']
    samples=[]
    entries=[]
    for i,name in enumerate(ids):
        base=f'AlgoStudio-Exercises/{name}'
        b=z.read(base+'/java/acm/Main.java')
        if not b.startswith(z.read(base+'/java/solution/Solution.java').rstrip()): raise ValueError(name)
        # Use a unique package to avoid name clashes. Do not add a newline to the lesson.
        pkg=f'courses.u{i}'
        folder=d/f'u{i}'
        folder.mkdir()
        (folder/'Main.java').write_bytes(('package '+pkg+'; ').encode('ascii')+b)
        files.append(f'u{i}/Main.java')
        for k in cases[name]:
            samples.append(f'{name}\t{k[1]}\t{pkg}')
            for suffix in ['in','out']:
                (d/f'{name}-{k[1]}.{suffix}').write_bytes(z.read(base+f'/cases/{k[1]:02d}.{suffix}'))
            entries.extend(f'{name}\t{k[1]}\t{step}\t{op}\t{j}\t{cpp}' for cpp,op,step,j,py in frames[k])
    for f,content in [('expected.tsv',entries),('cases.tsv',samples),('sources.txt',files)]:
        (d/f).write_text('\n'.join(content)+'\n',encoding='utf8')
    invoke([java,'-m','jdk.compiler/com.sun.tools.javac.Main','-g','-encoding','UTF-8',
            '--add-modules','jdk.jdi','-d','.','@sources.txt'],d)
    invoke([java,'--add-modules=jdk.jdi','-cp','.','JavaLines'],d,args.debug_timeout)
    return read_native(d)

def cpp_batch(z,d,ids):
    d.mkdir()
    shutil.copyfile(here/'lines.gdb',d/'lines.gdb')
    run=['#include <bits/stdc++.h>','using namespace std;', 'volatile int auditCase = 0;',
         '__attribute__((noinline)) void beginAuditCase() { asm volatile("" ::: "memory"); }']
    main=['int main(){','    ofstream output("answers.txt",ios::binary);']
    rows=[]
    answers=[]
    for i,name in enumerate(ids):
        base=f'AlgoStudio-Exercises/{name}'
        b=z.read(base+'/cpp/acm/main.cpp')
        if not b.startswith(z.read(base+'/cpp/solution/Solution.cpp').rstrip()): raise ValueError(name)
        (d/(name+'.cpp')).write_bytes(b)
        space=f'study_{i}'
        run.extend([f'namespace {space} {{',f'#include "{name}.cpp"','}'])
        for k in cases[name]:
            sample=f'{k[1]:02d}'
            (d/f'{name}-{sample}.txt').write_bytes(z.read(base+'/cases/'+sample+'.in'))
            answers.append(z.read(base+'/cases/'+sample+'.out').decode('utf8').rstrip('\r\n'))
            main.extend(['    {',f'        auditCase={k[1]}; beginAuditCase();',
                         f'        ifstream sample("{name}-{sample}.txt");',f'        {space}::In in(sample);',
                         f'        {space}::Solution s;',f'        output << {space}::render({space}::solve(in,s)) << "\\n";','    }'])
            rows.extend(f'{name}\t{k[1]}\t{step}\t{op}\t{j}\t{cpp}' for cpp,op,step,j,py in frames[k])
    main.append('return 0; }')
    (d/'main.cpp').write_text('\n'.join(run+main)+'\n',encoding='utf8')
    (d/'expected.tsv').write_text('\n'.join(rows)+'\n',encoding='utf8')
    invoke([home/'bin/g++.exe','-std=c++20','-no-canonical-prefixes','-idirafter',home/'include','-L'+str(home/'lib'),
            '-finput-charset=UTF-8','-fexec-charset=UTF-8','-O0','-g','-gdwarf-4','-fno-omit-frame-pointer','-fno-inline','-gstatement-frontiers',
            '-fmax-errors=5','main.cpp','-o','audit.exe'],d)
    invoke([home/'bin/gdb.exe','--nx','--quiet','--batch','--data-directory='+str(home/'share/gdb').replace('\\','/'),
            '-x','lines.gdb','audit.exe'],d,args.debug_timeout)
    if (d/'answers.txt').read_bytes()!=('\n'.join(answers)+'\n').encode('utf8'):
        raise ValueError("Output mismatch in "+d.name)
    return read_native(d)

def python_batch(z,d,ids):
    d.mkdir()
    manifest=[]
    for name in ids:
        base=f'AlgoStudio-Exercises/{name}'
        program=z.read(base+'/python/acm/main.py')
        listing=z.read(base+'/python/solution/Solution.py').rstrip()
        if not program.startswith(listing+b'\n'):raise ValueError(name)
        (d/(name+'.py')).write_bytes(program)
        for k in cases[name]:
            manifest.append(f'{name}\t{k[1]}\t{len(listing.splitlines())}')
            for suffix in ('in','out'):
                (d/f'{name}-{k[1]}.{suffix}').write_bytes(z.read(base+f'/cases/{k[1]:02d}.{suffix}'))
    (d/'cases.tsv').write_text('\n'.join(manifest)+'\n', encoding='utf8')
    invoke([home/'bin/python.exe','-I','-B','-S','-X','utf8',here/'python-lines.py'],d,180)
    return read_native(d)

def read_native(d):
    actual=defaultdict(list)
    for line in (d/'native.tsv').read_text('utf8').splitlines():
        name,case,n,kind=line.split('\t')
        k=name,int(case)
        if k not in frames: raise ValueError('Unknown sample '+line)
        actual[k].append(int(n))
    return actual

def large_alignment(a,b):
    """Reconstruct one optimal alignment without a len(a) by len(b) matrix.

    An input such as the 9-queen search can visit hundreds of thousands of
    instructions. Keep one LCS row in a bitset (its adjacent differences are
    0 or 1) and split the longer trace using Hirschberg's algorithm.
    """
    def lengths(steps,observed):
        masks={}
        for i,x in enumerate(steps):
            masks[x]=masks.get(x,0)|(1<<i)
        bits=0
        for x in observed:
            matches=masks.get(x,0)|bits
            bits=matches & ~(matches - ((bits<<1)|1))
        raw=bits.to_bytes((len(steps)+7)//8,'little')
        row=[0]
        for i in range(len(steps)):
            row.append(row[-1]+((raw[i//8]>>(i%8))&1))
        return row
    def split(start,stop,lo,hi):
        if start==stop:return []
        if lo==hi:return list(range(start,stop))
        if stop-start==1:
            return [] if a[start] in b[lo:hi] else [start]
        if hi-lo==1:
            at=next((k for k in range(start,stop) if a[k]==b[lo]),None)
            return [k for k in range(start,stop) if k!=at]
        mid=(lo+hi)//2
        part=a[start:stop]
        left=lengths(part,b[lo:mid])
        right=lengths(part[::-1],reversed(b[mid:hi]))
        offset=max(range(len(part)+1),key=lambda j:left[j]+right[len(part)-j])
        del left,right,part
        return split(start,start+offset,lo,mid)+split(start+offset,stop,mid,hi)
    return split(0,len(a),0,len(b))

def align(a,b):
    # Exact ordered subsequence is the passing condition. Count exceptions for diagnosis.
    n=len(a);m=len(b); i=0
    for x in b:
        if i<n and x==a[i]:i+=1
    if i==n:return []
    if n*m > 500_000:
        return large_alignment(a,b)
    dp=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1):
            dp[i][j]=1+dp[i+1][j+1] if a[i]==b[j] else max(dp[i+1][j],dp[i][j+1])
    i=j=0;miss=[]
    while i<n and j<m:
        if a[i]==b[j]:i+=1;j+=1
        elif dp[i+1][j]>dp[i][j+1]:miss.append(i);i+=1
        else:j+=1
    return miss+list(range(i,n))

batch,field,hits={'java':(java_batch,3,'jdi_hits'), 'cpp':(cpp_batch,0,'gdb_hits'),
                  'python':(python_batch,4,'cpython_hits')}[args.language]
columns=['lesson','sample','events','highlighted_lines','observed_lines','line_groups','ordered_matches',hits,'exceptions']
totals=[]
failed=set()
with zipfile.ZipFile(args.zip) as z, (root/'results.tsv').open("w",encoding="utf8",newline="") as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n');writer.writerow(columns)
    for start in range(0,len(ids),args.batch):
        group=ids[start:start+args.batch]
        d=root/f'batch-{start:03d}'
        native=batch(z,d,group)
        for name in group:
            for k in cases[name]:
                rows=frames[k]
                linked=[(n,list(t)) for n,t in groupby(rows,key=lambda v:v[field])]
                a=[n for n,t in linked]
                b=native[k]
                miss=align(a,b)
                diag=' '.join(f"L{a[i]}@{linked[i][1][0][2]}" for i in miss)
                if miss:failed.add(name)
                here_row=(len(rows),len(set(a)),len(set(a)&set(b)),len(a),len(a)-len(miss),len(b))
                totals.append(here_row)
                writer.writerow([*k,*here_row,diag])
        f.flush()
        print('Processed',start+len(group),'/',len(ids),'samples',len(totals),'lessons to inspect',len(failed),flush=True)
print('Totals',*[sum(t) for t in zip(*totals)])
print('ZIP SHA-256',sha256(args.zip.read_bytes()).hexdigest())
if failed:
    print('Inspect',', '.join(sorted(failed)))
    sys.exit(2)
