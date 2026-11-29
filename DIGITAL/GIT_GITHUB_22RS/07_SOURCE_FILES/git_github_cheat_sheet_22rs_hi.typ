#set document(
  title: "RTechLab — Git & GitHub Mastery (Hindi)",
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
      #set text(size: 8pt, fill: ink-muted, font: ("Nirmala UI", "Noto Sans Devanagari", "Segoe UI"))
      #grid(
        columns: (1fr, auto),
        align: (left + bottom, right + bottom),
        [#text(weight: "bold", fill: ink)[RTechLab] #text(fill: ink-line)[ · ] #text(fill: ink-muted)[Git & GitHub Mastery · हिंदी संस्करण]],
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
      #set text(size: 8pt, fill: ink-muted, font: ("Nirmala UI", "Noto Sans Devanagari", "Segoe UI"))
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [Git & GitHub Mastery · ₹22 Desk Edition],
        [#text(weight: "semibold", fill: ink)[पेज #p / 10]]
      )
    ]
  }
)

#set text(font: ("Nirmala UI", "Noto Sans Devanagari", "Segoe UI"), size: 10pt, fill: ink)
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

