# Git and GitHub for Beginners (With Animations)
Video: https://youtu.be/hcAgDbCXGKE · Channel: [@ExplainedByKamran](https://www.youtube.com/@ExplainedByKamran)

## Cheat sheet
| Command | What it does |
|---|---|
| `git --version` | Check Git is installed (free download: [git-scm.com](https://git-scm.com)) |
| `git config --global user.name "Your Name"` | Set the name attached to your commits (once per computer) |
| `git config --global user.email "you@example.com"` | Set the email attached to your commits |
| `git init` | Start tracking the current folder |
| `git status --short` | See new (`??`) and changed (`M`) files |
| `git add <file>` / `git add .` | Choose what goes into the next save point |
| `git commit -m "message"` | Save a snapshot (a commit) with a message |
| `git log --oneline` | List save points, newest first |
| `git switch -c <branch>` | Create a branch and move to it |
| `git switch main` | Go back to main |
| `git merge <branch>` | Bring a branch's commits into the current branch |
| `git remote add origin <url>` | Connect your folder to an empty GitHub repository |
| `git push -u origin main` | Upload your commits (first time) |
| `git pull` / `git push` | Get others' changes / send yours |

## Try the exact demo from the video
Run [`demo.sh`](demo.sh) in Git Bash (Windows), macOS or Linux. It creates `my-website/` with the same three commits and fixed dates, so you get the same commit IDs as on screen (`19498bd`, `3225841`, `0274ac9`).
