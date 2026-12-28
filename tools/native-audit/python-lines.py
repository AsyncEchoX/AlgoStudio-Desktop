"""Record executed source locations, independent of any lesson line mapping or expected trace."""
from contextlib import redirect_stdout
from pathlib import Path
import io
import sys


def run_case(name, sample, last_line, program, report):
    filename = name + '.py'
    events = []

    def observe(frame, kind):
        line = frame.f_lineno
        if (frame.f_code.co_filename == filename and frame.f_code.co_name != '<module>'
                and line and 1 <= line <= last_line and (not events or events[-1][0] != line)):
            events.append((line, kind))

    def trace(frame, event, arg):
        if frame.f_code.co_filename != filename:
            return None
        if event == 'call' and frame.f_code.co_firstlineno <= last_line:
            frame.f_trace_opcodes = True
        if event in ('call', 'line', 'opcode', 'return'):
            observe(frame, event)
            # Returning to the same expression need not trigger a fresh LINE callback.
            if event == 'return' and frame.f_back:
                observe(frame.f_back, 'caller')
        return trace

    data = Path(f'{name}-{sample}.in').read_text('utf8')
    expected = Path(f'{name}-{sample}.out').read_text('utf8').removesuffix('\n')
    old_input = sys.stdin
    sys.stdin = io.StringIO(data)
    try:
        with redirect_stdout(io.StringIO()) as output:
            sys.settrace(trace)
            try:
                exec(program, {'__name__': '__main__'})
            finally:
                sys.settrace(None)
    finally:
        sys.stdin = old_input
    if output.getvalue().removesuffix('\n') != expected:
        raise ValueError(f'Wrong answer from {name} case {sample}')
    for line, kind in events:
        report.write(f'{name}\t{sample}\t{line}\t{kind}\n')


with open('native.tsv', 'w', encoding='utf8', newline='\n') as report:
    programs = {}
    for row in Path('cases.tsv').read_text('utf8').splitlines():
        name, sample, last = row.split('\t')
        if name not in programs:
            source = Path(name + '.py')
            programs[name] = compile(source.read_bytes(), source.name, 'exec')
        run_case(name, sample, int(last), programs[name], report)
