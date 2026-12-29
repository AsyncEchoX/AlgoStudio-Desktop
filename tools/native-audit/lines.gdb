set pagination off
set confirm off
set style enabled off
set auto-load off
set auto-solib-add off
set may-call-functions off
set print thread-events off
start
python
import collections, gdb, os
targets=collections.defaultdict(set)
for row in open('expected.tsv', encoding='utf8'):
    name,case,step,op,j,cpp=row.rstrip().split('\t')
    targets[name+'.cpp'].add(int(cpp))
hits=[]
# Small progress file for the two long searches. Never used by the alignment check.
progress=open('progress.tsv','w',encoding='utf8')
def heartbeat():
    _,file,line,kind=hits[-1]
    print(len(hits),file,current,line,kind,sep='\t',file=progress,flush=True)
locations={}
functions=set()
current=0
class CaseStart(gdb.Breakpoint):
    def stop(self):
        global current
        current=int(gdb.parse_and_eval('::auditCase'))
        return False
class Observe(gdb.Breakpoint):
    def __init__(self,pc):
        super().__init__('*'+str(pc),internal=True)
        self.position=pc
    def stop(self):
        if self.position in locations:
            hits.append((current,*locations[self.position],'line'))
            if len(hits)%16384 == 0:
                heartbeat()
        return self.position in functions
def anchor(frame):
    if frame:
        here=frame.find_sal()
        if here.symtab:
            file=os.path.basename(here.symtab.filename)
            if file in targets and here.line in targets[file]:
                return (file,here.line)
    return None
class ReturnPoint(gdb.FinishBreakpoint):
    def __init__(self,frame):
        super().__init__(frame,internal=True)
        self.caller=anchor(frame.older())
    def stop(self):
        if self.caller:
            hits.append((current,*self.caller,'call_return'))
        resume=anchor(gdb.newest_frame())
        if resume and resume!=self.caller:
            hits.append((current,*resume,'resume'))
        return False
CaseStart('beginAuditCase',internal=True)
for file,wanted in targets.items():
    tab=None
    for first in sorted(wanted):
        try:
            tab=gdb.decode_line(file+':'+str(first))[1][0].symtab
            break
        except gdb.error:
            continue
    if tab is None:raise RuntimeError('No executable anchors for '+file)
    if os.path.basename(tab.filename)!=file:raise RuntimeError('Mismatched source file '+tab.filename)
    for entry in tab.linetable():
        if entry.line in wanted:
            locations.setdefault(entry.pc,(file,entry.line))
            block=gdb.block_for_pc(entry.pc)
            while block and not block.function: block=block.superblock
            if block and block.function: functions.add(block.start)
for pc in set(locations)|functions: Observe(pc)
while gdb.selected_inferior().pid:
    gdb.execute('continue',to_string=True)
    if not gdb.selected_inferior().pid:break
    here=gdb.newest_frame()
    if here.older() is not None and anchor(here.older()):
        ReturnPoint(here)
if hits: heartbeat()
progress.close()
with open('native.tsv','w',encoding='utf8') as out:
    for case,file,line,kind in hits:
        out.write(file[:-4]+'\t'+str(case)+'\t'+str(line)+'\t'+kind+'\n')
end
quit
