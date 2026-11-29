#!/usr/bin/env python3
"""
Build the redesigned 2-Color Minimalist Editorial edition of:
  RTechLab — Git & GitHub Mastery (10-Page Quick Desk Reference)
in English, Hindi, and Gujarati.

Design System:
  - Strict 2-Color Palette on White Paper:
      Primary Ink : #0F172A (Deep Slate)
      Single Accent: #2563EB (Electric Blue)
  - Generous Margins: 15mm left/right, 15mm top, 14mm bottom
  - Clear Typography: 20pt H1, 12pt H2, 10pt body (1.45x leading), 9pt Consolas code
  - One Important Thing Per Page + Clean Vector Flowcharts
"""

from pathlib import Path
import subprocess
import shutil

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "07_SOURCE_FILES"
OUT_DIGITAL = ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "01_CORE_MASTER_EDITION"
OUT_PUBLIC = ROOT / "public" / "downloads"


def make_typst_preamble(lang_code: str, doc_title: str, subtitle_tag: str, page_word: str, of_word: str) -> str:
    font_stack = {
        "en": '("Segoe UI", "Inter")',
        "hi": '("Nirmala UI", "Noto Sans Devanagari", "Segoe UI")',
        "gu": '("Nirmala UI", "Noto Sans Gujarati", "Segoe UI")',
    }[lang_code]

    return f'''#set document(
  title: "{doc_title}",
  author: "Rahul Patel — RTechLab",
)

#let ink = rgb("#0F172A")
#let ink-muted = rgb("#475569")
#let ink-line = rgb("#CBD5E1")
#let surface = rgb("#F8FAFC")
#let blue = rgb("#2563EB")
#let blue-soft = rgb("#EFF6FF")
#let blue-border = rgb("#BFDBFE")

#set page(
  paper: "a4",
  margin: (top: 15mm, bottom: 14mm, left: 15mm, right: 15mm),
  background: context {{
    let p = counter(page).get().first()
    if p > 1 {{
      place(
        center + horizon,
        rotate(
          -32deg,
          align(center)[
            #text(size: 56pt, weight: "bold", fill: rgb(15, 23, 42, 4%), tracking: 0.06em)[RTechLab] \
            #v(-6pt)
            #text(size: 14pt, weight: "semibold", fill: rgb(37, 99, 235, 5%), tracking: 0.14em)[rtechlab.vercel.app/notes · ₹22 Desk Edition]
          ]
        )
      )
    }}
  }},
  header-ascent: 4mm,
  footer-descent: 4mm,
  header: context {{
    let p = counter(page).get().first()
    if p > 1 [
      #set text(size: 8pt, fill: ink-muted, font: {font_stack})
      #grid(
        columns: (1fr, auto),
        align: (left + bottom, right + bottom),
        [#text(weight: "bold", fill: ink)[RTechLab] #text(fill: ink-line)[ · ] #text(fill: ink-muted)[{subtitle_tag}]],
        [#text(fill: blue, weight: "semibold")[rtechlab.vercel.app/notes]]
      )
      #v(3pt)
      #line(length: 100%, stroke: 0.5pt + ink-line)
    ]
  }},
  footer: context {{
    let p = counter(page).get().first()
    if p > 1 [
      #line(length: 100%, stroke: 0.5pt + ink-line)
      #v(3pt)
      #set text(size: 8pt, fill: ink-muted, font: {font_stack})
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [Git & GitHub Mastery · ₹22 Desk Edition],
        [#text(weight: "semibold", fill: ink)[{page_word} #p {of_word} 10]]
      )
    ]
  }}
)

#set text(font: {font_stack}, size: 10pt, fill: ink)
#set par(leading: 0.72em, justify: false)

// --- MINIMAL 2-COLOR EDITORIAL COMPONENTS ---
#let page-head(kicker, title, lead) = {{
  text(size: 8.5pt, weight: "bold", fill: blue, tracking: 0.08em)[#upper(kicker)]
  v(3pt)
  text(size: 20pt, weight: "bold", fill: ink, tracking: -0.02em)[#title]
  v(4pt)
  text(size: 10.5pt, fill: ink-muted)[#lead]
  v(10pt)
  line(length: 100%, stroke: 1pt + ink)
  v(14pt)
}}

#let h2-clean(title) = {{
  v(10pt)
  grid(
    columns: (3pt, 1fr),
    gutter: 8pt,
    align: (left + horizon, left + horizon),
    rect(width: 3pt, height: 13pt, fill: blue, radius: 1pt),
    text(size: 12pt, weight: "bold", fill: ink)[#title]
  )
  v(7pt)
}}

#let cmd(code) = {{
  box(
    fill: blue-soft,
    stroke: 0.4pt + blue-border,
    inset: (x: 4.5pt, y: 1.8pt),
    radius: 2.5pt,
    text(font: "Consolas", size: 8.8pt, fill: blue, weight: "semibold")[#code]
  )
}}

#let code-block(lines) = {{
  box(
    width: 100%,
    fill: surface,
    stroke: (left: 2.5pt + blue, rest: 0.5pt + ink-line),
    radius: 3pt,
    inset: (x: 11pt, y: 9pt),
    text(font: "Consolas", size: 9pt, fill: ink, raw(lines, block: true))
  )
}}

#let note-box(label, body) = {{
  box(
    width: 100%,
    fill: blue-soft,
    stroke: (left: 3pt + blue),
    radius: 2.5pt,
    inset: (x: 11pt, y: 8.5pt),
    [
      #text(size: 9.2pt, weight: "bold", fill: blue)[#label]
      #h(5pt)
      #text(size: 9.5pt, fill: ink)[#body]
    ]
  )
}}

#let clean-table(cols, headers, rows, fsize: 9.2pt, pad-y: 7pt) = {{
  set text(size: fsize)
  table(
    columns: cols,
    inset: (x: 8pt, y: pad-y),
    stroke: (x: none, y: 0.5pt + ink-line),
    fill: (_, y) => if y == 0 {{ surface }} else {{ white }},
    ..headers.map(h => text(fill: ink, weight: "bold", size: fsize)[#h]),
    ..rows.flatten()
  )
}}

#let flow-node(step, title, sub, active: false) = {{
  box(
    width: 100%,
    fill: if active {{ blue-soft }} else {{ white }},
    stroke: if active {{ 1.2pt + blue }} else {{ 0.8pt + ink }},
    radius: 4pt,
    inset: (x: 8pt, y: 8pt),
    align(center)[
      #text(size: 7.5pt, weight: "bold", fill: blue)[#step] \
      #v(2pt)
      #text(size: 9.5pt, weight: "bold", fill: ink)[#title] \
      #v(2pt)
      #text(size: 8pt, fill: ink-muted)[#sub]
    ]
  )
}}

#let flow-arrow(label) = {{
  align(center + horizon)[
    #text(size: 7.5pt, font: "Consolas", weight: "semibold", fill: blue)[#label] \
    #text(size: 13pt, weight: "bold", fill: blue)[→]
  ]
}}
'''


