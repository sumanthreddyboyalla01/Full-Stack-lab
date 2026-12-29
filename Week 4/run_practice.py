"""Reproduce Week 4 Git exercises in an isolated temporary directory.
No commands write to a live GitHub repository.
"""
import subprocess as sp, tempfile, pathlib, os, shlex, shutil
OUT=pathlib.Path(__file__).resolve().parent
ROOT=pathlib.Path(tempfile.mkdtemp(prefix='week4-practice-'))
os.environ.update(GIT_AUTHOR_NAME='Boyalla Sumanth Reddy',GIT_COMMITTER_NAME='Boyalla Sumanth Reddy',GIT_AUTHOR_EMAIL='sumanthreddyboyalla01@users.noreply.github.com',GIT_COMMITTER_EMAIL='sumanthreddyboyalla01@users.noreply.github.com',GIT_EDITOR='true',GIT_PAGER='cat',LC_ALL='C')
logs={}
task=1
def run(cmd, cwd, expect=0, env=None):
    p=sp.run(cmd,shell=True,cwd=cwd,text=True,stdout=sp.PIPE,stderr=sp.STDOUT,env={**os.environ,**(env or {})})
    rel=str(pathlib.Path(cwd).relative_to(ROOT))
    logs.setdefault(task,[]).append(f'[{rel}] $ {cmd}\n'+p.stdout.rstrip()+f'\n[exit {p.returncode}]')
    if p.returncode!=expect: raise RuntimeError(f'{cmd}: {p.stdout}')
    return p.stdout.strip()
def write(cwd, file, contents):
    path=pathlib.Path(cwd)/file; path.parent.mkdir(parents=True,exist_ok=True); run('printf %s '+shlex.quote(contents)+' > '+shlex.quote(file),cwd)
def init(name):
    d=ROOT/name; d.mkdir(); run('git init -b main',d); return d
def commit(d,msg): run('git add -A && git commit -m '+shlex.quote(msg),d)
def save():
    for n,parts in logs.items():
        d=OUT/f'Task {n}'; d.mkdir(exist_ok=True)
        (d/'terminal.txt').write_text('\n\n'.join(parts)+'\n')
