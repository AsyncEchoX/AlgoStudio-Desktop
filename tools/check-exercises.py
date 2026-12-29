"""Optional release test on Windows. Run only on an exercise archive you built and trust."""
import argparse
import atexit
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import time
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description="Build each ACM entry from the unmodified exercise ZIP and check each case.")
parser.add_argument("--zip", type=Path, default=ROOT / "dist/AlgoStudio-Exercises.zip")
parser.add_argument("--cpp", type=Path, default=ROOT / "dist/AlgoStudio/cpp")
parser.add_argument("--jdk", type=Path, default=Path(os.environ.get("JAVA_HOME", ".")))
parser.add_argument("--jobs", type=int, default=2)
parser.add_argument("--all-files", action="store_true",
                    help="Independently compile the Solution and template files too, without injecting an ACM adapter.")
parser.add_argument("--reuse", type=Path,
                    help="Use a trusted --all-files checkpoint for matching sources and samples only.")
parser.add_argument("--lesson-ids", type=Path,
                    help="Verify the selected lessons only, one unique id per line.")
parser.add_argument("--work", type=Path, default=ROOT / "build")
parser.add_argument("--report", type=Path, default=ROOT / "build/reports/exercise-check.tsv")
args = parser.parse_args()
if args.reuse and not args.all_files:
    parser.error("--reuse requires --all-files")
jdk, cpp = args.jdk.resolve(), args.cpp.resolve()
if os.name == "nt" and not str(cpp).isascii():
    import _winapi
    temp_base = Path(tempfile.gettempdir())
    if not str(temp_base).isascii():
        temp_base = Path(os.environ["SystemRoot"]) / "Temp"
    holder = Path(tempfile.mkdtemp(prefix="algostudio-check-", dir=temp_base))
    alias = holder / "cpp"
    def unlink_alias():
        # Never recurse through a junction.
        if alias.exists() and alias.samefile(cpp_original):
            alias.rmdir()
        holder.rmdir()
    cpp_original = cpp
    atexit.register(unlink_alias)
    _winapi.CreateJunction(str(cpp), str(alias))
    if not alias.samefile(cpp):
        raise RuntimeError("Unexpected temporary compiler path")
    cpp = alias
bins = [jdk / "bin/javac.exe", jdk / "bin/java.exe", cpp / "bin/g++.exe", cpp / "bin/python.exe"]
for program in bins:
    if not program.is_file():
        raise FileNotFoundError(program)
env = {k: os.environ[k] for k in ("SystemRoot", "WINDIR", "TEMP", "TMP", "COMSPEC", "PATHEXT") if k in os.environ}
env["PATH"] = os.pathsep.join(str(p) for p in [cpp / "bin", jdk / "bin", Path(env["SystemRoot"]) / "System32"])
args.work.mkdir(parents=True, exist_ok=True)
target = Path(tempfile.mkdtemp(dir=args.work.resolve(), prefix="独立编译 练习包 ")).resolve()
print("Workspace", target, flush=True)
with ZipFile(args.zip) as z:
    if z.testzip() or len(z.namelist()) != len(set(z.namelist())):
        raise ValueError("Failed ZIP integrity check")
    for child in z.namelist():
        if not child.startswith("AlgoStudio-Exercises/") or not (target / child).resolve().is_relative_to(target):
            raise ValueError("Unsafe ZIP path")
    z.extractall(target)

