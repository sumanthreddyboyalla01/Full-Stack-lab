import os,re,shlex,subprocess,shutil,zipfile,json
from pathlib import Path
import tempfile
ROOT=Path(tempfile.mkdtemp(prefix="week4-practice-")); HOME=ROOT/'work/labhome'
if HOME.exists():shutil.rmtree(HOME)
HOME.mkdir(parents=True)
BASE=HOME/'Desktop/fullstack/week4';BASE.mkdir(parents=True)
OUT=ROOT/'work/panels';OUT.mkdir(exist_ok=True)
ENV=os.environ.copy();ENV.update(HOME=str(HOME),GIT_CONFIG_GLOBAL=str(HOME/'.gitconfig'),GIT_CONFIG_NOSYSTEM='1',GIT_PAGER='cat',PAGER='cat',GIT_CONFIG_COUNT='1',GIT_CONFIG_KEY_0='color.ui',GIT_CONFIG_VALUE_0='always',GIT_EDITOR='true',LC_ALL='C.UTF-8',TZ='Asia/Kolkata',TERM='xterm-256color')
def raw(cmd,cwd=BASE):return subprocess.run(['bash','-c',cmd],cwd=cwd,env=ENV,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace')
raw('git config --global user.name "Boyalla Sumanth Reddy"; git config --global user.email "sumanthreddyboyalla01@gmail.com"; git config --global init.defaultBranch master')
repo=BASE/'my_first_repo';repo.mkdir();cwd=repo
groups={};checks=[];ESC='\x1b['
def col(t,c):return ESC+str(c)+'m'+t+ESC+'0m'
def disp(p):
 try:return '~/'+str(p.relative_to(HOME))
 except ValueError:return str(p)
def prompt():
 b=raw('git symbolic-ref --short HEAD 2>/dev/null',cwd); branch=b.stdout.strip() if b.returncode==0 else ''
 return col('cse lab@lab 3-10',32)+' '+col('BASH',35)+' '+col(disp(cwd),33)+((' '+col('('+branch+')',36)) if branch else '')+'\n'
def run(cmd):
 global cwd
 if cmd.startswith('cd ') and '\n' not in cmd and ';' not in cmd and '&&' not in cmd:
  arg=shlex.split(cmd)[1];p=Path(arg.replace('~',str(HOME),1) if arg.startswith('~') else arg)
  p=(cwd/p).resolve() if not p.is_absolute() else p.resolve()
  if p.is_dir():cwd=p;return '',0
  return 'bash: cd: '+arg+': No such file or directory\n',1
 r=raw(cmd,cwd);checks.append((cmd,r.returncode,r.stdout));return r.stdout,r.returncode
def g(n,*commands):
 s='';start=disp(cwd)
 for arg in commands:
  for cmd in arg.split('§'):
   s+=prompt()+'$ '+cmd+'\n'
   out,rc=run(cmd);s+=out+('' if not out or out.endswith('\n') else '\n')+'\n'
 s+=prompt()+'$ ';groups[n]=(start,s)
def at(p):
 global cwd
 cwd=Path(p)
def hidden(c):
 o,r=run(c)
 if r:raise Exception((c,o))
def wr(name,content):return "cat > "+shlex.quote(name)+" <<'EOF'\n"+content.rstrip('\n')+"\nEOF"
# Task 1
g(2,'git config --global --list§git init§ls -a§echo "This is my first Git repository." > README.txt§cat README.txt§git status§git add .§git status')
g(3,'git status§git commit -m "Initial commit: Added README file"§git log§git log --oneline§echo "I am learning Git version control." >> README.txt§cat README.txt§git status§git diff')
g(4,'git add README.txt§git diff --staged§git commit -m "Updated README with learning details"',"echo 'print(\"Hello, Git!\")' > hello.py",'cat hello.py§git add .§git commit -m "Added hello Python program"§git log --oneline§git status')
g(5,'echo "This is an unwanted change." >> README.txt§git status§git diff§git restore README.txt§cat README.txt§git status§echo "Learning how to unstage files." >> README.txt§git add README.txt§git status')
g(6,'git restore --staged README.txt§git status§cat README.txt')
hidden('git add README.txt && git commit -m "Learning how to unstage files" && mkdir -p task1')
# Task 2
g(8,'cd ~/Desktop/fullstack§cd week4§ls -R§cd my_first_repo§pwd§ls§git status§git branch§git branch feature-A')
g(9,'git switch feature-A§echo "This is Feature A" > featureA.txt§git add featureA.txt§git commit -m "Added featureA.txt"§git switch master§ls§echo "Changes made on master branch" >> README.txt§git add README.txt§git commit -m "Updated Week 4 README on master"§git merge feature-A --no-edit§git log --oneline --graph --all')
g(10,'ls§sed -i "1c\\This is the master branch version." README.txt§git add README.txt§git commit -m "Modified Week 4 README on master"§git switch feature-A§sed -i "1c\\This is the feature-A branch version." README.txt§git add README.txt§git commit -m "Modified Week 4 README on feature-A"')
g(11,'git switch master§git merge feature-A§git status§cat README.txt',wr('README.txt','This repository contains both master and feature-A changes.\nI am learning Git version control.\nLearning how to unstage files.\nChanges made on master branch'),'git add README.txt§git commit -m "Resolved merge conflict in Week 4 README"§git status')
g(12,'git branch feature-B§git switch feature-B§echo "This is Feature B" > featureB.txt§git add featureB.txt§git commit -m "Added featureB.txt"§git switch master§git branch -d feature-B§git branch -D feature-B§git branch§git status')
g(13,'git log --oneline --graph --all --decorate§mkdir -p task2§ls')
# Task 3
g(15,'cd ~/Desktop/fullstack/week4/my_first_repo§pwd§ls§git status§git branch§mkdir -p task3§git log --oneline§git log --oneline --graph --all')
g(16,'git log --oneline --graph --all --decorate')
g(17,'git log --stat')
g(18,'echo "This change will be reverted." >> README.txt§cat README.txt§git add README.txt§git commit -m "Added temporary change for revert"§git log --oneline -3§git revert HEAD --no-edit§cat README.txt§git log --oneline -3§git status§git switch -c reset-demo')
g(19,*[x for i in range(1,5) for x in [f'echo "Commit {i}" '+('>' if i==1 else '>>')+' reset_demo.txt','git add reset_demo.txt',f'git commit -m "Reset demo commit {i}"']],'git log --oneline -4§cat reset_demo.txt')
g(20,'git reset --soft HEAD~1§git status§git diff --staged§git log --oneline -4§cat reset_demo.txt§git reset --mixed HEAD~1§git status§git diff§git log --oneline -4§cat reset_demo.txt')
g(21,'git branch --show-current§git reset --hard HEAD~1§git status§git log --oneline -4§cat reset_demo.txt§git switch master§git status')
g(22,'git switch -c cherry-feature§echo "This is a cherry-pick feature." > cherry_feature.txt§git add cherry_feature.txt§git commit -m "Added cherry-pick feature"§git log --oneline -1§echo "This feature should not be cherry-picked." > extra_feature.txt§git add extra_feature.txt§git commit -m "Added extra feature"§git switch master§ls')
cherry=raw('git rev-parse --short cherry-feature~1',cwd).stdout.strip()
g(23,'git switch master§git cherry-pick '+cherry+'§ls§git log --oneline --graph --all --decorate')
g(24,'echo "This is unfinished work for stash demonstration." >> README.txt§git status§git diff§git stash push -m "Week 4 unfinished README changes"§git stash list§git status§cat README.txt')
g(25,'cat README.txt§git switch -c stash-feature§echo "Working on another feature." > stash_feature.txt§git add stash_feature.txt§git commit -m "Added stash feature"§git switch master§git stash pop§cat README.txt')
g(26,'cat README.txt§git status§git stash list§git add README.txt§git commit -m "Completed stash demonstration"')
# Task 4
gitlab=BASE/'github-lab';(gitlab/'remotes').mkdir(parents=True);at(gitlab)
g(28,'mkdir -p remotes§git init --bare -b main remotes/my-github-project.git§git --git-dir=remotes/my-github-project.git symbolic-ref HEAD§ls remotes')
g(29,'cd ~/Desktop/fullstack/week4§mkdir -p github-lab/my_first_repo§cp my_first_repo/README.txt github-lab/my_first_repo/§cp my_first_repo/hello.py github-lab/my_first_repo/§cd ~/Desktop/fullstack/week4/github-lab/my_first_repo§git init -b main§git branch --show-current§git add README.txt hello.py§git commit -m "Initial commit of my GitHub project"§git status§git log --oneline§git remote add origin ../remotes/my-github-project.git§git remote -v§git push -u origin main')
g1=gitlab/'my_first_repo'
g(30,'git branch -vv§git status§cd ~/Desktop/fullstack/week4/github-lab§mkdir cloned_repos§cd cloned_repos§git clone ../remotes/my-github-project.git my-github-project§cd my-github-project§ls§ls -a§git status§git log --oneline§git remote -v§git branch -a')
g2=gitlab/'cloned_repos/my-github-project'
g(31,'cd ~/Desktop/fullstack/week4/github-lab/my_first_repo§echo "Learning Git push and pull operations." >> README.txt§git add README.txt§git commit -m "Updated README for pull demonstration"§git push origin main§cd ~/Desktop/fullstack/week4/github-lab/cloned_repos/my-github-project§cat README.txt§git pull origin main§cat README.txt§git log --oneline§git status')
g(32,'cat README.txt§git log --oneline§git status§cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task4')
# Task 5
at(g1);g(34,'git remote -v§git branch -a§git log --oneline -3')
g(41,'cd ~/Desktop/fullstack/week4/github-lab/my_first_repo§git switch main§git pull origin main§git status§echo "This change is made by User 1." >> README.txt§git add README.txt§git commit -m "User 1 updated README"§git push origin main')
g(48,'cd ~/Desktop/fullstack/week4/github-lab/cloned_repos/my-github-project§git switch main§git status§git pull origin main§git status')
g(49,"echo 'print(\"Changes made by User 2\")' >> hello.py",'git add hello.py§git commit -m "User 2 updated hello.py"§git push origin main')
at(g1);g(42,'cat hello.py§git pull origin main§cat hello.py§git log --oneline -5§git status§git switch -c feature-login-page')
login='''<!DOCTYPE html>
<html>
<head><title>Login Page</title></head>
<body>
<h2>Login Page</h2>
<form>
<label>Username:</label>
<input type="text" name="username">
<label>Password:</label>
<input type="password" name="password">
<button type="submit">Login</button>
</form>
</body>
</html>'''
g(43,'git branch',wr('login.html',login),'git add login.html§git commit -m "Added login page feature"§git push -u origin feature-login-page')
g(35,'git branch -a§git log --oneline main..feature-login-page§git diff --stat main...feature-login-page')
g(36,'git log --oneline main..feature-login-page§git diff main...feature-login-page')
g(37,'grep -n "input" login.html§git diff main...feature-login-page -- login.html')
g(44,'sed -i "s/name=\\"username\\"/name=\\"username\\" required/; s/name=\\"password\\"/name=\\"password\\" required/" login.html§git diff§git add login.html§git commit -m "Added required validation based on review comment"§git push origin feature-login-page§git switch main§git merge --no-ff feature-login-page -m "Merge feature-login-page"§git push origin main')
g(38,'git show --stat HEAD§git log --oneline --graph --all --decorate -7§cat login.html')
g(45,'git switch main§git pull origin main§echo "Welcome to our project." > file.txt§git add file.txt§git commit -m "Added file for merge conflict demonstration"§git push origin main§git switch -c branch-x§echo "Welcome to the project from User 1." > file.txt§git add file.txt§git commit -m "User 1 modified file.txt"§git push -u origin branch-x')
at(g2);g(50,'git switch main§git pull origin main§git switch -c branch-y§echo "Welcome to the project from User 2." > file.txt§git add file.txt§git commit -m "User 2 modified file.txt"§git push -u origin branch-y§git switch main§git merge --no-ff branch-y -m "Merge branch-y"§git push origin main')
at(g1);g(39,'git fetch origin§git switch branch-x§git merge origin/main§git status§cat file.txt')
g(40,'echo "Welcome to the project from User 1 and User 2." > file.txt§git add file.txt§git commit -m "Merge main into branch-x and resolve conflict"§git push origin branch-x§git diff --stat origin/main...branch-x')
g(46,'git switch main§git pull origin main§git merge --no-ff branch-x -m "Merge branch-x"§git push origin main§cat file.txt§git log --oneline --graph --all --decorate')
g(51,'git log --oneline --graph --all --decorate -15§git status')
g(47,'cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task5§ls')
# Task 6
at(g1);g(53,'git switch main',wr('ISSUES.md','# Local practice issue list\n- [ ] #4 Implement user registration\n- [ ] #5 Fix database connection bug\n- [ ] #6 Improve login page design'),'cat ISSUES.md§git add ISSUES.md§git commit -m "Create local practice issue list"')
g(54,wr('PROJECT.md','# Local practice project board\n## To Do\n- #5 Fix database connection bug\n- #6 Improve login page design\n## In Progress\n- #4 Implement user registration\n## Done\n- None'),'cat PROJECT.md§git add PROJECT.md§git commit -m "Track local project status"')
reg='<!DOCTYPE html>\n<html><body><h2>Register</h2><form><input name="username" required><input type="password" required><button>Register</button></form></body></html>'
g(55,'git switch main§git pull origin main',wr('registration.html',reg),'git add registration.html§git commit -m "Implemented registration page. Closes #4"§git push origin main§cd ~/Desktop/fullstack/week4/github-lab§mkdir gitignore-demo§cd gitignore-demo§git init -b main',"echo 'print(\"Hello Git\")' > app.py",'echo "Application log" > app.log§echo "Error log" > error.log§mkdir __pycache__§echo "Temporary cache" > __pycache__/app.pyc')
g(56,'mkdir target§echo "Build artifact" > target/output.class§mkdir node_modules§echo "Temporary dependency" > node_modules/package.js§ls -a§git status --short',wr('.gitignore','*.log\n__pycache__/\ntarget/\nnode_modules/'),'cat .gitignore§git status --short§git status --short --ignored')
g(57,'git check-ignore -v app.log§git add .gitignore app.py§git commit -m "Added source file and gitignore rules"§git status§git ls-files§cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task6§ls')
# Task 7
at(gitlab);g(59,'mkdir -p task7-project§git init --bare -b main remotes/todo-list-manager.git§git --git-dir=remotes/todo-list-manager.git symbolic-ref HEAD§ls remotes')
g(66,'cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task7§cd ~/Desktop/fullstack/week4/github-lab/task7-project§git clone ../remotes/todo-list-manager.git user1§cd user1§git status§git remote -v',wr('main.py','print("To-Do List Manager")\nprint("Welcome!")'),'python3 main.py§git add main.py§git commit -m "Initialized To-Do List Manager application"§git push -u origin main')
u1=gitlab/'task7-project/user1';g(71,'cd ~/Desktop/fullstack/week4/github-lab/task7-project§git clone ../remotes/todo-list-manager.git user2§cd user2§git status§git remote -v§git pull origin main§python3 main.py')
u2=gitlab/'task7-project/user2'
at(u1);add='''def add_task(tasks, name):
    if not name:
        return False
    tasks.append({"name": name, "done": False})
    return True'''
main1='''from add_task import add_task
tasks = []
add_task(tasks, "Study Git")
print("To-Do List Manager")
print(tasks)'''
g(67,'git switch main§git pull origin main§git switch -c feature-add-task§git branch',wr('add_task.py',add),wr('main.py',main1),'python3 main.py')
g(68,'git status§git add add_task.py main.py§git commit -m "Implemented add task feature"§git push -u origin feature-add-task§git fetch origin§git merge origin/main')
at(u2);view='''def view_tasks(tasks):
    for number, task in enumerate(tasks, 1):
        print(f"{number}. {task['name']} - {'Done' if task['done'] else 'Pending'}")'''
main2='''from view_task import view_tasks
tasks = [{"name": "Study Git", "done": False}]
print("To-Do List Manager")
view_tasks(tasks)'''
g(72,'git switch main§git pull origin main§git switch -c feature-view-task§git branch',wr('view_task.py',view),wr('main.py',main2),'python3 main.py')
g(73,'python3 main.py§git status§git add view_task.py main.py§git commit -m "Implemented view tasks feature"§git push -u origin feature-view-task')
g(60,'git fetch origin§git branch -a§git log --oneline --graph --all --decorate')
at(u1);g(61,'git log --oneline main..feature-add-task§git diff main...feature-add-task --stat§git diff main...feature-add-task -- add_task.py')
at(u2);g(62,'git log --oneline main..feature-view-task§git diff main...feature-view-task --stat§git diff main...feature-view-task -- view_task.py')
at(u1);g(63,'git diff main...feature-add-task -- add_task.py§cat add_task.py')
g(69,'git switch feature-add-task§sed -i "/if not name:/i\\    name = name.strip()" add_task.py§git diff§git add add_task.py§git commit -m "Improved task name validation based on review"§git push origin feature-add-task§git switch main§git merge --no-ff feature-add-task -m "Merge feature-add-task"§git push origin main')
g(70,'cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task7§ls')
at(u2);g(74,'git switch feature-view-task§echo "    print(f\\"Total tasks: {len(tasks)}\\")" >> view_task.py§cat view_task.py§git add view_task.py§git commit -m "Added total task count based on review"§git push origin feature-view-task')
g(75,'git fetch origin§git merge origin/main§git status')
g(64,'git status§cat main.py§git diff --name-only --diff-filter=U')
combined='''from add_task import add_task
from view_task import view_tasks
tasks = []
add_task(tasks, "Study Git")
print("To-Do List Manager")
view_tasks(tasks)'''
g(76,'cat main.py',wr('main.py',combined),'python3 main.py')
g(77,'git add main.py§git commit -m "Resolved merge conflict and integrated add and view features"§git push origin feature-view-task§git switch main§git pull origin main§git merge --no-ff feature-view-task -m "Merge feature-view-task"§git push origin main')
g(65,'git show --stat HEAD§git log --oneline --graph --all --decorate -10§git status')
g(78,'git log --oneline --graph --all --decorate§git status§python3 main.py')
# Task 8
at(repo);pre='''#!/bin/sh
echo "Running pre-commit hook..."
if git diff --cached --name-only | grep -qx app.py && git show :app.py | grep -q DEBUG; then
  echo "ERROR: Debug statements detected."
  echo "Remove debug statements before committing."
  exit 1
fi
echo "Pre-commit validation passed."
exit 0'''
g(80,'cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task8§cd ~/Desktop/fullstack/week4/github-lab§mkdir git-hooks-demo§cd git-hooks-demo§git init -b main',"echo 'print(\"Hello World\")' > app.py",'git add app.py§git commit -m "Initialized Git hooks demonstration"§ls -a',wr('.git/hooks/pre-commit',pre),'chmod +x .git/hooks/pre-commit§cat .git/hooks/pre-commit')
msg='''#!/bin/sh
echo "Running commit-msg hook..."
message=$(head -n 1 "$1")
length=${#message}
if [ "$length" -lt 15 ]; then
  echo "ERROR: Commit message is too short."
  echo "Minimum required length: 15 characters."
  echo "Current length: $length characters."
  exit 1
fi
echo "Commit message validation passed."
exit 0'''
g(81,'cat .git/hooks/pre-commit',"echo 'print(\"DEBUG: Testing application\")' >> app.py",'cat app.py§git add app.py§git commit -m "Added application debug statement"',"echo 'print(\"Hello Git Hooks\")' > app.py",'git add app.py§git commit -m "Updated application without debug statements"',wr('.git/hooks/commit-msg',msg))
g(82,'chmod +x .git/hooks/commit-msg§cat .git/hooks/commit-msg',"echo 'print(\"Commit message validation\")' >> app.py",'git add app.py§git commit -m "Fix"')
g(83,'git commit -m "Added commit message validation demonstration"§git log --oneline§git status§printf "%s\\n" "Post-receive concept: run builds, tests and deployment after push." "GitHub equivalent: CI/CD workflows using GitHub Actions."§cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task8')
# Task 9
g(85,'cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task9§cd ~/Desktop/fullstack/week4/github-lab§mkdir rebase-demo§cd rebase-demo§git init -b main§git status§echo "# Rebase Demonstration" > README.md§git add README.md§git commit -m "Initial project setup"§echo "Project version 1.0" > version.txt§git add version.txt§git commit -m "Added project version"§git log --oneline§git switch -c feature-branch§echo "User login feature" > login.txt§git add login.txt§git commit -m "Added login feature"')
g(86,'echo "User registration feature" > registration.txt§git add registration.txt§git commit -m "Added registration feature"§git log --oneline§git switch main§echo "Database configuration" > database.txt§git add database.txt§git commit -m "Added database configuration"§git log --oneline --graph --all --decorate§git switch feature-branch§git rebase main§git log --oneline --graph --all --decorate')
g(87,'git log --oneline --graph --all --decorate§git switch main§git merge --ff-only feature-branch§git log --oneline --graph --all --decorate§git switch -c interactive-feature§echo "Application dashboard" > dashboard.txt§git add dashboard.txt§git commit -m "dashboard"§echo "Dashboard navigation menu" >> dashboard.txt§git add dashboard.txt§git commit -m "small update"')
g(88,'echo "Application documentation" > docs.txt§git add docs.txt§git commit -m "docs"§echo "Application settings" > settings.txt§git add settings.txt§git commit -m "Added settings feature"§echo "Unnecessary temporary content" > temp.txt§git add temp.txt§git commit -m "Temporary testing file"§git log --oneline -5',wr('edit-todo.sh','#!/bin/sh\nsed -i "2s/^pick /fixup /; 5s/^pick /drop /" "$1"'),'chmod +x edit-todo.sh§GIT_SEQUENCE_EDITOR=./edit-todo.sh git rebase -i HEAD~5§git log --oneline -3')
g(89,'ls§cat dashboard.txt§ls temp.txt§rm edit-todo.sh§git switch main§git merge --ff-only interactive-feature§git log --oneline --graph --all --decorate§git status§cd ~/Desktop/fullstack/week4/my_first_repo§mkdir -p task9§ls')
assert set(groups)==set(range(1,90))-{1,7,14,27,33,52,58,79,84}
(ROOT/'work/command_results.json').write_text(json.dumps(checks,indent=2))
print('Commands',len(checks), 'Panels',len(groups),flush=True)
for c in checks:
 if c[1]:print('Nonzero',c[0],c[1],c[2][:130],flush=True)

for n,(title,transcript) in sorted(groups.items()):
    (OUT/f"image{n}.txt").write_text(re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", transcript))
print("Practice output directory:", ROOT)