try:
    d=ROOT/'C:'/'oksum'/'full-stack-week4'
    d.mkdir(parents=True)
    run('git --version && git init -b main',d)
    run('git config user.name "Boyalla Sumanth Reddy" && git config user.email "sumanthreddyboyalla01@users.noreply.github.com" && git config user.name',d)
    run("printf 'Week 4 Git practice\\n' > README.txt",d); commit(d,'Initial README')
    run('git log --oneline',d)
    run("printf 'Second line\\n' >> README.txt && git status --short && git diff",d)
    run('git add README.txt && git diff --cached && git commit -m "Update README"',d)
    run("printf 'print(\"Hello, Git!\")\\n' > hello.py",d); commit(d,'Add hello script')
    run("printf 'Discard me\\n' >> README.txt && git restore README.txt && git status --short",d)
    run("printf 'Unstage me\\n' >> README.txt && git add README.txt && git restore --staged README.txt && git status --short && git restore README.txt",d)
    task=2
    run('git switch -c feature-A',d); write(d,'featureA.txt','Feature A\n'); commit(d,'Add feature A')
    run('git switch main',d); write(d,'README.txt','Main edit\n'); commit(d,'Update main README')
    run('git merge feature-A',d)
    run('git switch feature-A',d); write(d,'README.txt','Feature edit\n'); commit(d,'Edit README on feature A')
    run('git switch main',d); write(d,'README.txt','Main conflict edit\n'); commit(d,'Edit README on main')
    run('git merge feature-A',d,1); run('cat README.txt',d); write(d,'README.txt','Resolved README from main and feature A\n'); commit(d,'Resolve README conflict')
    run('git branch -d feature-A && git switch -c feature-B',d); write(d,'discard.txt','Temporary branch\n'); commit(d,'Temporary feature B')
    run('git switch main',d); run('git branch -d feature-B',d,1); run('git branch -D feature-B && git log --oneline --graph --all',d)
    task=3
    run('git log --oneline --graph --decorate --all && git log -1 --stat',d)
    write(d,'revert.txt','Revert this\n'); commit(d,'Add revert example'); run('git revert --no-edit HEAD && git log -2 --oneline',d)
    run('git switch -c reset-demo',d)
    for i in range(1,5): write(d,f'reset{i}.txt',f'Change {i}\n'); commit(d,f'Reset demonstration {i}')
    run('git reset --soft HEAD~1 && git status --short',d)
    run('git reset --mixed HEAD~1 && git status --short',d)
    run('git reset --hard HEAD~1 && git status --short',d)
    run('git clean -f && git switch main && git branch -D reset-demo',d)
    run('git switch -c feature-C',d); write(d,'cherry.txt','Cherry-pick demo\n'); commit(d,'Add cherry example')
    sha=run('git rev-parse --short HEAD',d); run('git switch main && git cherry-pick '+sha,d)
    run("printf 'Stashed line\\n' >> README.txt && git stash push -m 'Practice stash' && git switch feature-C && git switch main && git stash pop && git status --short",d); commit(d,'Apply stashed README')
    task=4
    bare=ROOT/'remote.git'; run('git init --bare --initial-branch=main remote.git',ROOT)
    run('git remote add origin ../../../remote.git && git remote -v && git push -u origin main',d)
    run('git clone remote.git collaborator && ls collaborator',ROOT)
    run('git remote add github https://github.com/sumanthreddyboyalla01/Full-Stack-lab.git && git remote -v',d)
    task=5
    c=ROOT/'collaborator'
    write(d,'user1.txt','Contributor one\n'); commit(d,'Add contributor one'); run('git push origin main',d)
    run('git pull --ff-only origin main',c); write(c,'user2.txt','Contributor two simulation\n'); commit(c,'Add contributor two'); run('git push origin main',c)
    run('git pull --ff-only origin main && git switch -c feature-login-page',d); write(d,'login.html','<form><input name="username" required></form>\n'); commit(d,'Implement login page'); run('git push -u origin feature-login-page',d)
    run('git switch main && git merge --no-ff feature-login-page && git push origin main',d)
    write(d,'file.txt','Base content\n'); commit(d,'Add conflict sample'); run('git push origin main && git switch -c branch-X',d); write(d,'file.txt','Change X\n'); commit(d,'Change X'); run('git push -u origin branch-X',d)
    run('git pull --ff-only origin main && git switch -c branch-Y',c); write(c,'file.txt','Change Y\n'); commit(c,'Change Y'); run('git push -u origin branch-Y && git switch main && git merge --no-ff branch-Y && git push origin main',c)
    run('git fetch origin && git merge origin/main',d,1); write(d,'file.txt','Combined changes X and Y\n'); commit(d,'Resolve collaboration conflict'); run('git push origin branch-X && git switch main && git pull --ff-only origin main && git merge --no-ff branch-X && git push origin main',d)
    task=6
    write(d,'debug.log','debug'); write(d,'__pycache__/demo.pyc','cache'); write(d,'node_modules/pkg/index.js','generated'); write(d,'target/demo.class','generated')
    run('git status --short',d); write(d,'.gitignore','*.log\n__pycache__/\nnode_modules/\ntarget/\n'); run('git status --short && git check-ignore debug.log __pycache__/demo.pyc node_modules/pkg/index.js target/demo.class',d); commit(d,'Add ignore patterns')
    task=7
    write(d,'app.py','def add(a, b):\n    return a + b\n'); commit(d,'Start calculator')
    run('git switch -c feature-multiply',d); write(d,'multiply.py','def multiply(a, b):\n    return a * b\n'); commit(d,'Add multiplication')
    run('git switch main && git switch -c feature-subtract',d); write(d,'subtract.py','def subtract(a, b):\n    return a - b\n'); commit(d,'Add subtraction')
    run('git switch main && git merge --no-ff feature-multiply && git merge --no-ff feature-subtract',d)
    write(d,'app.py','def add(a, b):\n    return a - b\n'); commit(d,'Introduce test bug')
    run("python -B -c 'from app import add; assert add(2,3)==5'",d,1)
    run('git switch -c bugfix-add',d); write(d,'app.py','def add(a, b):\n    return a + b\n'); commit(d,'Fix addition bug'); run('git switch main && git merge --no-ff bugfix-add',d)
    run("python -B -c 'from app import add; from multiply import multiply; from subtract import subtract; assert add(2,3)==5 and multiply(2,3)==6 and subtract(5,3)==2; print(\"3 calculator tests passed\")'",d)
    task=8
    pre='#!/bin/sh\nif git diff --cached --name-only --diff-filter=ACM | grep -q "\\.js$"; then\n  if git diff --cached -- "*.js" | grep -q "^+.*console\\.log"; then\n    echo "Debug statement blocked"; exit 1\n  fi\nfi\n'
    msg='#!/bin/sh\nif [ "$(head -n 1 "$1" | awk \'{print length($0)}\')" -lt 10 ]; then\n  echo "Commit message must be at least 10 characters"; exit 1\nfi\n'
    write(d,'.git/hooks/pre-commit',pre); write(d,'.git/hooks/commit-msg',msg); run('chmod +x .git/hooks/pre-commit .git/hooks/commit-msg',d)
    write(d,'app.js','console.log("debug");\n'); run('git add app.js && git commit -m "Add JavaScript file"',d,1)
    write(d,'app.js','const ready = true;\n'); run('git add app.js && git commit -m "short"',d,1); run('git commit -m "Add clean JavaScript file"',d)
    task=9
    run('git switch -c feature-rebase',d); write(d,'rebase1.txt','One\n'); commit(d,'Add rebase one'); write(d,'rebase2.txt','Two\n'); commit(d,'Add rebase two')
    run('git switch main',d); write(d,'main.txt','Main advances\n'); commit(d,'Advance main'); run('git switch feature-rebase && git log -3 --oneline && git rebase main && git log -3 --oneline',d)
    for i in range(4): write(d,f'wip{i}.txt',f'WIP {i}\n'); commit(d,f'Work in progress {i}')
    editor=ROOT/'sequence.py'
    editor.write_text("""#!/usr/bin/env python3
import sys
p=sys.argv[1]
lines=open(p).readlines()
picks=[l for l in lines if l.startswith('pick ')]
picks[0],picks[1]=picks[1],picks[0]
picks[1]=picks[1].replace('pick ','squash ',1)
picks[2]=picks[2].replace('pick ','reword ',1)
picks[3]=picks[3].replace('pick ','drop ',1)
open(p,'w').writelines(picks)
"""); editor.chmod(0o755)
    msg_editor=ROOT/'message.py'
    msg_editor.write_text("#!/usr/bin/env python3\nimport sys\nfrom pathlib import Path\np=Path(sys.argv[1])\ns=p.read_text()\nif s.startswith('Work in progress 2'): p.write_text(s.replace('Work in progress 2','Add final rebase example',1))\n"); msg_editor.chmod(0o755)
    run('git rebase -i HEAD~4 && git log -6 --oneline',d,env={'GIT_SEQUENCE_EDITOR':str(editor),'GIT_EDITOR':str(msg_editor)})
    run('git switch main && git merge --ff-only feature-rebase && git status --short',d)
    for i,files in {1:['README.txt','hello.py'],2:['featureA.txt'],3:['cherry.txt'],5:['login.html','file.txt'],6:['.gitignore'],7:['app.py','multiply.py','subtract.py'],8:['app.js']}.items():
        target=OUT/f'Task {i}'; target.mkdir(exist_ok=True)
        for f in files: shutil.copyfile(d/f,target/f)
    (OUT/'Task 8'/'pre-commit').write_text(pre); (OUT/'Task 8'/'commit-msg').write_text(msg)
    # Preserve local commits even if an exercise deleted a branch or rewrote history.
    hist = sp.check_output(['git','reflog','--all','--format=%H'], cwd=d, text=True)
    shas = sorted(set(hist.splitlines()))
    for sha in shas:
        sp.run(['git','update-ref',f'refs/tags/practice-evidence/{sha}',sha],cwd=d,check=True)
    bundle=OUT/'practice-history.bundle'
    if bundle.exists(): bundle.unlink()
    sp.run(['git','bundle','create',str(bundle),'--all'],cwd=d,check=True)
    sp.run(['git','bundle','verify',str(bundle)],cwd=d,check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
    (OUT/'practice-commit-hashes.txt').write_text('\n'.join(shas)+'\n')
finally:
    save()
    shutil.rmtree(ROOT)
