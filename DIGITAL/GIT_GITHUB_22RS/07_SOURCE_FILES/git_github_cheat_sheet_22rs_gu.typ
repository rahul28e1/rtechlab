#set document(
  title: "RTechLab — Git & GitHub Mastery (Gujarati)",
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
      #set text(size: 8pt, fill: ink-muted, font: ("Nirmala UI", "Noto Sans Gujarati", "Segoe UI"))
      #grid(
        columns: (1fr, auto),
        align: (left + bottom, right + bottom),
        [#text(weight: "bold", fill: ink)[RTechLab] #text(fill: ink-line)[ · ] #text(fill: ink-muted)[Git & GitHub Mastery · ગુજરાતી આવૃત્તિ]],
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
      #set text(size: 8pt, fill: ink-muted, font: ("Nirmala UI", "Noto Sans Gujarati", "Segoe UI"))
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [Git & GitHub Mastery · ₹22 Desk Edition],
        [#text(weight: "semibold", fill: ink)[પેજ #p / 10]]
      )
    ]
  }
)

#set text(font: ("Nirmala UI", "Noto Sans Gujarati", "Segoe UI"), size: 10pt, fill: ink)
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
        #link("https://rtechlab.com/tools")[#text(size: 7pt, fill: blue)[rtechlab.com/tools]]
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