def build_english_body() -> str:
    return r'''
// PAGE 1: COVER
#page(margin: 0mm, header: none, footer: none)[
  #place(top + left)[
    #image("02_BRAND_ASSETS/git_cover.jpg", width: 210mm, height: 297mm, fit: "cover")
  ]
]
#pagebreak()

// PAGE 2: ONE FOCUS — HOW GIT ARCHITECTURE WORKS
#page-head(
  "Page 02 · Core Architecture",
  "How Git Moves Your Code",
  "Every Git command simply moves files between four clean zones. Master this map once, and Git becomes predictable."
)

#h2-clean("The 4-Zone Git Flowchart")
#grid(
  columns: (1fr, 44pt, 1fr, 44pt, 1fr, 44pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("ZONE 1", "Working Dir", "Edit files locally"),
  flow-arrow("git add"),
  flow-node("ZONE 2", "Staging Area", "Next commit draft", active: true),
  flow-arrow("git commit"),
  flow-node("ZONE 3", "Local Repo", "Saved .git history"),
  flow-arrow("git push"),
  flow-node("ZONE 4", "GitHub", "Cloud backup & team", active: true),
)
#v(8pt)
#align(center)[
  #text(size: 8.8pt, fill: ink-muted)[
    Reverse flow: #cmd("git fetch") downloads changes safely · #cmd("git pull") downloads & merges · #cmd("git restore") discards local edits
  ]
]

#v(12pt)
#h2-clean("One-Time Setup (Run Once on a New PC)")
#code-block("git config --global user.name \"Your Name\"
git config --global user.email \"you@example.com\"
git config --global init.defaultBranch main
ssh-keygen -t ed25519 -C \"you@example.com\"")

#v(12pt)
#h2-clean("What Never Goes Into Git (.gitignore)")
#clean-table(
  (1.2fr, 2fr),
  ("Pattern", "Why You Ignore It"),
  (
    ([#cmd(".env") / #cmd("*.key")], [API keys, database passwords, and Razorpay/Stripe secrets]),
    ([#cmd("node_modules/") / #cmd("venv/")], [Heavy dependency folders — anyone can reinstall from `package.json`]),
    ([#cmd("dist/") / #cmd("build/")], [Auto-generated build artifacts that bloat repository history]),
    ([#cmd(".DS_Store") / #cmd("*.log")], [OS thumbnails and local runtime log files]),
  )
)

#v(12pt)
#note-box("Key Takeaway:", "Never commit secrets (.env) to GitHub. Even if you delete them in a later commit, they stay in .git history unless rewritten.")
#pagebreak()

// PAGE 3: ONE FOCUS — DAILY 6-COMMAND LOOP
#page-head(
  "Page 03 · Daily Workflow",
  "The Daily 6-Command Loop",
  "90% of real-world software engineering uses these six commands in the exact same order every single day."
)

#h2-clean("Everyday Git Commands")
#clean-table(
  (1.5fr, 2.3fr),
  ("Command", "What It Does"),
  (
    ([#cmd("git init")], [Turns the current folder into a new Git repository]),
    ([#cmd("git clone <url>")], [Downloads an existing GitHub repository to your laptop]),
    ([#cmd("git status")], [Shows modified, untracked, and staged files (run this often!)]),
    ([#cmd("git add .")], [Stages all changed files for the upcoming snapshot]),
    ([#cmd[git commit -m "msg"]], [Saves a permanent, labeled snapshot in local history]),
    ([#cmd("git push origin main")], [Uploads your committed snapshots to GitHub]),
    ([#cmd("git pull origin main")], [Fetches and merges your team's latest GitHub commits]),
  )
)

#v(12pt)
#h2-clean("Write Clean Commit Messages (Conventional Commits)")
#clean-table(
  (1fr, 1.8fr, 1.5fr),
  ("Prefix", "When to Use", "Example"),
  (
    ([#cmd("feat:")], [Adding a new feature or page], [`feat: add UPI QR checkout`]),
    ([#cmd("fix:")], [Fixing a bug or broken UI], [`fix: mobile scroll freeze`]),
    ([#cmd("docs:")], [Updating README or notes], [`docs: update API guide`]),
    ([#cmd("refactor:")], [Cleaning code without behavior change], [`refactor: split auth helper`]),
  )
)

#v(12pt)
#note-box("Pro Habit:", "Run git status before every git add and commit. Small, focused commits make bugs 10x easier to track down.")
#pagebreak()

// PAGE 4: ONE FOCUS — BRANCHING & MERGING
#page-head(
  "Page 04 · Parallel Work",
  "Branching & Merging Without Breaking Main",
  "Branches let you build new features in isolation while keeping your production main branch always deployable."
)

#h2-clean("Branch → Build → Merge Flowchart")
#grid(
  columns: (1fr, 48pt, 1fr, 48pt, 1fr, 48pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("STEP 1", "main", "Stable production code"),
  flow-arrow("switch -c"),
  flow-node("STEP 2", "feature/ui", "Isolated safe branch", active: true),
  flow-arrow("commit"),
  flow-node("STEP 3", "Test & Review", "Verify zero bugs", active: true),
  flow-arrow("merge"),
  flow-node("STEP 4", "main (Updated)", "Clean release shipped"),
)

#v(12pt)
#h2-clean("Essential Branching Commands")
#clean-table(
  (1.6fr, 2.2fr),
  ("Command", "Purpose"),
  (
    ([#cmd("git branch")], [List all local branches (`*` marks active branch)]),
    ([#cmd("git switch -c feat/login")], [Create a new branch and switch to it immediately]),
    ([#cmd("git switch main")], [Return to the `main` branch]),
    ([#cmd("git merge feat/login")], [Combine `feat/login` commits into the current branch]),
    ([#cmd("git rebase main")], [Replay your feature commits cleanly on top of latest `main`]),
    ([#cmd("git branch -d feat/login")], [Delete a branch after it has been safely merged]),
  )
)

#v(12pt)
#h2-clean("How to Fix a Merge Conflict in 4 Steps")
#code-block("1. Open the conflicted file — look for <<<<<<< HEAD and >>>>>>> branch
2. Keep the code you actually want and delete the conflict marker lines
3. Stage the fixed file:  git add <filename>
4. Complete the merge:    git commit -m \"fix: resolve merge conflict\"")
#pagebreak()

// PAGE 5: ONE FOCUS — UNDOING MISTAKES SAFELY
#page-head(
  "Page 05 · Safety Net",
  "Undoing Mistakes Without Losing Work",
  "In Git, almost nothing is permanently lost. Use this decision table whenever something goes wrong."
)

#h2-clean("Which Undo Command Should You Use?")
#clean-table(
  (1.7fr, 1.5fr, 1.5fr),
  ("Your Situation", "Run This Command", "Safety Level"),
  (
    ([Discard edits in an uncommitted file], [#cmd("git restore app.js")], [Overwrites local edits]),
    ([Unstage a file before committing], [#cmd("git restore --staged .")], [100% Safe]),
    ([Edit the last commit message / add file], [#cmd("git commit --amend")], [Local branch only]),
    ([Undo last commit, keep code staged], [#cmd("git reset --soft HEAD~1")], [100% Safe]),
    ([Safely undo a pushed public commit], [#cmd("git revert <hash>")], [Best for shared repos]),
    ([Save unfinished work before switching], [#cmd[git stash push -m "wip"]], [100% Safe]),
    ([Bring stashed work back later], [#cmd("git stash pop")], [100% Safe]),
  )
)

#v(12pt)
#h2-clean("Time Travel Rescue: git reflog")
#code-block("git reflog                  # Lists every HEAD movement (even after reset --hard!)
git switch -c rescue HEAD@{2}   # Recovers your lost commits into a new branch")

#v(12pt)
#note-box("Golden Rule:", "On a shared GitHub branch, NEVER run git reset --hard + force push. Always use git revert so teammates' history stays intact.")
#pagebreak()

// PAGE 6: ONE FOCUS — GITHUB PULL REQUESTS
#page-head(
  "Page 06 · Collaboration",
  "Open-Source Pull Request Workflow",
  "How developers contribute to any team or open-source project on GitHub without having direct write access."
)

#h2-clean("The 6-Step Fork & Pull Request Flowchart")
#grid(
  columns: (1fr, 28pt, 1fr, 28pt, 1fr),
  gutter: 4pt,
  align: horizon,
  flow-node("1. FORK", "Your GitHub", "Copy repo to your account"),
  flow-arrow("clone"),
  flow-node("2. CLONE", "Your Laptop", "git clone <your-fork>", active: true),
  flow-arrow("branch"),
  flow-node("3. BRANCH", "fix/typo", "git switch -c fix/typo"),
)
#v(8pt)
#grid(
  columns: (1fr, 28pt, 1fr, 28pt, 1fr),
  gutter: 4pt,
  align: horizon,
  flow-node("4. COMMIT", "Local Snapshot", "git add . && git commit"),
  flow-arrow("push"),
  flow-node("5. PUSH", "origin fix/typo", "Upload branch to fork", active: true),
  flow-arrow("PR"),
  flow-node("6. PULL REQUEST", "Upstream Repo", "Review & Merge into main", active: true),
)

#v(12pt)
#h2-clean("Fast Terminal Control with GitHub CLI (gh)")
#clean-table(
  (1.5fr, 2.3fr),
  ("CLI Command", "What It Does"),
  (
    ([#cmd("gh auth login")], [Authenticate GitHub CLI cleanly in 10 seconds]),
    ([#cmd("gh repo fork --clone")], [Fork any repo and clone it locally in one step]),
    ([#cmd("gh pr create --fill")], [Open a Pull Request directly from your terminal]),
    ([#cmd("gh pr status")], [Check CI checks and reviewer approvals]),
    ([#cmd("gh pr merge --squash")], [Squash commits and merge an approved PR]),
  )
)

#v(10pt)
#note-box("Syncing Your Fork:", "Keep your fork updated with: git remote add upstream <original-url> → git fetch upstream → git merge upstream/main.")
#pagebreak()

// PAGE 7: ONE FOCUS — GITHUB ACTIONS CI/CD
#page-head(
  "Page 07 · Automation",
  "GitHub Actions (CI/CD) Pipeline",
  "Automate testing, building, and deployment every time you push code to main or open a Pull Request."
)

#h2-clean("CI/CD Automation Flowchart")
#grid(
  columns: (1fr, 48pt, 1fr, 48pt, 1fr, 48pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("TRIGGER", "git push", "Push or PR opened"),
  flow-arrow("runs"),
  flow-node("BUILD", "npm ci & build", "Compile app cleanly", active: true),
  flow-arrow("tests"),
  flow-node("TEST", "Lint & Unit Tests", "Catch bugs early"),
  flow-arrow("pass"),
  flow-node("DEPLOY", "Live Production", "Vercel / Cloudflare", active: true),
)

#v(12pt)
#h2-clean("Minimal .github/workflows/ci.yml")
#code-block("name: CI Build & Test
on: [push, pull_request]
jobs:
build:
runs-on: ubuntu-latest
steps:
- uses: actions/checkout@v4
- uses: actions/setup-node@v4
with: { node-version: 20 }
- run: npm ci && npm test && npm run build")

#v(12pt)
#h2-clean("Release Versioning (Semantic Tags)")
#clean-table(
  (1.4fr, 2.4fr),
  ("Tag / Command", "Meaning"),
  (
    ([#cmd("git tag v1.0.0")], [Mark a stable production release milestone]),
    ([#cmd("git push origin v1.0.0")], [Publish the tag to GitHub Releases]),
    ([`MAJOR.MINOR.PATCH`], [`v2.1.4` = Breaking.Feature.Bugfix]),
  )
)
#pagebreak()

// PAGE 8: ONE FOCUS — DEBUGGING HISTORY & PRO TOOLS
#page-head(
  "Page 08 · Pro Inspection",
  "Inspecting History & Hunting Bugs Fast",
  "When production breaks, senior developers don't guess — they inspect exact diffs and binary-search commits."
)

#h2-clean("Inspecting Changes & Logs")
#clean-table(
  (1.7fr, 2.1fr),
  ("Command", "What It Reveals"),
  (
    ([#cmd("git log --oneline -n 10")], [Clean 1-line summary of the last 10 commits]),
    ([#cmd("git log --graph --all")], [Visual ASCII branch & merge history in terminal]),
    ([#cmd("git diff")], [Line-by-line unstaged changes before `git add`]),
    ([#cmd("git diff --staged")], [Exact changes queued inside your next commit]),
    ([#cmd("git show <hash>")], [Full metadata and diff of one specific commit]),
    ([#cmd("git blame <file>")], [Shows who last edited each line and in which commit]),
  )
)

#v(12pt)
#h2-clean("Find Any Bug in O(log n) Steps with git bisect")
#code-block("git bisect start               # Start binary search across commit history
git bisect bad                 # Mark current commit as broken
git bisect good v1.0.0         # Mark last known working commit/tag
# Git checks out middle commits automatically — mark good/bad until found!
git bisect reset               # Exit bisect mode when finished")

#v(12pt)
#note-box("AI + Git Tip:", "Run git diff --staged and paste only the diff to an AI assistant to generate crisp release notes or spot edge-case bugs before pushing.")
#pagebreak()

// PAGE 9: ONE FOCUS — TOP 10 GITHUB REPOSITORIES
#page-head(
  "Page 09 · Open-Source Learning",
  "Top 10 Most-Starred GitHub Repositories",
  "Bookmark and study these world-class repositories to master coding, architecture, and open-source contributions."
)

#clean-table(
  (0.35fr, 1.55fr, 2.2fr),
  ("#", "Repository (github.com/...)", "Why Developers Star & Study It"),
  (
    ([1], [*freeCodeCamp/freeCodeCamp*], [World's largest open-source coding curriculum & real PR practice]),
    ([2], [*codecrafters-io/build-your-own-x*], [Build Git, Docker, Redis & Databases from scratch]),
    ([3], [*sindresorhus/awesome*], [Curated master directory of the best tech resources]),
    ([4], [*kamranahmedse/developer-roadmap*], [Interactive Frontend, Backend, DevOps & AI career roadmaps]),
    ([5], [*public-apis/public-apis*], [Free public REST APIs for portfolio & hackathon projects]),
    ([6], [*jwasham/coding-interview-university*], [Complete CS & DSA study plan used for FAANG prep]),
    ([7], [*donnemartin/system-design-primer*], [Scalability, caching, load balancing & interview diagrams]),
    ([8], [*Chalarangelo/30-seconds-of-code*], [Short, clean JS/Python snippets you can read in 30s]),
    ([9], [*torvalds/linux*], [The Linux kernel — created alongside Git by Linus Torvalds]),
    ([10], [*github/gitignore*], [Official `.gitignore` templates for every language & framework]),
  ),
  fsize: 8.8pt,
  pad-y: 6.2pt
)

#v(10pt)
#note-box("First Open-Source PR:", "Search firstcontributions/first-contributions on GitHub — follow its 5-minute guide to make your very first merged Pull Request today.")
#pagebreak()

// PAGE 10: TOP 10 INTERVIEW Q&A, AUTHOR PROFILE, MOTTO, 4 QR CODES & WHATSAPP DESK
#page-head(
  "Page 10 · Interview Prep & Author Desk",
  "Top 10 Git & GitHub Interview Q&A",
  "Concise interview answers, verified author credentials, scannable QR resources, and direct student help desk."
)

#grid(
  columns: (1fr, 1fr),
  gutter: 12pt,
  [
    #set text(size: 8.6pt, fill: ink)
    *1. Git vs GitHub?* Git is a local version control CLI; GitHub is the cloud platform hosting Git repos, PRs & CI/CD. \
    *2. `git fetch` vs `git pull`?* `fetch` downloads remote updates safely; `pull` runs `fetch` + `merge` immediately. \
    *3. `git merge` vs `git rebase`?* `merge` keeps branch history with a merge commit; `rebase` creates a clean linear history. \
    *4. `git reset` vs `git revert`?* `reset` rewrites local history; `revert` creates a safe new undo commit for shared repos. \
    *5. `--soft` vs `--mixed` vs `--hard`?* `--soft` keeps edits staged; `--mixed` keeps them unstaged; `--hard` wipes edits.
  ],
  [
    #set text(size: 8.6pt, fill: ink)
    *6. What is Staging Area?* Intermediate buffer between Working Dir & Local Repo where clean commits are prepared via `git add`. \
    *7. Detached `HEAD` state?* `HEAD` points to a commit SHA instead of a branch; fix by creating a branch (`git switch -c fix`). \
    *8. Fix a merge conflict?* Keep desired code, delete `<<< === >>>` markers, run `git add`, then `git commit`. \
    *9. What is `git stash`?* Temporarily shelves uncommitted edits so you can switch branches and restore via `git stash pop`. \
    *10. Recover a deleted commit?* Run `git reflog` to find its SHA hash, then `git switch -c rescue <sha>`.
  ]
)

#v(10pt)

// AUTHOR & RTECHLAB MOTTO BLOCK (2-Color Clean Slate + Blue)
#box(
  width: 100%,
  fill: surface,
  radius: 5pt,
  inset: 10pt,
  stroke: (left: 3pt + blue, rest: 0.7pt + ink-line),
  [
    #grid(
      columns: (auto, 1fr),
      gutter: 10pt,
      align: (center + horizon, left + horizon),
      box(
        radius: 4pt,
        clip: true,
        stroke: 1.2pt + blue,
        image("02_BRAND_ASSETS/rahul-patel.jpg", width: 26mm)
      ),
      [
        #grid(
          columns: (1fr, auto),
          align: (left + horizon, right + horizon),
          [
            #text(fill: ink, size: 11pt, weight: "bold")[Rahul Patel]
            #h(6pt)
            #box(fill: blue, radius: 2pt, inset: (x: 5pt, y: 2pt))[
              #text(fill: white, size: 7.2pt, weight: "bold")[Founder & Systems Architect, RTechLab]
            ]
          ],
          image("02_BRAND_ASSETS/rtechlab-header-logo.png", width: 28mm)
        )
        #v(4pt)
        #text(fill: ink-muted, size: 8pt)[
          *Credentials:* Systems Architect & DevOps Trainer · *CEH (EC-Council)* · *CSCU* · *EHE & SCSU* · *CompTIA Network+ & Cisco CCNA Track* · Director, IANT Computer Education, Palanpur · *10+ Years IT Experience · 3,000+ Students Trained*.
        ]
        #v(5pt)
        #box(
          width: 100%,
          fill: blue-soft,
          stroke: (left: 2.5pt + blue),
          radius: 2.5pt,
          inset: (x: 7pt, y: 5pt),
          text(fill: ink, size: 8.3pt)[
            *Our RTechLab Motto:* _"Technology Made Practical — Code, Commit & Ship. Built in India so every student gets ₹2,200-grade clarity for ₹22."_
          ]
        )
      ]
    )
  ]
)

#v(10pt)

// 4 SCANNABLE QR CODES
#box(
  width: 100%,
  fill: white,
  stroke: 0.7pt + ink-line,
  radius: 5pt,
  inset: (x: 10pt, y: 8pt),
  [
    #text(size: 8.8pt, weight: "bold", fill: ink)[Scan & Connect with RTechLab Ecosystem (Free Labs, Tools & Updates)]
    #v(6pt)
    #grid(
      columns: (1fr, 1fr, 1fr, 1fr),
      gutter: 8pt,
      align: center,
      [
        #image("02_BRAND_ASSETS/qr_rahul_portfolio.png", width: 24mm)
        #v(2pt)
        #text(size: 7.8pt, weight: "bold", fill: ink)[RTechLab & Tools] \
        #link("https://rtechlab.vercel.app/tools")[#text(size: 7.2pt, fill: blue)[rtechlab.vercel.app/tools]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_youtube_rtechlab.png", width: 24mm)
        #v(2pt)
        #text(size: 7.8pt, weight: "bold", fill: ink)[YouTube Labs] \
        #link("https://www.youtube.com/@RTechLabOfficial")[#text(size: 7.2pt, fill: blue)[\@RTechLabOfficial]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_instagram_rtechlab.png", width: 24mm)
        #v(2pt)
        #text(size: 7.8pt, weight: "bold", fill: ink)[Instagram Reels] \
        #link("https://www.instagram.com/rtechlabofficial/")[#text(size: 7.2pt, fill: blue)[\@rtechlabofficial]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_whatsapp_community.png", width: 24mm)
        #v(2pt)
        #text(size: 7.8pt, weight: "bold", fill: ink)[WhatsApp Channel] \
        #link("https://wa.me/917646892094")[#text(size: 7.2pt, fill: blue)[Job & Note Alerts]]
      ]
    )
  ]
)

#v(10pt)

// WHATSAPP HELP DESK CTA
#box(
  width: 100%,
  fill: blue-soft,
  stroke: 0.9pt + blue,
  radius: 5pt,
  inset: (x: 10pt, y: 7pt),
  grid(
    columns: (auto, 1fr, auto),
    gutter: 9pt,
    align: (left + horizon, left + horizon, right + horizon),
    image("02_BRAND_ASSETS/whatsapp_logo.svg", width: 8.5mm),
    [
      #text(size: 9pt, weight: "bold", fill: ink)[RTechLab Student Help Desk & Career Guidance] \
      #text(size: 7.8pt, fill: ink-muted)[Stuck on a Git merge conflict, SSH setup, or Open-Source PR? Message our desk on WhatsApp!]
    ],
    link("https://wa.me/917646892094")[
      #box(
        fill: blue,
        radius: 3.5pt,
        inset: (x: 9pt, y: 5pt),
        text(fill: white, weight: "bold", size: 8.6pt)[WhatsApp: +91 76468 92094]
      )
    ]
  )
)

'''


