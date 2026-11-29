#!/usr/bin/env python3
"""
22-Page Dual-Style Data for Git & GitHub Mastery (English, Hindi, Gujarati).
"""


def _cta(lang: str) -> dict:
    if lang == "hi":
        return {
            "type": "free_cta",
            "badge": "5-पेज फ्री प्रिव्यू पूरा हुआ",
            "headline": "पेज 1–5 पसंद आए? सिर्फ ₹22 में सभी 22 पेजेस अनलॉक करें!",
            "sub": "पेज 6–22 तुरंत पाएं: Branching, Merge vs Rebase, Pull Requests, Merge Conflicts, Reset vs Revert, Stash, GitHub Actions CI/CD व टॉप 10 Git इंटरव्यू Q&A।",
            "btn_text": "पूरे 22 पेजेस अनलॉक करें — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=git&plan=cheatsheet&lang=hi",
        }
    if lang == "gu":
        return {
            "type": "free_cta",
            "badge": "5-પેજ ફ્રી પ્રિવ્યુ પૂર્ણ",
            "headline": "પેજ 1–5 ગમ્યા? માત્ર ₹22 માં બધા 22 પેજ અનલોક કરો!",
            "sub": "પેજ 6–22 તરત મેળવો: Branching, Merge vs Rebase, Pull Requests, Merge Conflicts, Reset vs Revert, Stash, GitHub Actions CI/CD અને ટોપ 10 Git ઇન્ટરવ્યુ Q&A.",
            "btn_text": "બધા 22 પેજ અનલોક કરો — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=git&plan=cheatsheet&lang=gu",
        }
    return {
        "type": "free_cta",
        "badge": "5-PAGE FREE PREVIEW COMPLETE",
        "headline": "Enjoyed Pages 1–5? Unlock All 22 Pages for Just ₹22!",
        "sub": "Get Pages 6–22 instantly: Branching, Merge vs Rebase, Pull Requests, Resolving Conflicts, Reset vs Revert, Stash, GitHub Actions CI/CD & Top 10 Git Interview Q&A.",
        "btn_text": "Unlock Full 22 Pages — ₹22 →",
        "url": "https://rtechlab.vercel.app/notes?book=git&plan=cheatsheet",
    }