def run(cmd, cwd, data=b"", timeout=70):
    r = subprocess.run(cmd, cwd=cwd, input=data, capture_output=True, timeout=timeout, env=env,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    if r.returncode:
        raise RuntimeError(f"{Path(cmd[0]).name}: {r.returncode}\n{r.stderr.decode('utf-8','replace')[:800]}")
    return r.stdout.decode("utf-8").replace("\r\n", "\n").rstrip("\n")

def check(folder):
    j = folder / "java/acm"
    c = folder / "cpp/acm"
    py = [bins[3], "-I", "-B", "-S", "-X", "utf8"]
    for lang, ext in (("java","java"), ("cpp","cpp"), ("python","py")):
        for form in ("solution","template"):
            assert (folder / lang / form / ("Solution."+ext)).stat().st_size > 50
    javac = [bins[0], "-proc:none", "-J-Xmx192m", "-J-XX:ActiveProcessorCount=2", "-encoding", "UTF-8", "--release", "21"]
    gxx = [bins[2], "-std=c++20", "-no-canonical-prefixes", "-finput-charset=UTF-8", "-fexec-charset=UTF-8", "-fmax-errors=4",
           "-idirafter", cpp / "include", "-L"+str(cpp / "lib")]
    if args.all_files:
        for form in ("solution","template"):
            try:
                run(javac+["Solution.java"], folder / "java" / form)
                run(gxx+["-c", "Solution.cpp", "-o", "Solution.o"], folder / "cpp" / form)
                run(py+["Solution.py"], folder / "python" / form)
            except Exception as error:
                raise RuntimeError(f"{form} standalone build: {error}") from error
    run(javac+["Main.java"], j)
    run(gxx+["main.cpp", "-o", "demo.exe"], c)
    samples = sorted((folder / "cases").glob("*.in"))
    assert len(samples) >= 3
    for item in samples:
        data = item.read_bytes()
        expected = item.with_suffix(".out").read_text("utf8").rstrip("\n")
        java = run([bins[1], "-Xmx96m", "-XX:ActiveProcessorCount=2", "-Dstdout.encoding=UTF-8", "-cp", ".", "Main"], j, data, 15)
        native = run([c / "demo.exe"], c, data, 15)
        python = run(py+["main.py"], folder / "python/acm", data, 15)
        if java != expected or native != expected or python != expected:
            raise ValueError(f"{item.name}: {expected[:120]!r}, Java {java[:120]!r}, C++ {native[:120]!r}, Python {python[:120]!r}")
    return len(samples)

start = time.monotonic()
courses = sorted(p for p in (target / "AlgoStudio-Exercises").iterdir() if p.is_dir())
if args.lesson_ids:
    requested = args.lesson_ids.read_text("utf-8-sig").splitlines()
    ids = set(requested)
    if not requested or len(requested) != len(ids) or not ids <= {p.name for p in courses}:
        raise ValueError("Expected a nonempty list of unique lesson IDs present in this ZIP")
    courses = [p for p in courses if p.name in ids]
    print("Selected", len(courses), "lessons from", args.lesson_ids, flush=True)
if not courses:
    raise ValueError("No lessons found")
# Only reuse a completed course when all nine programs and all examples match.
# Never treat notes, the ZIP timestamp or a lesson ID alone as evidence.
rows, failed = [], []
if args.reuse:
    with args.reuse.open(encoding="utf-8-sig", newline="") as f:
        checkpoint = list(csv.DictReader(f, delimiter="\t"))
    prior = {item["lesson"]: item for item in checkpoint}
    if not prior or len(prior) != len(checkpoint):
        raise ValueError("Expected a nonempty checkpoint with unique lesson IDs")
    pending = []
    for folder in courses:
        record = prior.get(folder.name)
        if record is None:
            pending.append(folder)
            continue
        files = {p.relative_to(folder).as_posix(): p for d in ("cpp", "java", "python", "cases")
                 for p in (folder / d).rglob("*") if p.is_file()}
        digest = hashlib.sha256()
        for name, path in sorted(files.items()):
            digest.update(name.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
        count = sum(name.endswith(".in") for name in files)
        if (digest.hexdigest() != record["files_sha256"] or count < 3
                or len(files) != 9 + 2 * count or str(count) != record["cases"]):
            pending.append(folder)
        else:
            rows.append((folder.name, count) + ("PASS",) * 9)
    print("Reused", len(rows), "unchanged courses from checkpoint. To run:", len(pending), flush=True)
    courses = pending
with ThreadPoolExecutor(max_workers=min(6,max(1,args.jobs))) as pool:
    jobs = {pool.submit(check, path):path.name for path in courses}
    for number, job in enumerate(as_completed(jobs), 1):
        name = jobs[job]
        try:
            rows.append((name,job.result(),"PASS","PASS","PASS") + (("PASS",)*6 if args.all_files else ()))
        except Exception as e:
            failed.append(name)
            print("FAILED",name,str(e),flush=True)
        if number % 8 == 0 or number == len(jobs):
            print(f"Checked {number} / {len(jobs)}, errors {len(failed)}, {time.monotonic()-start:.1f}s",flush=True)
if failed:
    raise SystemExit(f"Failed courses: {failed}")
args.report.parent.mkdir(parents=True,exist_ok=True)
with args.report.open("w",encoding="utf8",newline="") as report:
    out=csv.writer(report,delimiter="\t",lineterminator="\n")
    out.writerow(("lesson","cases","java21","cpp20","python314") + (("java_solution","java_template","cpp_solution","cpp_template","python_solution","python_template") if args.all_files else ()))
    out.writerows(sorted(rows))
print("Verified",len(rows),"courses,",sum(r[1] for r in rows),"test cases per language")
if args.all_files:
    print("Verified standalone submissions and templates:", 6*len(rows))
print("ZIP SHA-256",hashlib.sha256(args.zip.read_bytes()).hexdigest())