def build_hindi_body() -> str:
    return r'''
// PAGE 1: COVER
#page(margin: 0mm, header: none, footer: none)[
  #place(top + left)[
    #image("02_BRAND_ASSETS/git_cover.jpg", width: 210mm, height: 297mm, fit: "cover")
  ]
]
#pagebreak()

// PAGE 2: ONE FOCUS — GIT ARCHITECTURE
#page-head(
  "पेज 02 · मुख्य आर्किटेक्चर",
  "Git आपका कोड कैसे संभालता है",
  "हर Git कमांड सिर्फ़ चार साफ़ ज़ोन के बीच फाइलों को मूव करता है। यह फ्लोचार्ट समझ लिया तो Git बेहद आसान हो जाएगा।"
)

#h2-clean("4-ज़ोन Git फ्लोचार्ट")
#grid(
  columns: (1fr, 44pt, 1fr, 44pt, 1fr, 44pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("ZONE 1", "Working Dir", "लोकल कोड एडिट करें"),
  flow-arrow("git add"),
  flow-node("ZONE 2", "Staging Area", "अगले कमिट का ड्राफ्ट", active: true),
  flow-arrow("git commit"),
  flow-node("ZONE 3", "Local Repo", ".git में सुरक्षित इतिहास"),
  flow-arrow("git push"),
  flow-node("ZONE 4", "GitHub", "क्लाउड बैकअप व टीम", active: true),
)
#v(8pt)
#align(center)[
  #text(size: 8.8pt, fill: ink-muted)[
    उल्टा फ्लो: #cmd("git fetch") सुरक्षित डाउनलोड · #cmd("git pull") डाउनलोड + मर्ज · #cmd("git restore") लोकल बदलाव हटाएं
  ]
]

#v(12pt)
#h2-clean("नए लैपटॉप पर वन-टाइम सेटअप")
#code-block("git config --global user.name \"Your Name\"
git config --global user.email \"you@example.com\"
git config --global init.defaultBranch main
ssh-keygen -t ed25519 -C \"you@example.com\"")

#v(12pt)
#h2-clean("Git में क्या कभी अपलोड नहीं करना चाहिए (.gitignore)")
#clean-table(
  (1.2fr, 2fr),
  ("पैटर्न", "इग्नोर करने का कारण"),
  (
    ([#cmd(".env") / #cmd("*.key")], [API कीज़, डेटाबेस पासवर्ड और पेमेंट सीक्रेट्स]),
    ([#cmd("node_modules/") / #cmd("venv/")], [भारी लाइब्रेरी फ़ोल्डर — `package.json` से दोबारा इंस्टॉल हो जाते हैं]),
    ([#cmd("dist/") / #cmd("build/")], [ऑटो-जेनरेटेड बिल्ड फाइलें जो रिपॉज़िटरी को भारी बनाती हैं]),
    ([#cmd(".DS_Store") / #cmd("*.log")], [सिस्टम थंबनेल और लोकल लॉग फाइलें]),
  )
)

#v(12pt)
#note-box("मुख्य नियम:", ".env जैसी सीक्रेट फाइलें कभी कमिट न करें। बाद में डिलीट करने पर भी वे .git हिस्ट्री में रह जाती हैं।")
#pagebreak()

// PAGE 3: ONE FOCUS — DAILY 6-COMMAND LOOP
#page-head(
  "पेज 03 · दैनिक वर्कफ़्लो",
  "रोज़ाना काम आने वाले 6 कमांड्स",
  "सॉफ़्टवेयर इंडस्ट्री में 90% काम इन्हीं 6 कमांड्स के एक तय क्रम से होता है।"
)

#h2-clean("दैनिक Git कमांड्स")
#clean-table(
  (1.5fr, 2.3fr),
  ("कमांड", "क्या करता है"),
  (
    ([#cmd("git init")], [मौजूदा फ़ोल्डर को एक नई Git रिपॉज़िटरी बनाता है]),
    ([#cmd("git clone <url>")], [GitHub से किसी प्रोजेक्ट को आपके कंप्यूटर पर डाउनलोड करता है]),
    ([#cmd("git status")], [बदली हुई और अनट्रैक्ड फाइलों की स्थिति दिखाता है]),
    ([#cmd("git add .")], [सभी बदलावों को अगले स्नैपशॉट के लिए स्टेज करता है]),
    ([#cmd[git commit -m "msg"]], [लोकल हिस्ट्री में एक स्थायी स्नैपशॉट सेव करता है]),
    ([#cmd("git push origin main")], [आपके कमिट्स को GitHub पर अपलोड करता है]),
    ([#cmd("git pull origin main")], [टीम के नए बदलावों को डाउनलोड करके मर्ज करता है]),
  )
)

#v(12pt)
#h2-clean("प्रोफेशनल कमिट मैसेज (Conventional Commits)")
#clean-table(
  (1fr, 1.8fr, 1.5fr),
  ("प्रीफ़िक्स", "कब उपयोग करें", "उदाहरण"),
  (
    ([#cmd("feat:")], [नया फ़ीचर या पेज जोड़ते समय], [`feat: add UPI QR checkout`]),
    ([#cmd("fix:")], [कोई बग या UI एरर ठीक करते समय], [`fix: mobile scroll freeze`]),
    ([#cmd("docs:")], [README या डॉक्यूमेंटेशन अपडेट], [`docs: update API guide`]),
    ([#cmd("refactor:")], [कोड साफ़ करते समय (बिना आउटपुट बदले)], [`refactor: split auth helper`]),
  )
)

#v(12pt)
#note-box("प्रो आदत:", "हर git add से पहले git status ज़रूर चलाएं। छोटे और स्पष्ट कमिट्स बग ढूँढना 10 गुना आसान बनाते हैं।")
#pagebreak()

// PAGE 4: ONE FOCUS — BRANCHING & MERGING
#page-head(
  "पेज 04 · समानांतर विकास",
  "ब्रांचिंग व मर्जिंग (Main को सुरक्षित रखते हुए)",
  "ब्रांच आपको लाइव कोड को छेड़े बिना नए फ़ीचर्स पर अलग से काम करने की आज़ादी देती है।"
)

#h2-clean("Branch → Build → Merge फ्लोचार्ट")
#grid(
  columns: (1fr, 48pt, 1fr, 48pt, 1fr, 48pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("STEP 1", "main", "स्थिर प्रोडक्शन कोड"),
  flow-arrow("switch -c"),
  flow-node("STEP 2", "feature/ui", "अलग सुरक्षित ब्रांच", active: true),
  flow-arrow("commit"),
  flow-node("STEP 3", "टेस्ट व रिव्यू", "बग-फ्री वेरिफिकेशन", active: true),
  flow-arrow("merge"),
  flow-node("STEP 4", "main (अपडेटेड)", "साफ़ रिलीज़ तैयार"),
)

#v(12pt)
#h2-clean("ज़रूरी ब्रांचिंग कमांड्स")
#clean-table(
  (1.6fr, 2.2fr),
  ("कमांड", "उपयोग"),
  (
    ([#cmd("git branch")], [सभी लोकल ब्रांच देखें (`*` सक्रिय ब्रांच दिखाता है)]),
    ([#cmd("git switch -c feat/login")], [नई ब्रांच बनाएं और तुरंत उस पर जाएं]),
    ([#cmd("git switch main")], [वापस `main` ब्रांच पर लौटें]),
    ([#cmd("git merge feat/login")], [`feat/login` के कमिट्स को मौजूदा ब्रांच में मिलाएं]),
    ([#cmd("git rebase main")], [अपने कमिट्स को नवीनतम `main` के ऊपर साफ़ क्रम में रखें]),
    ([#cmd("git branch -d feat/login")], [मर्ज होने के बाद पुरानी ब्रांच डिलीट करें]),
  )
)

#v(12pt)
#h2-clean("4 स्टेप्स में Merge Conflict कैसे ठीक करें")
#code-block("1. कन्फ़्लिक्ट वाली फाइल खोलें — <<<<<<< HEAD और >>>>>>> देखें
2. ज़रूरी कोड रखें और मार्कर लाइनें हटा दें
3. ठीक की गई फाइल स्टेज करें:  git add <filename>
4. मर्ज पूरा करें:              git commit -m \"fix: resolve merge conflict\"")
#pagebreak()

// PAGE 5: ONE FOCUS — UNDOING MISTAKES
#page-head(
  "पेज 05 · सेफ़्टी नेट",
  "बिना कोड खोए गलतियाँ सुधारें",
  "Git में लगभग कुछ भी हमेशा के लिए नहीं खोता। गड़बड़ी होने पर नीचे दी गई टेबल देखें।"
)

#h2-clean("कब कौन सा Undo कमांड चलाएं?")
#clean-table(
  (1.7fr, 1.5fr, 1.5fr),
  ("आपकी स्थिति", "यह कमांड चलाएं", "सुरक्षा स्तर"),
  (
    ([अनकमिटेड फाइल के बदलाव हटाने हों], [#cmd("git restore app.js")], [लोकल एडिट हटेंगे]),
    ([कमिट से पहले स्टेजिंग हटानी हो], [#cmd("git restore --staged .")], [100% सुरक्षित]),
    ([आखिरी कमिट मैसेज बदलना हो], [#cmd("git commit --amend")], [केवल लोकल ब्रांच]),
    ([आखिरी कमिट हटाएं पर कोड बचा रहे], [#cmd("git reset --soft HEAD~1")], [100% सुरक्षित]),
    ([पुश हो चुके कमिट को सुरक्षित उलटना हो], [#cmd("git revert <hash>")], [टीम रिपो के लिए बेस्ट]),
    ([अधूरा काम अस्थायी रूप से सेव करना हो], [#cmd[git stash push -m "wip"]], [100% सुरक्षित]),
    ([सेव किया गया काम वापस लाना हो], [#cmd("git stash pop")], [100% सुरक्षित]),
  )
)

#v(12pt)
#h2-clean("टाइम ट्रैवल रिकवरी: git reflog")
#code-block("git reflog                  # हर HEAD मूवमेंट की लिस्ट (reset --hard के बाद भी!)
git switch -c rescue HEAD@{2}   # खोए हुए कमिट्स को नई ब्रांच में रिकवर करें")

#v(12pt)
#note-box("गोल्डन रूल:", "शेयर्ड GitHub ब्रांच पर कभी git reset --hard + force push न करें। हमेशा git revert का उपयोग करें।")
#pagebreak()

// PAGE 6: ONE FOCUS — GITHUB PULL REQUESTS
#page-head(
  "पेज 06 · टीम व ओपन-सोर्स",
  "Pull Request (PR) वर्कफ़्लो",
  "बिना डायरेक्ट एडमिन एक्सेस के किसी भी कंपनी या ओपन-सोर्स प्रोजेक्ट में योगदान देने का स्टैंडर्ड तरीका।"
)

#h2-clean("6-स्टेप Fork व Pull Request फ्लोचार्ट")
#grid(
  columns: (1fr, 28pt, 1fr, 28pt, 1fr),
  gutter: 4pt,
  align: horizon,
  flow-node("1. FORK", "आपका GitHub", "रिपो की कॉपी बनाएं"),
  flow-arrow("clone"),
  flow-node("2. CLONE", "आपका लैपटॉप", "git clone <your-fork>", active: true),
  flow-arrow("branch"),
  flow-node("3. BRANCH", "fix/typo", "git switch -c fix/typo"),
)
#v(8pt)
#grid(
  columns: (1fr, 28pt, 1fr, 28pt, 1fr),
  gutter: 4pt,
  align: horizon,
  flow-node("4. COMMIT", "लोकल स्नैपशॉट", "git add . && git commit"),
  flow-arrow("push"),
  flow-node("5. PUSH", "origin fix/typo", "फोर्क पर ब्रांच भेजें", active: true),
  flow-arrow("PR"),
  flow-node("6. PULL REQUEST", "मुख्य रिपो", "रिव्यू व मर्ज", active: true),
)

#v(12pt)
#h2-clean("GitHub CLI (gh) के तेज़ कमांड्स")
#clean-table(
  (1.5fr, 2.3fr),
  ("CLI कमांड", "क्या करता है"),
  (
    ([#cmd("gh auth login")], [10 सेकंड में टर्मिनल से GitHub लॉगिन करें]),
    ([#cmd("gh repo fork --clone")], [एक ही कमांड में फोर्क और क्लोन दोनों करें]),
    ([#cmd("gh pr create --fill")], [सीधे टर्मिनल से Pull Request खोलें]),
    ([#cmd("gh pr status")], [CI चेक और रिव्यू स्टेटस देखें]),
    ([#cmd("gh pr merge --squash")], [मंज़ूर PR को साफ़-सुथरे तरीके से मर्ज करें]),
  )
)

#v(10pt)
#note-box("फोर्क सिंक रखना:", "अपना फोर्क अपडेट रखने के लिए: git remote add upstream <url> → git fetch upstream → git merge upstream/main।")
#pagebreak()

// PAGE 7: ONE FOCUS — GITHUB ACTIONS CI/CD
#page-head(
  "पेज 07 · ऑटोमेशन",
  "GitHub Actions (CI/CD) पाइपलाइन",
  "हर बार कोड पुश करने या PR खोलने पर ऑटोमैटिक टेस्टिंग, बिल्ड और डिप्लॉयमेंट चलाएं।"
)

#h2-clean("CI/CD ऑटोमेशन फ्लोचार्ट")
#grid(
  columns: (1fr, 48pt, 1fr, 48pt, 1fr, 48pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("TRIGGER", "git push", "पुश या PR पर शुरू"),
  flow-arrow("runs"),
  flow-node("BUILD", "npm ci & build", "ऐप कम्पाइल हो", active: true),
  flow-arrow("tests"),
  flow-node("TEST", "Lint व Unit Test", "एरर तुरंत पकड़ें"),
  flow-arrow("pass"),
  flow-node("DEPLOY", "लाइव वेबसाइट", "Vercel / Cloudflare", active: true),
)

#v(12pt)
#h2-clean("सरल .github/workflows/ci.yml फाइल")
#code-block("name: CI Build & Test
on: [push, pull_request]
jobs:
build:
runs-on: ubuntu-latest
steps:
- uses: actions/checkout@v4
- uses: actions/setup-node@v4
with: { node-version: 20 }
- run: npm ci && npm test && npm run build")

#v(12pt)
#h2-clean("रिलीज़ वर्ज़निंग (Semantic Tags)")
#clean-table(
  (1.4fr, 2.4fr),
  ("टैग / कमांड", "मतलब"),
  (
    ([#cmd("git tag v1.0.0")], [स्थिर प्रोडक्शन रिलीज़ को मार्क करें]),
    ([#cmd("git push origin v1.0.0")], [टैग को GitHub Releases पर पब्लिश करें]),
    ([`MAJOR.MINOR.PATCH`], [`v2.1.4` = बड़ा बदलाव.नया फ़ीचर.बग फिक्स]),
  )
)
#pagebreak()

// PAGE 8: ONE FOCUS — PRO DEBUGGING
#page-head(
  "पेज 08 · प्रो इंस्पेक्शन",
  "हिस्ट्री जांचें और बग तेज़ी से ढूँढें",
  "जब प्रोडक्शन में कोई दिक्कत आती है, तो अनुभवी डेवलपर्स अंदाज़ा नहीं लगाते — वे सटीक डिफ़ और बाइनरी सर्च चलाते हैं।"
)

#h2-clean("बदलाव और लॉग्स की जांच")
#clean-table(
  (1.7fr, 2.1fr),
  ("कमांड", "क्या दिखाता है"),
  (
    ([#cmd("git log --oneline -n 10")], [आखिरी 10 कमिट्स का साफ़ 1-लाइन सारांश]),
    ([#cmd("git log --graph --all")], [टर्मिनल में ब्रांच व मर्ज का विज़ुअल ग्राफ़]),
    ([#cmd("git diff")], [`git add` से पहले लाइन-दर-लाइन बदलाव देखें]),
    ([#cmd("git diff --staged")], [अगले कमिट में जाने वाले सटीक बदलाव]),
    ([#cmd("git show <hash>")], [किसी एक कमिट की पूरी जानकारी और कोड बदलाव]),
    ([#cmd("git blame <file>")], [हर लाइन किसने और किस कमिट में बदली]),
  )
)

#v(12pt)
#h2-clean("git bisect से O(log n) स्टेप्स में बग पकड़ें")
#code-block("git bisect start               # कमिट हिस्ट्री में बाइनरी सर्च शुरू करें
git bisect bad                 # मौजूदा कमिट को ख़राब मार्क करें
git bisect good v1.0.0         # आखिरी सही काम करने वाला कमिट मार्क करें
# Git बीच के कमिट अपने आप जाँचता है — सही/ख़राब बताते जाएं!
git bisect reset               # बग मिलने के बाद बाहर निकलें")

#v(12pt)
#note-box("AI + Git टिप:", "पुश करने से पहले git diff --staged का आउटपुट AI को देकर बग्स और रिलीज़ नोट्स तुरंत चेक करें।")
#pagebreak()

// PAGE 9: ONE FOCUS — TOP 10 GITHUB REPOS
#page-head(
  "पेज 09 · ओपन-सोर्स लर्निंग",
  "टॉप 10 सबसे ज़्यादा स्टार वाली GitHub रिपॉज़िटरीज़",
  "कोडिंग, सिस्टम डिज़ाइन और ओपन-सोर्स PRs सीखने के लिए इन विश्व-स्तरीय रिपॉज़िटरीज़ को बुकमार्क करें।"
)

#clean-table(
  (0.35fr, 1.55fr, 2.2fr),
  ("#", "रिपॉज़िटरी (github.com/...)", "डेवलपर्स इसे क्यों पढ़ते और फ़ॉर्क करते हैं"),
  (
    ([1], [*freeCodeCamp/freeCodeCamp*], [दुनिया का सबसे बड़ा ओपन-सोर्स कोडिंग करिकुलम व रियल PR प्रैक्टिस]),
    ([2], [*codecrafters-io/build-your-own-x*], [Git, Docker, Redis और डेटाबेस शुरू से खुद बनाना सीखें]),
    ([3], [*sindresorhus/awesome*], [हर टेक विषय के बेस्ट रिसोर्सेज़ की क्यूरेटेड डायरेक्टरी]),
    ([4], [*kamranahmedse/developer-roadmap*], [Frontend, Backend, DevOps और AI करियर के इंटरैक्टिव रोडमैप]),
    ([5], [*public-apis/public-apis*], [प्रोजेक्ट्स व हैकाथॉन के लिए मुफ़्त पब्लिक REST APIs की लिस्ट]),
    ([6], [*jwasham/coding-interview-university*], [FAANG/MNC इंटरव्यू की तैयारी के लिए सम्पूर्ण CS व DSA प्लान]),
    ([7], [*donnemartin/system-design-primer*], [स्केलेबिलिटी, कैशिंग, लोड बैलेंसिंग व सिस्टम डिज़ाइन डायग्राम]),
    ([8], [*Chalarangelo/30-seconds-of-code*], [30 सेकंड में पढ़े जाने वाले छोटे और उपयोगी JS/Python स्निपेट्स]),
    ([9], [*torvalds/linux*], [Linux कर्नेल — जिसे लीनस टॉरवाल्ड्स ने Git के साथ बनाया]),
    ([10], [*github/gitignore*], [हर भाषा और फ्रेमवर्क के लिए आधिकारिक `.gitignore` टेम्प्लेट्स]),
  ),
  fsize: 8.7pt,
  pad-y: 6pt
)

#v(10pt)
#note-box("पहला ओपन-सोर्स PR:", "GitHub पर firstcontributions/first-contributions खोलें और 5 मिनट में अपना पहला मर्ज्ड Pull Request बनाएं।")
#pagebreak()

// PAGE 10: TOP 10 INTERVIEW Q&A, AUTHOR PROFILE, MOTTO, 4 QR CODES & WHATSAPP DESK
#page-head(
  "पेज 10 · इंटरव्यू व लेखक डेस्क",
  "टॉप 10 Git व GitHub इंटरव्यू प्रश्न-उत्तर",
  "सटीक इंटरव्यू उत्तर, लेखक परिचय, स्कैन करने योग्य QR कोड्स और डायरेक्ट स्टूडेंट हेल्प डेस्क।"
)

#grid(
  columns: (1fr, 1fr),
  gutter: 12pt,
  [
    #set text(size: 8.4pt, fill: ink)
    *1. Git vs GitHub?* Git लोकल वर्ज़न कंट्रोल टूल है; GitHub क्लाउड प्लेटफॉर्म है जो रिपो, PR व CI/CD होस्ट करता है। \
    *2. `git fetch` vs `git pull`?* `fetch` अपडेट सुरक्षित डाउनलोड करता है; `pull` डाउनलोड करके तुरंत `merge` करता है। \
    *3. `merge` vs `rebase`?* `merge` मर्ज कमिट के साथ इतिहास रखता है; `rebase` सीधी (linear) हिस्ट्री बनाता है। \
    *4. `reset` vs `revert`?* `reset` लोकल हिस्ट्री बदलता है; `revert` शेयर्ड रिपो में सुरक्षित नया Undo कमिट जोड़ता है। \
    *5. `--soft / --mixed / --hard`?* `--soft` स्टेज्ड रखता है; `--mixed` अनस्टेज्ड रखता है; `--hard` बदलाव हटा देता है।
  ],
  [
    #set text(size: 8.4pt, fill: ink)
    *6. Staging Area क्या है?* Working Dir और Local Repo के बीच की जगह जहाँ `git add` से कमिट तैयार होता है। \
    *7. Detached `HEAD`?* `HEAD` ब्रांच के बजाय सीधे कमिट हैश पर हो; `git switch -c fix` से नई ब्रांच बनाएं। \
    *8. Merge conflict कैसे ठीक करें?* सही कोड रखें, `<<< === >>>` मार्कर हटाएं, `git add` व `git commit` चलाएं। \
    *9. `git stash` क्या है?* अधूरे बदलावों को अस्थायी सेव करता है ताकि आप दूसरी ब्रांच पर जा सकें (`stash pop`)। \
    *10. डिलीट कमिट कैसे लाएं?* `git reflog` से SHA हैश ढूँढें, फिर `git switch -c rescue <sha>` चलाएं।
  ]
)

#v(9pt)

// AUTHOR & RTECHLAB MOTTO BLOCK
#box(
  width: 100%,
  fill: surface,
  radius: 5pt,
  inset: 10pt,
  stroke: (left: 3pt + blue, rest: 0.7pt + ink-line),
  [
    #grid(
      columns: (auto, 1fr),
      gutter: 10pt,
      align: (center + horizon, left + horizon),
      box(
        radius: 4pt,
        clip: true,
        stroke: 1.2pt + blue,
        image("02_BRAND_ASSETS/rahul-patel.jpg", width: 25mm)
      ),
      [
        #grid(
          columns: (1fr, auto),
          align: (left + horizon, right + horizon),
          [
            #text(fill: ink, size: 11pt, weight: "bold")[Rahul Patel]
            #h(6pt)
            #box(fill: blue, radius: 2pt, inset: (x: 5pt, y: 2pt))[
              #text(fill: white, size: 7pt, weight: "bold")[Founder & Systems Architect, RTechLab]
            ]
          ],
          image("02_BRAND_ASSETS/rtechlab-header-logo.png", width: 27mm)
        )
        #v(4pt)
        #text(fill: ink-muted, size: 7.8pt)[
          *योग्यता:* Systems Architect & DevOps Trainer · *CEH (EC-Council)* · *CSCU* · *EHE & SCSU* · *CompTIA Network+ & Cisco CCNA Track* · Director, IANT Computer Education, Palanpur · *10+ वर्ष अनुभव · 3,000+ छात्र प्रशिक्षित*।
        ]
        #v(4pt)
        #box(
          width: 100%,
          fill: blue-soft,
          stroke: (left: 2.5pt + blue),
          radius: 2.5pt,
          inset: (x: 7pt, y: 5pt),
          text(fill: ink, size: 8.1pt)[
            *RTechLab उद्देश्य:* _"Technology Made Practical — Code, Commit & Ship. भारत में निर्मित ताकि हर छात्र को ₹2,200 जैसा प्रीमियम ज्ञान सिर्फ़ ₹22 में मिले।"_
          ]
        )
      ]
    )
  ]
)

#v(9pt)

// 4 SCANNABLE QR CODES
#box(
  width: 100%,
  fill: white,
  stroke: 0.7pt + ink-line,
  radius: 5pt,
  inset: (x: 10pt, y: 8pt),
  [
    #text(size: 8.6pt, weight: "bold", fill: ink)[स्कैन करें और RTechLab से जुड़ें (मुफ़्त लैब्स, टूल्स व अपडेट्स)]
    #v(6pt)
    #grid(
      columns: (1fr, 1fr, 1fr, 1fr),
      gutter: 8pt,
      align: center,
      [
        #image("02_BRAND_ASSETS/qr_rahul_portfolio.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[RTechLab & Tools] \
        #link("https://rtechlab.vercel.app/tools")[#text(size: 7pt, fill: blue)[rtechlab.vercel.app/tools]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_youtube_rtechlab.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[YouTube Labs] \
        #link("https://www.youtube.com/@RTechLabOfficial")[#text(size: 7pt, fill: blue)[\@RTechLabOfficial]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_instagram_rtechlab.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[Instagram Reels] \
        #link("https://www.instagram.com/rtechlabofficial/")[#text(size: 7pt, fill: blue)[\@rtechlabofficial]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_whatsapp_community.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[WhatsApp Channel] \
        #link("https://wa.me/917646892094")[#text(size: 7pt, fill: blue)[जॉब व नोट्स अलर्ट]]
      ]
    )
  ]
)

#v(9pt)

// WHATSAPP HELP DESK CTA
#box(
  width: 100%,
  fill: blue-soft,
  stroke: 0.9pt + blue,
  radius: 5pt,
  inset: (x: 10pt, y: 7pt),
  grid(
    columns: (auto, 1fr, auto),
    gutter: 9pt,
    align: (left + horizon, left + horizon, right + horizon),
    image("02_BRAND_ASSETS/whatsapp_logo.svg", width: 8.5mm),
    [
      #text(size: 8.8pt, weight: "bold", fill: ink)[RTechLab स्टूडेंट हेल्प डेस्क व करियर गाइडेंस] \
      #text(size: 7.6pt, fill: ink-muted)[Git मर्ज कन्फ़्लिक्ट, SSH सेटअप या PR में मदद चाहिए? WhatsApp पर मैसेज करें!]
    ],
    link("https://wa.me/917646892094")[
      #box(
        fill: blue,
        radius: 3.5pt,
        inset: (x: 9pt, y: 5pt),
        text(fill: white, weight: "bold", size: 8.5pt)[WhatsApp: +91 76468 92094]
      )
    ]
  )
)

'''