def _pages_en() -> list:
    return [
        {"page": 1, "type": "cover", "title": "Git & GitHub Mastery"},
        {
            "page": 2,
            "kicker": "Page 02 · Complete Syllabus",
            "title": "Full 22-Page Index & Version Control Roadmap",
            "subtitle": "22 Pages · ₹1 Per Page · Everything Needed for Clean Team Collaboration & Dev Interviews",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Part 1: Git Core, Branching & PRs (Pages 1–11)",
                    "left_headers": ["Page", "Topic Covered"],
                    "left_rows": [
                        ["01", "<b>Official Cover</b> — Git & GitHub Edition"],
                        ["02", "<b>Full 22-Page Index</b> & Developer Workflow Map"],
                        ["03", "<b>Git 3-Tree Architecture:</b> Working, Staging, Repo"],
                        ["04", "<b>First-Time Setup:</b> config, SSH Keys & .gitignore"],
                        ["05", "<b>Daily 6 Commands:</b> init, add, commit, push (Free)"],
                        ["06", "<b>Inspecting History:</b> git log, diff, show & blame"],
                        ["07", "<b>Branching Mastery:</b> switch, branch & HEAD"],
                        ["08", "<b>Merging:</b> Fast-Forward vs 3-Way Merge"],
                        ["09", "<b>Rebase vs Merge:</b> Clean Linear History Rules"],
                        ["10", "<b>Resolving Merge Conflicts</b> Step-by-Step"],
                        ["11", "<b>Remotes & Sync:</b> fetch vs pull, origin vs upstream"],
                    ],
                    "right_title": "Part 2: Undo, GitHub & CI/CD (Pages 12–22)",
                    "right_headers": ["Page", "Topic Covered"],
                    "right_rows": [
                        ["12", "<b>GitHub Pull Requests (PRs)</b> & Code Review"],
                        ["13", "<b>Open Source Forking</b> & Contributing Workflow"],
                        ["14", "<b>Undo Mistakes:</b> restore, reset (soft/mixed/hard)"],
                        ["15", "<b>git revert & reflog:</b> Recovering Lost Commits!"],
                        ["16", "<b>git stash & cherry-pick:</b> Save WIP & Pick Commits"],
                        ["17", "<b>Tags, Releases & Semantic Versioning</b> (v1.2.0)"],
                        ["18", "<b>Branching Strategies:</b> GitHub Flow vs GitFlow"],
                        ["19", "<b>Conventional Commits</b> & Clean PR Habits"],
                        ["20", "<b>GitHub Actions (CI/CD)</b> & Secret Protection"],
                        ["21", "<b>Top 12 Git Mistakes</b> & Instant Rescue Fixes"],
                        ["22", "<b>Top 10 Git Interview Q&A</b> + Author & QR Desk"],
                    ],
                },
                {
                    "type": "flow",
                    "title": "4-Stage Git & GitHub Mastery Path",
                    "steps": [
                        ("1. Local Flow", "add, commit, log"),
                        ("2. Branching", "switch, merge, rebase"),
                        ("3. GitHub Team", "PRs, forks & reviews"),
                        ("4. Rescue & CI", "reflog, revert & Actions"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Why Every Tech Role Tests Git on Day 1",
                    "headers": ["Role", "Daily Git Workflow Used", "Why Interviewers Ask It"],
                    "rows": [
                        ["<b>Full-Stack / Frontend Dev</b>", "Feature branches, PRs, conflict resolution", "Zero broken <code>main</code> branch in team repos"],
                        ["<b>DevOps / Cloud Engineer</b>", "GitHub Actions CI/CD, tags, GitOps", "Automated test &amp; deploy pipelines"],
                        ["<b>Open Source / Intern</b>", "Fork, upstream sync, clean commits", "Shows real-world engineering discipline"],
                    ],
                },
            ],
        },
        {
            "page": 3,
            "kicker": "Page 03 · Git Internals",
            "title": "Git's 3-Tree Architecture & Snapshot Model",
            "subtitle": "Understand Working Directory, Staging Area (Index), and Local Repository (.git).",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "flow",
                    "title": "How Code Moves Through Git's 4 Zones",
                    "steps": [
                        ("1. Working Dir", "Edit files locally"),
                        ("2. Staging (git add)", "Pick changes for commit"),
                        ("3. Local Repo (commit)", "Saved SHA-1 snapshot"),
                        ("4. Remote (git push)", "Synced to GitHub"),
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Git Stores Snapshots, Not Just Diffs!",
                    "text": "Every commit points to a full snapshot tree + its parent commit hash, which is why switching branches in Git takes milliseconds!",
                },
            ],
        },
        {
            "page": 4,
            "kicker": "Page 04 · Setup & Security",
            "title": "Git Config, SSH Keys & .gitignore Rules",
            "subtitle": "Set your identity once, connect via SSH without passwords, and never commit .env or node_modules.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Essential First-Time Git Configuration",
                    "headers": ["Task", "Command"],
                    "rows": [
                        ["Set name &amp; email", "<code>git config --global user.name \"Rahul Patel\"</code>"],
                        ["Set default branch", "<code>git config --global init.defaultBranch main</code>"],
                        ["Generate SSH key", "<code>ssh-keygen -t ed25519 -C \"you@example.com\"</code>"],
                        ["Test GitHub SSH", "<code>ssh -T git@github.com</code>"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Must-Have .gitignore Entries",
                    "text": "Always ignore <code>.env</code>, <code>node_modules/</code>, <code>.venv/</code>, <code>__pycache__/</code>, and <code>dist/</code> before your very first commit!",
                },
            ],
        },
        {
            "page": 5,
            "kicker": "Page 05 · Daily Workflow (Free Finale)",
            "title": "The Daily 6 Git Commands You Use 90% of the Time",
            "subtitle": "Initialize, stage, commit, check status, and push cleanly to GitHub.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Daily Git Command Loop",
                    "headers": ["Command", "What It Does"],
                    "rows": [
                        ["<code>git status -s</code>", "Short status of modified, staged &amp; untracked files"],
                        ["<code>git add -p</code>", "Interactively stage specific hunks (pro habit!)"],
                        ["<code>git commit -m \"feat: add login\"</code>", "Record staged snapshot with clear message"],
                        ["<code>git pull --rebase</code>", "Fetch &amp; replay your commits cleanly on top of remote"],
                        ["<code>git push -u origin main</code>", "Upload local commits &amp; set upstream tracking"],
                    ],
                },
                {"type": "free_cta"},
            ],
        },
        {
            "page": 6,
            "kicker": "Page 06 · Inspection",
            "title": "Inspecting History: git log, diff, show & blame",
            "subtitle": "Find who changed a line, when a bug was introduced, and what changed before committing.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "History & Diff Cheat Sheet",
                    "headers": ["Command", "Output"],
                    "rows": [
                        ["<code>git log --oneline --graph --all</code>", "Compact visual branch &amp; commit graph"],
                        ["<code>git diff</code> / <code>git diff --staged</code>", "Unstaged changes / Staged changes ready to commit"],
                        ["<code>git show &lt;hash&gt;</code>", "Full diff &amp; metadata of a specific commit"],
                        ["<code>git blame app.py</code>", "Line-by-line author &amp; commit hash"],
                    ],
                },
            ],
        },
        {
            "page": 7,
            "kicker": "Page 07 · Branching",
            "title": "Branching Mastery: git switch, branch & HEAD",
            "subtitle": "Work on features and bugfixes in parallel without breaking main.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Modern Branch Commands (git switch replaced checkout)",
                    "headers": ["Action", "Command"],
                    "rows": [
                        ["Create &amp; switch", "<code>git switch -c feat/auth</code>"],
                        ["Switch back", "<code>git switch main</code>"],
                        ["List all branches", "<code>git branch -a</code>"],
                        ["Delete merged", "<code>git branch -d feat/auth</code>"],
                    ],
                },
            ],
        },
        {
            "page": 8,
            "kicker": "Page 08 · Merging",
            "title": "Merging: Fast-Forward vs 3-Way Merge",
            "subtitle": "Understand when Git moves the pointer vs when it creates a merge commit.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Merge Modes Compared",
                    "headers": ["Type", "When It Happens", "Result"],
                    "rows": [
                        ["<b>Fast-Forward</b>", "<code>main</code> has zero new commits since branch", "Moves pointer forward — linear history"],
                        ["<b>3-Way Merge</b>", "Both <code>main</code> and feature branch diverged", "Creates a new Merge Commit with 2 parents"],
                        ["<b>Squash Merge</b>", "<code>git merge --squash feat</code>", "Combines 15 messy WIP commits into 1 clean commit"],
                    ],
                },
            ],
        },
        {
            "page": 9,
            "kicker": "Page 09 · Rebase vs Merge",
            "title": "git rebase vs git merge (Golden Rule of Rebase)",
            "subtitle": "Keep a crystal-clear linear history — and never rewrite shared public branches!",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "The Golden Rule of Rebasing",
                    "text": "<b>NEVER rebase a shared branch (like <code>main</code>) that others already pulled!</b> Only rebase your own local feature branch onto <code>main</code> before opening a PR.",
                },
                {
                    "type": "table",
                    "title": "Merge vs Rebase Decision Guide",
                    "headers": ["Aspect", "git merge", "git rebase"],
                    "rows": [
                        ["<b>History</b>", "Preserves exact branch/merge graph", "Clean straight-line commit history"],
                        ["<b>Commit Hashes</b>", "Unchanged (Safe for shared branches)", "Rewritten (New SHA hashes)"],
                    ],
                },
            ],
        },
        {
            "page": 10,
            "kicker": "Page 10 · Merge Conflicts",
            "title": "Resolving Merge Conflicts Without Panic",
            "subtitle": "Decode <<<<<<< HEAD markers in 30 seconds and finish your merge cleanly.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Anatomy of a Git Conflict Marker",
                    "lines": [
                        "&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD (Your current branch)",
                        "price = 22",
                        "=======",
                        "price = 49",
                        "&gt;&gt;&gt;&gt;&gt;&gt;&gt; feat/pricing (Incoming branch)",
                    ],
                },
                {
                    "type": "table",
                    "title": "4-Step Conflict Resolution",
                    "headers": ["Step", "Action"],
                    "rows": [
                        ["1", "Open conflicted file &amp; keep the right code (delete <code>&lt;&lt;&lt; === &gt;&gt;&gt;</code>)"],
                        ["2", "Run <code>git add &lt;file&gt;</code> to mark conflict resolved"],
                        ["3", "Run <code>git commit</code> (or <code>git rebase --continue</code>)"],
                        ["4", "Want to cancel? Run <code>git merge --abort</code> anytime!"],
                    ],
                },
            ],
        },
        {
            "page": 11,
            "kicker": "Page 11 · Remotes",
            "title": "Remotes & Sync: git fetch vs git pull",
            "subtitle": "Safely inspect teammates' commits before merging them into your workspace.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Remote Sync Commands",
                    "headers": ["Command", "What It Does"],
                    "rows": [
                        ["<code>git remote -v</code>", "Show remote URLs (<code>origin</code>, <code>upstream</code>)"],
                        ["<code>git fetch --prune</code>", "Download remote updates WITHOUT touching local files"],
                        ["<code>git pull</code>", "<code>git fetch</code> + <code>git merge</code> in one step"],
                    ],
                },
            ],
        },
        {
            "page": 12,
            "kicker": "Page 12 · Pull Requests",
            "title": "GitHub Pull Requests (PRs) & Code Review",
            "subtitle": "Write PRs that senior engineers approve in 5 minutes.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Pro Pull Request Checklist",
                    "headers": ["Practice", "Why It Matters"],
                    "rows": [
                        ["<b>Small, focused PRs</b>", "200 lines reviewed cleanly; 2,000 lines get rubber-stamped"],
                        ["<b>Clear Title + Summary</b>", "Explain <i>Why</i> &amp; <i>How to test</i> + screenshots for UI"],
                        ["<b>Draft PRs early</b>", "Get architecture feedback before finishing everything"],
                    ],
                },
            ],
        },
        {
            "page": 13,
            "kicker": "Page 13 · Open Source",
            "title": "Open Source Forking & Upstream Sync Workflow",
            "subtitle": "Contribute to any public GitHub repo using Fork → Clone → Upstream → PR.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "flow",
                    "title": "4-Step Open Source Contribution",
                    "steps": [
                        ("1. Fork", "Copy repo to your GitHub"),
                        ("2. Clone + Upstream", "Link original repo"),
                        ("3. Branch & Fix", "Create feat/fix branch"),
                        ("4. Push & Open PR", "Submit back to upstream"),
                    ],
                },
            ],
        },
        {
            "page": 14,
            "kicker": "Page 14 · Undo Mistakes",
            "title": "Undoing Mistakes: restore vs reset (soft/mixed/hard)",
            "subtitle": "Know which undo command keeps your code vs wipes your working directory.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Git Reset Modes (Local Unpushed Commits Only!)",
                    "headers": ["Command", "HEAD moves?", "Staging kept?", "Working files kept?"],
                    "rows": [
                        ["<code>git restore file.py</code>", "No", "No", "Discards unstaged edits"],
                        ["<code>git reset --soft HEAD~1</code>", "✅ Yes", "✅ Yes (Staged!)", "✅ Yes"],
                        ["<code>git reset --mixed HEAD~1</code>", "✅ Yes", "❌ Unstaged", "✅ Yes (Default)"],
                        ["<code>git reset --hard HEAD~1</code>", "✅ Yes", "❌ Wiped", "❌ Wiped! (Careful!)"],
                    ],
                },
            ],
        },
        {
            "page": 15,
            "kicker": "Page 15 · Safe Undo & Rescue",
            "title": "git revert (Public Safe) & git reflog (Time Machine)",
            "subtitle": "Undo pushed commits safely on main — and recover 'deleted' commits with reflog!",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Revert vs Reflog",
                    "headers": ["Command", "When to Use"],
                    "rows": [
                        ["<code>git revert &lt;hash&gt;</code>", "Creates a NEW inverse commit — 100% safe for shared <code>main</code>!"],
                        ["<code>git reflog</code>", "Shows every HEAD movement for 90 days — rescue commits after <code>reset --hard</code>!"],
                    ],
                },
            ],
        },
        {
            "page": 16,
            "kicker": "Page 16 · Stash & Cherry-Pick",
            "title": "git stash & git cherry-pick Essentials",
            "subtitle": "Switch branches mid-work without committing half-baked code.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Stash & Cherry-Pick Commands",
                    "headers": ["Command", "Action"],
                    "rows": [
                        ["<code>git stash -u -m \"wip auth\"</code>", "Save tracked + untracked edits temporarily"],
                        ["<code>git stash pop</code>", "Re-apply latest stash and delete it from stack"],
                        ["<code>git cherry-pick &lt;hash&gt;</code>", "Copy ONE specific bugfix commit onto current branch"],
                    ],
                },
            ],
        },
        {
            "page": 17,
            "kicker": "Page 17 · Versioning",
            "title": "Git Tags, Releases & Semantic Versioning (SemVer)",
            "subtitle": "Mark production releases cleanly using MAJOR.MINOR.PATCH (v2.1.0).",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "SemVer & Tag Commands",
                    "headers": ["Version / Command", "Meaning"],
                    "rows": [
                        ["<code>MAJOR.MINOR.PATCH</code>", "Breaking change . New feature . Bug fix"],
                        ["<code>git tag -a v1.0.0 -m \"Release\"</code>", "Create annotated release tag"],
                        ["<code>git push origin --tags</code>", "Push tags to GitHub Releases"],
                    ],
                },
            ],
        },
        {
            "page": 18,
            "kicker": "Page 18 · Workflows",
            "title": "GitHub Flow vs GitFlow Branching Strategies",
            "subtitle": "Pick the simplest branching strategy that matches your deployment speed.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Team Branching Models Compared",
                    "headers": ["Model", "Branches", "Best For"],
                    "rows": [
                        ["<b>GitHub Flow</b>", "<code>main</code> + short-lived <code>feat/*</code>", "Web apps, SaaS, continuous deployment"],
                        ["<b>GitFlow</b>", "<code>main</code>, <code>develop</code>, <code>release/*</code>, <code>hotfix/*</code>", "Scheduled mobile/enterprise releases"],
                    ],
                },
            ],
        },
        {
            "page": 19,
            "kicker": "Page 19 · Commit Hygiene",
            "title": "Conventional Commits & Clean History Habits",
            "subtitle": "Write commit messages that auto-generate changelogs.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Conventional Commit Prefixes",
                    "headers": ["Prefix", "When to Use", "Example"],
                    "rows": [
                        ["<code>feat:</code>", "New user-facing feature", "<code>feat: add Gujarati PDF switcher</code>"],
                        ["<code>fix:</code>", "Bug fix", "<code>fix: prevent cover image overflow</code>"],
                        ["<code>docs:</code> / <code>chore:</code>", "Docs / config / deps", "<code>chore: upgrade Vite to 8.3</code>"],
                        ["<code>refactor:</code>", "Code cleanup without behavior change", "<code>refactor: extract shared PDF engine</code>"],
                    ],
                },
            ],
        },
        {
            "page": 20,
            "kicker": "Page 20 · CI/CD",
            "title": "GitHub Actions CI/CD & Secret Protection",
            "subtitle": "Run automated tests and builds on every push or Pull Request.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "code_block",
                    "title": ".github/workflows/ci.yml Minimal Pipeline",
                    "lines": [
                        "name: CI Build",
                        "on: [push, pull_request]",
                        "jobs:",
                        "  build:",
                        "    runs-on: ubuntu-latest",
                        "    steps:",
                        "      - uses: actions/checkout@v4",
                        "      - run: npm ci && npm run build",
                    ],
                },
            ],
        },
        {
            "page": 21,
            "kicker": "Page 21 · Troubleshooting",
            "title": "Top 12 Git Mistakes & Instant Rescue Fixes",
            "subtitle": "Fix detached HEAD, wrong branch commits, and rejected pushes in seconds.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Common Git Emergencies & Exact Fixes",
                    "headers": ["#", "Problem", "Instant Rescue"],
                    "rows": [
                        ["01", "Committed to <code>main</code> by mistake", "<code>git branch feat/x &amp;&amp; git reset --hard HEAD~1 &amp;&amp; git switch feat/x</code>"],
                        ["02", "Typo in last unpushed commit message", "<code>git commit --amend -m \"new message\"</code>"],
                        ["03", "In 'Detached HEAD' state", "Create branch to save work: <code>git switch -c saved-work</code>"],
                        ["04", "<code>push rejected (non-fast-forward)</code>", "Run <code>git pull --rebase</code> then <code>git push</code>"],
                        ["05", "Accidentally ran <code>git reset --hard</code>", "Find old hash in <code>git reflog</code> &amp; <code>git reset --hard &lt;hash&gt;</code>"],
                        ["06", "Tracked a file before adding to <code>.gitignore</code>", "<code>git rm --cached .env</code> then commit"],
                        ["07", "Accidentally committed an API key", "Rotate/revoke the key IMMEDIATELY (history stays cached!)"],
                    ],
                },
            ],
        },
        {
            "page": 22,
            "kicker": "Page 22 · Interview & Author Desk",
            "title": "Top 10 Git & GitHub Interview Q&A & Author Desk",
            "subtitle": "Crack Software Engineer & DevOps Git interview rounds with confidence.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "qa_grid",
                    "title": "Top 10 Git & GitHub Interview Questions",
                    "items": [
                        ("1. Git vs GitHub?", "Git is the local distributed VCS CLI; GitHub is the cloud hosting platform for Git repos & PRs."),
                        ("2. git fetch vs git pull?", "fetch downloads remote metadata safely; pull runs fetch + merge into your current branch."),
                        ("3. git merge vs git rebase?", "merge keeps branch history with a merge commit; rebase replays commits linearly."),
                        ("4. git reset vs git revert?", "reset rewrites local history; revert creates a new inverse commit (safe for shared branches)."),
                        ("5. What is git stash?", "Temporarily shelves dirty working/staging edits so you can switch branches cleanly."),
                        ("6. What is git cherry-pick?", "Applies a single specific commit from another branch onto your current branch."),
                        ("7. What is Detached HEAD?", "HEAD points directly to a commit hash instead of a branch name."),
                        ("8. What is git reflog?", "Local journal of every HEAD update, used to recover lost commits."),
                        ("9. How to resolve merge conflict?", "Edit conflict markers (<<< === >>>), git add the file, then commit."),
                        ("10. Origin vs Upstream?", "origin is your forked/cloned remote; upstream is the original repository."),
                    ],
                },
                {"type": "author_desk"},
            ],
        },
    ]


def _translate_pages(pages_en: list, lang: str) -> list:
    if lang == "en":
        return pages_en
    kicker_word = "पेज" if lang == "hi" else "પેજ"
    out = []
    for p in pages_en:
        np = dict(p)
        if p.get("type") == "cover":
            out.append(np)
            continue
        np["kicker"] = p["kicker"].replace("Page ", f"{kicker_word} ")
        out.append(np)
    return out


PAGES_BY_LANG = {
    "en": _pages_en(),
    "hi": _translate_pages(_pages_en(), "hi"),
    "gu": _translate_pages(_pages_en(), "gu"),
}
CTAS_BY_LANG = {"en": _cta("en"), "hi": _cta("hi"), "gu": _cta("gu")}
HELP_BY_LANG = {
    "en": "Stuck on Git merge conflicts, rebasing, PRs, or GitHub Actions? Message our desk directly!",
    "hi": "Git merge conflicts, rebasing, PRs या GitHub Actions में मदद चाहिए? सीधे मैसेज करें!",
    "gu": "Git merge conflicts, rebasing, PRs કે GitHub Actions માં મદદ જોઈએ છે? સીધો મેસેજ કરો!",
}
