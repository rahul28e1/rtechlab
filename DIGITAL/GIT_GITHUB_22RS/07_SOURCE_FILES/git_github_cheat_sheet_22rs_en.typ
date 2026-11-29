#set document(
  title: "RTechLab — Git & GitHub Mastery (English)",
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
  background: context {
    let p = counter(page).get().first()
    if p > 1 {
      place(
        center + horizon,
        rotate(
          -32deg,
          align(center)[
            #text(size: 56pt, weight: "bold", fill: rgb(15, 23, 42, 4%), tracking: 0.06em)[RTechLab]             #v(-6pt)
            #text(size: 14pt, weight: "semibold", fill: rgb(37, 99, 235, 5%), tracking: 0.14em)[rtechlab.com/notes · ₹22 Desk Edition]
          ]
        )
      )
    }
  },
  header-ascent: 4mm,
  footer-descent: 4mm,
  header: context {
    let p = counter(page).get().first()
    if p > 1 [
      #set text(size: 8pt, fill: ink-muted, font: ("Segoe UI", "Inter"))
      #grid(
        columns: (1fr, auto),
        align: (left + bottom, right + bottom),
        [#text(weight: "bold", fill: ink)[RTechLab] #text(fill: ink-line)[ · ] #text(fill: ink-muted)[Git & GitHub Mastery · English Edition]],
        [#text(fill: blue, weight: "semibold")[rtechlab.com/notes]]
      )
      #v(3pt)
      #line(length: 100%, stroke: 0.5pt + ink-line)
    ]
  },
  footer: context {
    let p = counter(page).get().first()
    if p > 1 [
      #line(length: 100%, stroke: 0.5pt + ink-line)
      #v(3pt)
      #set text(size: 8pt, fill: ink-muted, font: ("Segoe UI", "Inter"))
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [Git & GitHub Mastery · ₹22 Desk Edition],
        [#text(weight: "semibold", fill: ink)[Page #p of 10]]
      )
    ]
  }
)

#set text(font: ("Segoe UI", "Inter"), size: 10pt, fill: ink)
#set par(leading: 0.72em, justify: false)

// --- MINIMAL 2-COLOR EDITORIAL COMPONENTS ---
#let page-head(kicker, title, lead) = {
  text(size: 8.5pt, weight: "bold", fill: blue, tracking: 0.08em)[#upper(kicker)]
  v(3pt)
  text(size: 20pt, weight: "bold", fill: ink, tracking: -0.02em)[#title]
  v(4pt)
  text(size: 10.5pt, fill: ink-muted)[#lead]
  v(10pt)
  line(length: 100%, stroke: 1pt + ink)
  v(14pt)
}

#let h2-clean(title) = {
  v(10pt)
  grid(
    columns: (3pt, 1fr),
    gutter: 8pt,
    align: (left + horizon, left + horizon),
    rect(width: 3pt, height: 13pt, fill: blue, radius: 1pt),
    text(size: 12pt, weight: "bold", fill: ink)[#title]
  )
  v(7pt)
}

#let cmd(code) = {
  box(
    fill: blue-soft,
    stroke: 0.4pt + blue-border,
    inset: (x: 4.5pt, y: 1.8pt),
    radius: 2.5pt,
    text(font: "Consolas", size: 8.8pt, fill: blue, weight: "semibold")[#code]
  )
}

#let code-block(lines) = {
  box(
    width: 100%,
    fill: surface,
    stroke: (left: 2.5pt + blue, rest: 0.5pt + ink-line),
    radius: 3pt,
    inset: (x: 11pt, y: 9pt),
    text(font: "Consolas", size: 9pt, fill: ink, raw(lines, block: true))
  )
}

#let note-box(label, body) = {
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
}

#let clean-table(cols, headers, rows, fsize: 9.2pt, pad-y: 7pt) = {
  set text(size: fsize)
  table(
    columns: cols,
    inset: (x: 8pt, y: pad-y),
    stroke: (x: none, y: 0.5pt + ink-line),
    fill: (_, y) => if y == 0 { surface } else { white },
    ..headers.map(h => text(fill: ink, weight: "bold", size: fsize)[#h]),
    ..rows.flatten()
  )
}

#let flow-node(step, title, sub, active: false) = {
  box(
    width: 100%,
    fill: if active { blue-soft } else { white },
    stroke: if active { 1.2pt + blue } else { 0.8pt + ink },
    radius: 4pt,
    inset: (x: 8pt, y: 8pt),
    align(center)[
      #text(size: 7.5pt, weight: "bold", fill: blue)[#step]       #v(2pt)
      #text(size: 9.5pt, weight: "bold", fill: ink)[#title]       #v(2pt)
      #text(size: 8pt, fill: ink-muted)[#sub]
    ]
  )
}

#let flow-arrow(label) = {
  align(center + horizon)[
    #text(size: 7.5pt, font: "Consolas", weight: "semibold", fill: blue)[#label]     #text(size: 13pt, weight: "bold", fill: blue)[→]
  ]
}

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
        #link("https://rtechlab.com/tools")[#text(size: 7.2pt, fill: blue)[rtechlab.com/tools]]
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