def build_gujarati_body() -> str:
    return r'''
// PAGE 1: COVER
#page(margin: 0mm, header: none, footer: none)[
  #place(top + left)[
    #image("02_BRAND_ASSETS/git_cover.jpg", width: 210mm, height: 297mm, fit: "cover")
  ]
]
#pagebreak()

// PAGE 2: ONE FOCUS — GIT ARCHITECTURE
#page-head(
  "પેજ 02 · મુખ્ય આર્કિટેક્ચર",
  "Git તમારો કોડ કેવી રીતે સંભાળે છે",
  "દરેક Git કમાન્ડ ફક્ત ચાર સ્વચ્છ ઝોન વચ્ચે ફાઇલોને ખસેડે છે. આ ફ્લોચાર્ટ સમજી લો, પછી Git એકદમ સરળ લાગશે."
)

#h2-clean("4-ઝોન Git ફ્લોચાર્ટ")
#grid(
  columns: (1fr, 44pt, 1fr, 44pt, 1fr, 44pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("ZONE 1", "Working Dir", "લોકલ કોડ એડિટ કરો"),
  flow-arrow("git add"),
  flow-node("ZONE 2", "Staging Area", "આગલા કમિટનો ડ્રાફ્ટ", active: true),
  flow-arrow("git commit"),
  flow-node("ZONE 3", "Local Repo", ".git માં સુરક્ષિત ઇતિહાસ"),
  flow-arrow("git push"),
  flow-node("ZONE 4", "GitHub", "ક્લાઉડ બેકઅપ અને ટીમ", active: true),
)
#v(8pt)
#align(center)[
  #text(size: 8.8pt, fill: ink-muted)[
    રિવર્સ ફ્લો: #cmd("git fetch") સુરક્ષિત ડાઉનલોડ · #cmd("git pull") ડાઉનલોડ + મર્જ · #cmd("git restore") લોકલ ફેરફાર રદ કરો
  ]
]

#v(12pt)
#h2-clean("નવા લેપટોપ પર વન-ટાઇમ સેટઅપ")
#code-block("git config --global user.name \"Your Name\"
git config --global user.email \"you@example.com\"
git config --global init.defaultBranch main
ssh-keygen -t ed25519 -C \"you@example.com\"")

#v(12pt)
#h2-clean("Git માં કઈ ફાઇલો ક્યારેય અપલોડ ન કરવી (.gitignore)")
#clean-table(
  (1.2fr, 2fr),
  ("પેટર્ન", "ઇગ્નોર કરવાનું કારણ"),
  (
    ([#cmd(".env") / #cmd("*.key")], [API કીઝ, ડેટાબેઝ પાસવર્ડ અને પેમેન્ટ સિક્રેટ્સ]),
    ([#cmd("node_modules/") / #cmd("venv/")], [ભારે લાઇબ્રેરી ફોલ્ડર્સ — `package.json` થી ફરી ઇન્સ્ટોલ થઈ જાય છે]),
    ([#cmd("dist/") / #cmd("build/")], [ઓટો-જનરેટેડ બિલ્ડ ફાઇલો જે રિપોઝિટરીને ભારે બનાવે છે]),
    ([#cmd(".DS_Store") / #cmd("*.log")], [સિસ્ટમ થંબનેલ્સ અને લોકલ લોગ ફાઇલો]),
  )
)

#v(12pt)
#note-box("મુખ્ય નિયમ:", ".env જેવી સિક્રેટ ફાઇલો ક્યારેય કમિટ ન કરો. પાછળથી ડિલીટ કરવા છતાં તે .git હિસ્ટ્રીમાં રહે છે.")
#pagebreak()

// PAGE 3: ONE FOCUS — DAILY 6-COMMAND LOOP
#page-head(
  "પેજ 03 · દૈનિક વર્કફ્લો",
  "રોજિંદા કામમાં આવતા 6 કમાન્ડ્સ",
  "સોફ્ટવેર ઇન્ડસ્ટ્રીમાં 90% કામ આ જ 6 કમાન્ડ્સના નિશ્ચિત ક્રમથી થાય છે."
)

#h2-clean("રોજિંદા Git કમાન્ડ્સ")
#clean-table(
  (1.5fr, 2.3fr),
  ("કમાન્ડ", "શું કરે છે"),
  (
    ([#cmd("git init")], [હાલના ફોલ્ડરને નવી Git રિપોઝિટરી બનાવે છે]),
    ([#cmd("git clone <url>")], [GitHub પરથી પ્રોજેક્ટ તમારા કમ્પ્યુટર પર ડાઉનલોડ કરે છે]),
    ([#cmd("git status")], [બદલાયેલી અને અનટ્રેક્ડ ફાઇલોની સ્થિતિ બતાવે છે]),
    ([#cmd("git add .")], [બધા ફેરફારોને આગલા સ્નેપશોટ માટે સ્ટેજ કરે છે]),
    ([#cmd[git commit -m "msg"]], [લોકલ હિસ્ટ્રીમાં કાયમી સ્નેપશોટ સેવ કરે છે]),
    ([#cmd("git push origin main")], [તમારા કમિટ્સને GitHub પર અપલોડ કરે છે]),
    ([#cmd("git pull origin main")], [ટીમના નવા ફેરફારોને ડાઉનલોડ કરીને મર્જ કરે છે]),
  )
)

#v(12pt)
#h2-clean("પ્રોફેશનલ કમિટ મેસેજ (Conventional Commits)")
#clean-table(
  (1fr, 1.8fr, 1.5fr),
  ("પ્રીફિક્સ", "ક્યારે વાપરવું", "ઉદાહરણ"),
  (
    ([#cmd("feat:")], [નવું ફીચર કે પેજ ઉમેરતી વખતે], [`feat: add UPI QR checkout`]),
    ([#cmd("fix:")], [કોઈ બગ કે UI એરર સુધારતી વખતે], [`fix: mobile scroll freeze`]),
    ([#cmd("docs:")], [README કે નોટ્સ અપડેટ કરતી વખતે], [`docs: update API guide`]),
    ([#cmd("refactor:")], [આઉટપુટ બદલ્યા વગર કોડ સ્વચ્છ કરતી વખતે], [`refactor: split auth helper`]),
  )
)

#v(12pt)
#note-box("પ્રો આદત:", "દરેક git add પહેલાં git status અવશ્ય ચલાવો. નાના અને સ્પષ્ટ કમિટ્સ બગ શોધવાનું 10 ગણું સરળ બનાવે છે.")
#pagebreak()

// PAGE 4: ONE FOCUS — BRANCHING & MERGING
#page-head(
  "પેજ 04 · સમાંતર વિકાસ",
  "બ્રાન્ચિંગ અને મર્જિંગ (Main ને સુરક્ષિત રાખીને)",
  "બ્રાન્ચ તમને લાઇવ કોડને બગાડ્યા વગર નવા ફીચર્સ પર અલગથી કામ કરવાની સ્વતંત્રતા આપે છે."
)

#h2-clean("Branch → Build → Merge ફ્લોચાર્ટ")
#grid(
  columns: (1fr, 48pt, 1fr, 48pt, 1fr, 48pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("STEP 1", "main", "સ્થિર પ્રોડક્શન કોડ"),
  flow-arrow("switch -c"),
  flow-node("STEP 2", "feature/ui", "અલગ સુરક્ષિત બ્રાન્ચ", active: true),
  flow-arrow("commit"),
  flow-node("STEP 3", "ટેસ્ટ અને રિવ્યુ", "બગ-ફ્રી વેરિફિકેશન", active: true),
  flow-arrow("merge"),
  flow-node("STEP 4", "main (અપડેટેડ)", "સ્વચ્છ રિલીઝ તૈયાર"),
)

#v(12pt)
#h2-clean("જરૂરી બ્રાન્ચિંગ કમાન્ડ્સ")
#clean-table(
  (1.6fr, 2.2fr),
  ("કમાન્ડ", "ઉપયોગ"),
  (
    ([#cmd("git branch")], [બધી લોકલ બ્રાન્ચ જુઓ (`*` સક્રિય બ્રાન્ચ દર્શાવે છે)]),
    ([#cmd("git switch -c feat/login")], [નવી બ્રાન્ચ બનાવો અને તરત તેના પર જાઓ]),
    ([#cmd("git switch main")], [પાછા `main` બ્રાન્ચ પર આવો]),
    ([#cmd("git merge feat/login")], [`feat/login` ના કમિટ્સને હાલની બ્રાન્ચમાં ઉમેરો]),
    ([#cmd("git rebase main")], [તમારા કમિટ્સને નવા `main` ની ઉપર સીધા ક્રમમાં ગોઠવો]),
    ([#cmd("git branch -d feat/login")], [મર્જ થયા પછી જૂની બ્રાન્ચ ડિલીટ કરો]),
  )
)

#v(12pt)
#h2-clean("4 સ્ટેપમાં Merge Conflict કેવી રીતે ઉકેલવો")
#code-block("1. કન્ફ્લિક્ટ વાળી ફાઇલ ખોલો — <<<<<<< HEAD અને >>>>>>> જુઓ
2. જરૂરી કોડ રાખો અને માર્કર લાઇનો દૂર કરો
3. સુધારેલી ફાઇલ સ્ટેજ કરો:  git add <filename>
4. મર્જ પૂર્ણ કરો:           git commit -m \"fix: resolve merge conflict\"")
#pagebreak()

// PAGE 5: ONE FOCUS — UNDOING MISTAKES
#page-head(
  "પેજ 05 · સેફ્ટી નેટ",
  "કોડ ગુમાવ્યા વગર ભૂલો સુધારો",
  "Git માં લગભગ કંઈ જ કાયમ માટે ખોવાતું નથી. ભૂલ થાય ત્યારે નીચેનું ટેબલ જુઓ."
)

#h2-clean("ક્યારે કયો Undo કમાન્ડ વાપરવો?")
#clean-table(
  (1.7fr, 1.5fr, 1.5fr),
  ("તમારી પરિસ્થિતિ", "આ કમાન્ડ ચલાવો", "સુરક્ષા સ્તર"),
  (
    ([અનકમિટેડ ફાઇલના ફેરફાર રદ કરવા હોય], [#cmd("git restore app.js")], [લોકલ એડિટ જશે]),
    ([કમિટ પહેલાં સ્ટેજિંગ હટાવવું હોય], [#cmd("git restore --staged .")], [100% સુરક્ષિત]),
    ([છેલ્લો કમિટ મેસેજ બદલવો હોય], [#cmd("git commit --amend")], [ફક્ત લોકલ બ્રાન્ચ]),
    ([છેલ્લો કમિટ હટાવો પણ કોડ રહે], [#cmd("git reset --soft HEAD~1")], [100% સુરક્ષિત]),
    ([પુશ થયેલો કમિટ સુરક્ષિત રીતે ઉલટાવો], [#cmd("git revert <hash>")], [ટીમ રિપો માટે બેસ્ટ]),
    ([અધૂરું કામ અસ્થાયી સેવ કરવું હોય], [#cmd[git stash push -m "wip"]], [100% સુરક્ષિત]),
    ([સેવ કરેલું કામ પાછું લાવવું હોય], [#cmd("git stash pop")], [100% સુરક્ષિત]),
  )
)

#v(12pt)
#h2-clean("ટાઇમ ટ્રાવેલ રિકવરી: git reflog")
#code-block("git reflog                  # દરેક HEAD મૂવમેન્ટની યાદી (reset --hard પછી પણ!)
git switch -c rescue HEAD@{2}   # ખોવાયેલા કમિટ્સને નવી બ્રાન્ચમાં પાછા મેળવો")

#v(12pt)
#note-box("ગોલ્ડન રૂલ:", "શેર્ડ GitHub બ્રાન્ચ પર ક્યારેય git reset --hard + force push ન કરો. હંમેશા git revert વાપરો.")
#pagebreak()

// PAGE 6: ONE FOCUS — GITHUB PULL REQUESTS
#page-head(
  "પેજ 06 · ટીમ અને ઓપન-સોર્સ",
  "Pull Request (PR) વર્કફ્લો",
  "ડાયરેક્ટ એડમિન એક્સેસ વગર કોઈ પણ કંપની કે ઓપન-સોર્સ પ્રોજેક્ટમાં યોગદાન આપવાની સ્ટાન્ડર્ડ રીત."
)

#h2-clean("6-સ્ટેપ Fork અને Pull Request ફ્લોચાર્ટ")
#grid(
  columns: (1fr, 28pt, 1fr, 28pt, 1fr),
  gutter: 4pt,
  align: horizon,
  flow-node("1. FORK", "તમારું GitHub", "રિપોની કોપી બનાવો"),
  flow-arrow("clone"),
  flow-node("2. CLONE", "તમારું લેપટોપ", "git clone <your-fork>", active: true),
  flow-arrow("branch"),
  flow-node("3. BRANCH", "fix/typo", "git switch -c fix/typo"),
)
#v(8pt)
#grid(
  columns: (1fr, 28pt, 1fr, 28pt, 1fr),
  gutter: 4pt,
  align: horizon,
  flow-node("4. COMMIT", "લોકલ સ્નેપશોટ", "git add . && git commit"),
  flow-arrow("push"),
  flow-node("5. PUSH", "origin fix/typo", "ફોર્ક પર બ્રાન્ચ મોકલો", active: true),
  flow-arrow("PR"),
  flow-node("6. PULL REQUEST", "મુખ્ય રિપો", "રિવ્યુ અને મર્જ", active: true),
)

#v(12pt)
#h2-clean("GitHub CLI (gh) ના ઝડપી કમાન્ડ્સ")
#clean-table(
  (1.5fr, 2.3fr),
  ("CLI કમાન્ડ", "શું કરે છે"),
  (
    ([#cmd("gh auth login")], [10 સેકન્ડમાં ટર્મિનલથી GitHub લોગિન કરો]),
    ([#cmd("gh repo fork --clone")], [એક જ કમાન્ડમાં ફોર્ક અને ક્લોન બંને કરો]),
    ([#cmd("gh pr create --fill")], [સીધા ટર્મિનલમાંથી Pull Request ખોલો]),
    ([#cmd("gh pr status")], [CI ચેક અને રિવ્યુ સ્ટેટસ જુઓ]),
    ([#cmd("gh pr merge --squash")], [મંજૂર PR ને સ્વચ્છ રીતે મર્જ કરો]),
  )
)

#v(10pt)
#note-box("ફોર્ક સિંક રાખવું:", "તમારો ફોર્ક અપડેટ રાખવા: git remote add upstream <url> → git fetch upstream → git merge upstream/main.")
#pagebreak()

// PAGE 7: ONE FOCUS — GITHUB ACTIONS CI/CD
#page-head(
  "પેજ 07 · ઓટોમેશન",
  "GitHub Actions (CI/CD) પાઇપલાઇન",
  "દર વખતે કોડ પુશ કરો કે PR ખોલો ત્યારે ઓટોમેટિક ટેસ્ટિંગ, બિલ્ડ અને ડિપ્લોયમેન્ટ ચલાવો."
)

#h2-clean("CI/CD ઓટોમેશન ફ્લોચાર્ટ")
#grid(
  columns: (1fr, 48pt, 1fr, 48pt, 1fr, 48pt, 1fr),
  gutter: 2pt,
  align: horizon,
  flow-node("TRIGGER", "git push", "પુશ કે PR પર શરૂ"),
  flow-arrow("runs"),
  flow-node("BUILD", "npm ci & build", "એપ કમ્પાઇલ થાય", active: true),
  flow-arrow("tests"),
  flow-node("TEST", "Lint અને Unit Test", "એરર તરત પકડો"),
  flow-arrow("pass"),
  flow-node("DEPLOY", "લાઇવ વેબસાઇટ", "Vercel / Cloudflare", active: true),
)

#v(12pt)
#h2-clean("સરળ .github/workflows/ci.yml ફાઇલ")
#code-block("name: CI Build & Test
on: [push, pull_request]
jobs:
build:
runs-on: ubuntu-latest
steps:
- uses: actions/checkout@v4
- uses: actions/setup-node@v4
with: { node-version: 20 }
- run: npm ci && npm test && npm run build")

#v(12pt)
#h2-clean("રિલીઝ વર્ઝનિંગ (Semantic Tags)")
#clean-table(
  (1.4fr, 2.4fr),
  ("ટેગ / કમાન્ડ", "અર્થ"),
  (
    ([#cmd("git tag v1.0.0")], [સ્થિર પ્રોડક્શન રિલીઝને માર્ક કરો]),
    ([#cmd("git push origin v1.0.0")], [ટેગને GitHub Releases પર પબ્લિશ કરો]),
    ([`MAJOR.MINOR.PATCH`], [`v2.1.4` = મોટો ફેરફાર.નવું ફીચર.બગ ફિક્સ]),
  )
)
#pagebreak()

// PAGE 8: ONE FOCUS — PRO DEBUGGING
#page-head(
  "પેજ 08 · પ્રો ઇન્સ્પેક્શન",
  "હિસ્ટ્રી તપાસો અને બગ ઝડપથી શોધો",
  "જ્યારે પ્રોડક્શનમાં કોઈ સમસ્યા આવે, ત્યારે સિનિયર ડેવલપર્સ અંદાજ નથી લગાવતા — તેઓ સચોટ ડિફ અને બાઇનરી સર્ચ ચલાવે છે."
)

#h2-clean("ફેરફારો અને લોગ્સની તપાસ")
#clean-table(
  (1.7fr, 2.1fr),
  ("કમાન્ડ", "શું દર્શાવે છે"),
  (
    ([#cmd("git log --oneline -n 10")], [છેલ્લા 10 કમિટ્સનો સ્વચ્છ 1-લાઇન સારાંશ]),
    ([#cmd("git log --graph --all")], [ટર્મિનલમાં બ્રાન્ચ અને મર્જનો વિઝ્યુઅલ ગ્રાફ]),
    ([#cmd("git diff")], [`git add` પહેલાં લાઇન-બાય-લાઇન ફેરફારો જુઓ]),
    ([#cmd("git diff --staged")], [આગલા કમિટમાં જનારા સચોટ ફેરફારો]),
    ([#cmd("git show <hash>")], [કોઈ એક કમિટની સંપૂર્ણ વિગત અને કોડ ફેરફાર]),
    ([#cmd("git blame <file>")], [દરેક લાઇન કોણે અને કયા કમિટમાં બદલી]),
  )
)

#v(12pt)
#h2-clean("git bisect વડે O(log n) સ્ટેપમાં બગ પકડો")
#code-block("git bisect start               # કમિટ હિસ્ટ્રીમાં બાઇનરી સર્ચ શરૂ કરો
git bisect bad                 # હાલના કમિટને ખરાબ માર્ક કરો
git bisect good v1.0.0         # છેલ્લો સાચો ચાલતો કમિટ માર્ક કરો
# Git વચ્ચેના કમિટ આપમેળે ચેક કરે છે — સાચું/ખરાબ કહેતા જાઓ!
git bisect reset               # બગ મળ્યા પછી બહાર નીકળો")

#v(12pt)
#note-box("AI + Git ટિપ:", "પુશ કરતા પહેલાં git diff --staged નું આઉટપુટ AI ને આપીને બગ્સ અને રિલીઝ નોટ્સ તરત ચેક કરો.")
#pagebreak()

// PAGE 9: ONE FOCUS — TOP 10 GITHUB REPOS
#page-head(
  "પેજ 09 · ઓપન-સોર્સ લર્નિંગ",
  "ટોપ 10 સૌથી વધુ સ્ટાર ધરાવતી GitHub રિપોઝિટરીઝ",
  "કોડિંગ, સિસ્ટમ ડિઝાઇન અને ઓપન-સોર્સ PRs શીખવા માટે આ વર્લ્ડ-ક્લાસ રિપોઝિટરીઝને બુકમાર્ક કરો."
)

#clean-table(
  (0.35fr, 1.55fr, 2.2fr),
  ("#", "રિપોઝિટરી (github.com/...)", "ડેવલપર્સ તેને કેમ સ્ટાર અને અભ્યાસ કરે છે"),
  (
    ([1], [*freeCodeCamp/freeCodeCamp*], [વિશ્વનો સૌથી મોટો ઓપન-સોર્સ કોડિંગ અભ્યાસક્રમ અને રિયલ PR પ્રેક્ટિસ]),
    ([2], [*codecrafters-io/build-your-own-x*], [Git, Docker, Redis અને ડેટાબેઝ શરૂઆતથી જાતે બનાવતા શીખો]),
    ([3], [*sindresorhus/awesome*], [દરેક ટેક વિષયના શ્રેષ્ઠ રિસોર્સિસની ક્યુરેટેડ ડિરેક્ટરી]),
    ([4], [*kamranahmedse/developer-roadmap*], [Frontend, Backend, DevOps અને AI કરિયરના ઇન્ટરેક્ટિવ રોડમેપ]),
    ([5], [*public-apis/public-apis*], [પ્રોજેક્ટ્સ અને હેકાથોન માટે ફ્રી પબ્લિક REST APIs ની યાદી]),
    ([6], [*jwasham/coding-interview-university*], [FAANG/MNC ઇન્ટરવ્યુની તૈયારી માટે સંપૂર્ણ CS અને DSA પ્લાન]),
    ([7], [*donnemartin/system-design-primer*], [સ્કેલેબિલિટી, કેશિંગ, લોડ બેલેન્સિંગ અને સિસ્ટમ ડિઝાઇન ડાયાગ્રામ]),
    ([8], [*Chalarangelo/30-seconds-of-code*], [30 સેકન્ડમાં વાંચી શકાય તેવા ટૂંકા અને ઉપયોગી JS/Python સ્નિપેટ્સ]),
    ([9], [*torvalds/linux*], [Linux કર્નેલ — જે લિનસ ટોરવાલ્ડ્સે Git ની સાથે બનાવ્યું]),
    ([10], [*github/gitignore*], [દરેક ભાષા અને ફ્રેમવર્ક માટે ઓફિશિયલ `.gitignore` ટેમ્પલેટ્સ]),
  ),
  fsize: 8.7pt,
  pad-y: 6pt
)

#v(10pt)
#note-box("પહેલું ઓપન-સોર્સ PR:", "GitHub પર firstcontributions/first-contributions ખોલો અને 5 મિનિટમાં તમારું પહેલું મર્જ્ડ Pull Request બનાવો.")
#pagebreak()

// PAGE 10: TOP 10 INTERVIEW Q&A, AUTHOR PROFILE, MOTTO, 4 QR CODES & WHATSAPP DESK
#page-head(
  "પેજ 10 · ઇન્ટરવ્યુ અને લેખક ડેસ્ક",
  "ટોપ 10 Git અને GitHub ઇન્ટરવ્યુ પ્રશ્ન-જવાબ",
  "સચોટ ઇન્ટરવ્યુ જવાબો, લેખક પરિચય, સ્કેનેબલ QR કોડ્સ અને ડાયરેક્ટ સ્ટુડન્ટ હેલ્પ ડેસ્ક."
)

#grid(
  columns: (1fr, 1fr),
  gutter: 12pt,
  [
    #set text(size: 8.4pt, fill: ink)
    *1. Git vs GitHub?* Git લોકલ વર્ઝન કંટ્રોલ ટૂલ છે; GitHub ક્લાઉડ પ્લેટફોર્મ છે જે રિપો, PR અને CI/CD હોસ્ટ કરે છે. \
    *2. `git fetch` vs `git pull`?* `fetch` અપડેટ સુરક્ષિત ડાઉનલોડ કરે છે; `pull` ડાઉનલોડ કરીને તરત `merge` કરે છે. \
    *3. `merge` vs `rebase`?* `merge` મર્જ કમિટ સાથે ઇતિહાસ રાખે છે; `rebase` સીધી (linear) હિસ્ટ્રી બનાવે છે. \
    *4. `reset` vs `revert`?* `reset` લોકલ હિસ્ટ્રી બદલે છે; `revert` શેર્ડ રિપોમાં સુરક્ષિત નવો Undo કમિટ ઉમેરે છે. \
    *5. `--soft / --mixed / --hard`?* `--soft` સ્ટેજ્ડ રાખે છે; `--mixed` અનસ્ટેજ્ડ રાખે છે; `--hard` ફેરફાર દૂર કરે છે.
  ],
  [
    #set text(size: 8.4pt, fill: ink)
    *6. Staging Area શું છે?* Working Dir અને Local Repo વચ્ચેની જગ્યા જ્યાં `git add` થી કમિટ તૈયાર થાય છે. \
    *7. Detached `HEAD`?* `HEAD` બ્રાન્ચને બદલે સીધા કમિટ હેશ પર હોય; `git switch -c fix` થી નવી બ્રાન્ચ બનાવો. \
    *8. Merge conflict કેવી રીતે ઉકેલવો?* સાચો કોડ રાખો, `<<< === >>>` માર્કર હટાવો, `git add` અને `git commit` ચલાવો. \
    *9. `git stash` શું છે?* અધૂરા ફેરફારોને અસ્થાયી સેવ કરે છે જેથી તમે બીજી બ્રાન્ચ પર જઈ શકો (`stash pop`). \
    *10. ડિલીટ કમિટ પાછો કેવી રીતે લાવવો?* `git reflog` થી SHA હેશ શોધો, પછી `git switch -c rescue <sha>` ચલાવો.
  ]
)

#v(9pt)

// AUTHOR & RTECHLAB MOTTO BLOCK
#box(
  width: 100%,
  fill: surface,
  radius: 5pt,
  inset: 10pt,
  stroke: (left: 3pt + blue, rest: 0.7pt + ink-line),
  [
    #grid(
      columns: (auto, 1fr),
      gutter: 10pt,
      align: (center + horizon, left + horizon),
      box(
        radius: 4pt,
        clip: true,
        stroke: 1.2pt + blue,
        image("02_BRAND_ASSETS/rahul-patel.jpg", width: 25mm)
      ),
      [
        #grid(
          columns: (1fr, auto),
          align: (left + horizon, right + horizon),
          [
            #text(fill: ink, size: 11pt, weight: "bold")[Rahul Patel]
            #h(6pt)
            #box(fill: blue, radius: 2pt, inset: (x: 5pt, y: 2pt))[
              #text(fill: white, size: 7pt, weight: "bold")[Founder & Systems Architect, RTechLab]
            ]
          ],
          image("02_BRAND_ASSETS/rtechlab-header-logo.png", width: 27mm)
        )
        #v(4pt)
        #text(fill: ink-muted, size: 7.8pt)[
          *લાયકાત:* Systems Architect & DevOps Trainer · *CEH (EC-Council)* · *CSCU* · *EHE & SCSU* · *CompTIA Network+ & Cisco CCNA Track* · Director, IANT Computer Education, Palanpur · *10+ વર્ષ અનુભવ · 3,000+ વિદ્યાર્થીઓ તાલીમબદ્ધ*.
        ]
        #v(4pt)
        #box(
          width: 100%,
          fill: blue-soft,
          stroke: (left: 2.5pt + blue),
          radius: 2.5pt,
          inset: (x: 7pt, y: 5pt),
          text(fill: ink, size: 8.1pt)[
            *RTechLab ધ્યેય:* _"Technology Made Practical — Code, Commit & Ship. ભારતમાં નિર્મિત જેથી દરેક વિદ્યાર્થીને ₹2,200 જેવું પ્રીમિયમ જ્ઞાન માત્ર ₹22 માં મળે."_
          ]
        )
      ]
    )
  ]
)

#v(9pt)

// 4 SCANNABLE QR CODES
#box(
  width: 100%,
  fill: white,
  stroke: 0.7pt + ink-line,
  radius: 5pt,
  inset: (x: 10pt, y: 8pt),
  [
    #text(size: 8.6pt, weight: "bold", fill: ink)[સ્કેન કરો અને RTechLab સાથે જોડાઓ (ફ્રી લેબ્સ, ટૂલ્સ અને અપડેટ્સ)]
    #v(6pt)
    #grid(
      columns: (1fr, 1fr, 1fr, 1fr),
      gutter: 8pt,
      align: center,
      [
        #image("02_BRAND_ASSETS/qr_rahul_portfolio.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[RTechLab & Tools] \
        #link("https://rtechlab.vercel.app/tools")[#text(size: 7pt, fill: blue)[rtechlab.vercel.app/tools]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_youtube_rtechlab.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[YouTube Labs] \
        #link("https://www.youtube.com/@RTechLabOfficial")[#text(size: 7pt, fill: blue)[\@RTechLabOfficial]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_instagram_rtechlab.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[Instagram Reels] \
        #link("https://www.instagram.com/rtechlabofficial/")[#text(size: 7pt, fill: blue)[\@rtechlabofficial]]
      ],
      [
        #image("02_BRAND_ASSETS/qr_whatsapp_community.png", width: 23mm)
        #v(2pt)
        #text(size: 7.6pt, weight: "bold", fill: ink)[WhatsApp Channel] \
        #link("https://wa.me/917646892094")[#text(size: 7pt, fill: blue)[જોબ અને નોટ્સ એલર્ટ]]
      ]
    )
  ]
)

#v(9pt)

// WHATSAPP HELP DESK CTA
#box(
  width: 100%,
  fill: blue-soft,
  stroke: 0.9pt + blue,
  radius: 5pt,
  inset: (x: 10pt, y: 7pt),
  grid(
    columns: (auto, 1fr, auto),
    gutter: 9pt,
    align: (left + horizon, left + horizon, right + horizon),
    image("02_BRAND_ASSETS/whatsapp_logo.svg", width: 8.5mm),
    [
      #text(size: 8.8pt, weight: "bold", fill: ink)[RTechLab સ્ટુડન્ટ હેલ્પ ડેસ્ક અને કરિયર ગાઇડન્સ] \
      #text(size: 7.6pt, fill: ink-muted)[Git મર્જ કન્ફ્લિક્ટ, SSH સેટઅપ કે PR માં મદદ જોઈએ છે? WhatsApp પર મેસેજ કરો!]
    ],
    link("https://wa.me/917646892094")[
      #box(
        fill: blue,
        radius: 3.5pt,
        inset: (x: 9pt, y: 5pt),
        text(fill: white, weight: "bold", size: 8.5pt)[WhatsApp: +91 76468 92094]
      )
    ]
  )
)

'''


EDITIONS = [
    (
        "en",
        "git_github_cheat_sheet_22rs_en.typ",
        "Git-GitHub-Mastery-Quick-Desk-Cheat-Sheet-English.pdf",
        "RTechLab — Git & GitHub Mastery (English)",
        "Git & GitHub Mastery · English Edition",
        "Page",
        "of",
        build_english_body,
    ),
    (
        "hi",
        "git_github_cheat_sheet_22rs_hi.typ",
        "Git-GitHub-Mastery-Quick-Desk-Cheat-Sheet-Hindi.pdf",
        "RTechLab — Git & GitHub Mastery (Hindi)",
        "Git & GitHub Mastery · हिंदी संस्करण",
        "पेज",
        "/",
        build_hindi_body,
    ),
    (
        "gu",
        "git_github_cheat_sheet_22rs_gu.typ",
        "Git-GitHub-Mastery-Quick-Desk-Cheat-Sheet-Gujarati.pdf",
        "RTechLab — Git & GitHub Mastery (Gujarati)",
        "Git & GitHub Mastery · ગુજરાતી આવૃત્તિ",
        "પેજ",
        "/",
        build_gujarati_body,
    ),
]


def main() -> None:
    OUT_DIGITAL.mkdir(parents=True, exist_ok=True)
    OUT_PUBLIC.mkdir(parents=True, exist_ok=True)

    for lang_code, typ_name, pdf_name, doc_title, sub_tag, p_word, of_word, body_fn in EDITIONS:
        typ_path = SRC_DIR / typ_name
        pdf_digital = OUT_DIGITAL / pdf_name
        pdf_public = OUT_PUBLIC / pdf_name

        content = make_typst_preamble(lang_code, doc_title, sub_tag, p_word, of_word) + body_fn()
        typ_path.write_text(content, encoding="utf-8")

        subprocess.run(
            ["typst", "compile", "--root", str(ROOT), str(typ_path), str(pdf_digital)],
            check=True,
        )
        shutil.copy2(pdf_digital, pdf_public)
        print(f"Built {pdf_name} ({pdf_digital.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
