import React, { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useLocation } from 'react-router';
import { TOOLS } from '../../src/data/toolCatalog';

const CATEGORIES_META = [
  { id: 'all', en: 'All Subjects (8)', hi: 'सभी विषय (8)', icon: '✨' },
  { id: 'accounting', en: 'Accounting & Office', hi: 'अकाउंटिंग व ऑफिस', icon: '💼' },
  { id: 'networking', en: 'Networking & Cyber', hi: 'नेटवर्किंग व साइबर', icon: '🌐' },
  { id: 'coding', en: 'Coding & AI', hi: 'कोडिंग व AI', icon: '💻' },
];

const SUBJECTS_22 = [
  {
    id: 'tally',
    category: 'accounting',
    title: 'Tally Prime 2027',
    titleHi: 'Tally Prime 2027 (GST व TDS)',
    badge: 'Tally Certified Trainer (TCT)',
    folder: 'tally22',
    tag2: 'p11',
    label2: 'Page 11 · GST Invoice & E-Way Bill',
    prefix: 'Tally-Prime',
    cover: '/images/covers/tally-22-cover.jpg',
    accent: 'amber',
    bullets: [
      'Full 22-Page Index, 28 Groups & 24 Vouchers',
      'GST Invoice, Cheque BRS & TDS 26Q Matrix',
      '5-Page Free Preview · Minimalist & Handwritten',
    ],
    bulletsHi: [
      'पूरा 22-पेज इंडेक्स, 28 ग्रुप्स व 24 वाउचर्स',
      'GST इनवॉइस, चेक BRS व TDS 26Q मैट्रिक्स',
      '5-पेज फ्री प्रिव्यू · दोनों स्टाइल्स में',
    ],
    tools: ['cbic-gst-rates', 'gst-calculator', 'tally-vouchers', 'tds-calculator'],
    quizTo: '/quiz/tally',
    quizLabel: 'Tally & Accounting Quiz',
    quizLabelHi: 'Tally व अकाउंटिंग क्विज़',
  },
  {
    id: 'office-365',
    category: 'accounting',
    title: 'Microsoft Office 365',
    titleHi: 'Microsoft Office 365 एंटरप्राइज',
    badge: 'Word · Excel · PPT · Copilot',
    folder: 'o365_22',
    tag2: 'p10',
    label2: 'Page 10 · Dynamic Arrays (FILTER/SORT)',
    prefix: 'Office-365',
    cover: '/images/covers/office-22-cover.jpg',
    accent: 'sky',
    bullets: [
      '150+ Numbered Shortcuts across Word, Excel & PPT',
      'XLOOKUP, Dynamic Arrays, Power Query & MIS',
      'Copilot AI Prompts + Top 10 Interview Q&A',
    ],
    bulletsHi: [
      'Word, Excel व PPT के 150+ नंबर वाले शॉर्टकट्स',
      'XLOOKUP, Dynamic Arrays, Power Query व MIS',
      'Copilot AI प्रॉम्प्ट्स + टॉप 10 इंटरव्यू Q&A',
    ],
    tools: ['office-toolkit', 'vlookup-converter', 'date-calculator', 'csv-json'],
    quizTo: '/quiz/office-365',
    quizLabel: 'Office 365 & Excel Quiz',
    quizLabelHi: 'Office 365 व Excel क्विज़',
  },
  {
    id: 'ccna',
    category: 'networking',
    title: 'Cisco CCNA 200-301',
    titleHi: 'Cisco CCNA 200-301 व नेटवर्किंग',
    badge: 'OSI · Subnetting · OSPF · BGP',
    folder: 'ccna_22',
    tag2: 'p6',
    label2: 'Page 6 · CIDR Subnetting Table',
    prefix: 'Cisco-CCNA-200-301',
    cover: '/images/covers/ccna-22-cover.jpg',
    accent: 'cyan',
    bullets: [
      'OSI & TCP/IP Layers + IPv4/IPv6 Header Guide',
      'CIDR / VLSM Subnetting Table & Wildcard Masks',
      'VLANs, STP, OSPF, ACLs, NAT & Top 10 Q&A',
    ],
    bulletsHi: [
      'OSI व TCP/IP लेयर्स + IPv4/IPv6 गाइड',
      'CIDR / VLSM सबनेटिंग टेबल व वाइल्डकार्ड मास्क',
      'VLANs, STP, OSPF, ACLs, NAT व टॉप 10 Q&A',
    ],
    tools: ['subnet-calculator', 'dns-lookup', 'port-reference', 'cidr-netmask', 'protocol-explorer'],
    quizTo: '/quiz/ccna',
    quizLabel: 'CCNA Networking Quiz',
    quizLabelHi: 'CCNA नेटवर्किंग क्विज़',
  },
  {
    id: 'linux',
    category: 'networking',
    title: 'Linux & Shell Mastery',
    titleHi: 'Linux व Shell मास्टरी',
    badge: '14 Modules · Bash · systemd',
    folder: 'linux_22',
    tag2: 'p10',
    label2: 'Page 10 · awk, sed, cut & Pipes',
    prefix: 'Linux-Shell-Mastery',
    cover: '/images/covers/linux-22-cover.jpg',
    accent: 'emerald',
    bullets: [
      'FHS Directory Tree, chmod/chown & ACLs',
      'grep, awk, sed Pipelines, Bash & Cron Jobs',
      'systemd, UFW/Firewalld, SSH Keys & Docker',
    ],
    bulletsHi: [
      'FHS डायरेक्टरी ट्री, chmod/chown व ACLs',
      'grep, awk, sed पाइपलाइन्स, Bash व Cron',
      'systemd, UFW/Firewalld, SSH Keys व Docker',
    ],
    tools: ['linux-terminal', 'chmod-calculator', 'cron-builder', 'linux-cheatsheet', 'systemd-unit'],
    quizTo: '/quiz/linux',
    quizLabel: 'Linux & Shell Quiz',
    quizLabelHi: 'Linux व Shell क्विज़',
  },
  {
    id: 'hacking',
    category: 'networking',
    title: 'Ethical Hacking & Security',
    titleHi: 'Ethical Hacking व साइबर सुरक्षा',
    badge: 'CEH · Nmap · OWASP · MITRE',
    folder: 'hacking_22',
    tag2: 'p10',
    label2: 'Page 10 · SQL Injection & Defense',
    prefix: 'Ethical-Hacking-Security',
    cover: '/images/covers/eh-22-cover.jpg',
    accent: 'rose',
    bullets: [
      '5 Phases, CIA Triad, AAA & Cyber Kill Chain',
      'Nmap Flags, Enumeration, Wireshark & MITM',
      'OWASP Top 10, SQLi/XSS & IT Act 2000 India',
    ],
    bulletsHi: [
      '5 फेज़, CIA ट्रायड, AAA व Cyber Kill Chain',
      'Nmap फ्लैग्स, एन्यूमरेशन, Wireshark व MITM',
      'OWASP Top 10, SQLi/XSS व IT Act 2000 India',
    ],
    tools: ['nmap-builder', 'port-analyzer', 'domain-inspector', 'jwt-decoder', 'hash-generator'],
    quizTo: '/quiz/cybersecurity',
    quizLabel: 'Cyber Security Quiz',
    quizLabelHi: 'साइबर सुरक्षा क्विज़',
  },
  {
    id: 'python',
    category: 'coding',
    title: 'Python & Automation',
    titleHi: 'Python प्रोग्रामिंग व ऑटोमेशन',
    badge: 'Core · OOP · Pandas · FastAPI',
    folder: 'python_22',
    tag2: 'p10',
    label2: 'Page 10 · Standard Library Power',
    prefix: 'Python-Programming-Automation',
    cover: '/images/covers/python-22-cover.jpg',
    accent: 'yellow',
    bullets: [
      'Data Structures, Comprehensions, OOP & Decorators',
      'File I/O, JSON, CSV, Excel & Web Scraping',
      'FastAPI, Async, Pandas & Top 10 Interview Q&A',
    ],
    bulletsHi: [
      'डेटा स्ट्रक्चर्स, OOP, फाइल I/O व डेकोरेटर्स',
      'JSON, CSV, Excel ऑटोमेशन व वेब स्क्रैपिंग',
      'FastAPI, Async, Pandas व टॉप 10 इंटरव्यू Q&A',
    ],
    tools: ['regex-tester', 'json-formatter', 'csv-json', 'cron-builder', 'typing-test'],
    quizTo: '/quiz/python',
    quizLabel: 'Python Coding Quiz',
    quizLabelHi: 'Python कोडिंग क्विज़',
  },
  {
    id: 'git',
    category: 'coding',
    title: 'Git & GitHub Mastery',
    titleHi: 'Git व GitHub मास्टरी',
    badge: 'Branching · PRs · CI/CD',
    folder: 'git_22',
    tag2: 'p10',
    label2: 'Page 10 · Resolving Merge Conflicts',
    prefix: 'Git-GitHub-Mastery',
    cover: '/images/covers/git-22-cover.jpg',
    accent: 'orange',
    bullets: [
      '3-Tree Architecture, SSH Keys & Daily Git Flow',
      'Branching, Merge vs Rebase & Conflict Resolution',
      'Reset/Revert/Reflog, Open-Source PRs & Actions',
    ],
    bulletsHi: [
      '3-Tree आर्किटेक्चर, SSH कीज़ व डेली Git फ्लो',
      'ब्रांचिंग, Merge बनाम Rebase व कॉन्फ्लिक्ट्स',
      'Reset/Revert/Reflog, Open-Source PRs व CI/CD',
    ],
    tools: ['linux-terminal', 'regex-tester', 'json-formatter', 'cron-builder', 'typing-test'],
    quizTo: '/quiz/git',
    quizLabel: 'Git & DevOps Quiz',
    quizLabelHi: 'Git व DevOps क्विज़',
  },
  {
    id: 'ai',
    category: 'coding',
    title: 'AI Prompt Engineering',
    titleHi: 'AI प्रॉम्प्ट इंजीनियरिंग व GenAI',
    badge: 'Frameworks · RAG · Agents · MCP',
    folder: 'ai_22',
    tag2: 'p10',
    label2: 'Page 10 · Excel & SQL AI Prompts',
    prefix: 'AI-Prompt-Engineering',
    cover: '/images/covers/ai-22-cover.jpg',
    accent: 'violet',
    bullets: [
      'RTF, CO-STAR, Few-Shot & Chain-of-Thought Frameworks',
      'Copy-Paste Prompts for Coding, Excel & Study',
      'RAG, Vector DBs, AI Agents, MCP & OWASP LLM',
    ],
    bulletsHi: [
      'RTF, CO-STAR, Few-Shot व CoT प्रॉम्प्ट फ्रेमवर्क',
      'कोडिंग, Excel व पढ़ाई के कॉपी-पेस्ट प्रॉम्प्ट्स',
      'RAG, Vector DBs, AI Agents, MCP व OWASP LLM',
    ],
    tools: ['ai-token-calculator', 'rag-chunk-planner', 'context-window', 'json-formatter', 'regex-tester'],
    quizTo: '/quiz/ai',
    quizLabel: 'AI & Prompting Quiz',
    quizLabelHi: 'AI व प्रॉम्प्टिंग क्विज़',
  },
];

export function InteractiveNotesStudio({
  isHindi = false,
  onBuy22,
  onOpenCover,
  onWatchReel,
  defaultLang = 'en',
}) {
  const location = useLocation();
  const [activeCategory, setActiveCategory] = useState('all');
  const [selectedId, setSelectedId] = useState('tally');
  const [styleChoice, setStyleChoice] = useState('minimalist');
  const [langChoice, setLangChoice] = useState(defaultLang);
  const [previewPage, setPreviewPage] = useState(1); // 1 to 5 (exact 5-page free PDF)
  const [slideDir, setSlideDir] = useState('next'); // 'next' | 'prev' for Apple slide effect
  const stripRef = useRef(null);

  useEffect(() => {
    const params = new URLSearchParams(location.search);
    const book = params.get('book');
    const style = params.get('style');
    const lang = params.get('lang');
    if (book && SUBJECTS_22.some((s) => s.id === book)) {
      setActiveCategory('all');
      setSelectedId(book);
      setPreviewPage(1);
    }
    if (style === 'handwritten' || style === 'minimalist') setStyleChoice(style);
    if (lang === 'en' || lang === 'hi' || lang === 'gu') setLangChoice(lang);
  }, [location.search]);

  const filteredSubjects = useMemo(() => {
    if (activeCategory === 'all') return SUBJECTS_22;
    return SUBJECTS_22.filter((s) => s.category === activeCategory);
  }, [activeCategory]);

  const activeSub = useMemo(() => {
    return filteredSubjects.find((s) => s.id === selectedId) || filteredSubjects[0] || SUBJECTS_22[0];
  }, [filteredSubjects, selectedId]);

  const handleSelectCategory = (catId) => {
    setActiveCategory(catId);
    const list = catId === 'all' ? SUBJECTS_22 : SUBJECTS_22.filter((s) => s.category === catId);
    if (list.length > 0 && !list.some((s) => s.id === selectedId)) {
      setSlideDir('next');
      setSelectedId(list[0].id);
      setPreviewPage(1);
    }
  };

  const handleSelectSubject = (subId, idx) => {
    const oldIdx = filteredSubjects.findIndex((s) => s.id === selectedId);
    if (typeof idx === 'number' && oldIdx !== -1) {
      setSlideDir(idx >= oldIdx ? 'next' : 'prev');
    }
    setSelectedId(subId);
    setPreviewPage(1);
    if (stripRef.current && typeof idx === 'number') {
      const btn = stripRef.current.children[idx];
      if (btn) btn.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
    }
  };

  const scrollStripBy = (delta) => {
    if (stripRef.current) {
      stripRef.current.scrollBy({ left: delta, behavior: 'smooth' });
    }
  };

  const changePreviewPage = (nextPg) => {
    const clamped = Math.max(1, Math.min(5, nextPg));
    if (clamped === previewPage) return;
    setSlideDir(clamped > previewPage ? 'next' : 'prev');
    setPreviewPage(clamped);
  };

  const stylePrefix = styleChoice === 'minimalist' ? 'min' : 'hw';
  const styleLabel = styleChoice === 'minimalist' ? 'Minimalist' : 'Handwritten';
  const langLabel = langChoice === 'hi' ? 'Hindi' : langChoice === 'gu' ? 'Gujarati' : 'English';

  const previewImgSrc = `/previews/${activeSub.folder}/5p/${langChoice}/${stylePrefix}-p${previewPage}.jpg`;

  const freePdfHref = `/downloads/${activeSub.prefix}-5Page-Free-Preview-${styleLabel}-${langLabel}.pdf`;

  const relatedTools = useMemo(() => {
    return activeSub.tools
      .map((slug) => TOOLS.find((t) => t.slug === slug))
      .filter(Boolean);
  }, [activeSub]);

  return (
    <div id="store-22" className="mb-14 scroll-mt-20 max-w-7xl mx-auto">
      {/* Studio Brand Header + Single-Row Centered Category Filter */}
      <div className="flex flex-col items-center text-center gap-3.5 mb-6">
        <div className="flex flex-wrap items-center justify-center gap-2">
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/[0.04] border border-white/10 text-xs font-mono text-zinc-300 font-medium whitespace-nowrap">
            RTechLab® Desk Studio · ₹22 (₹1/Page)
          </span>
          <button
            type="button"
            onClick={onWatchReel}
            className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/[0.04] hover:bg-white/[0.08] border border-white/10 text-xs font-mono text-zinc-300 hover:text-white font-medium transition-all cursor-pointer active:scale-95 whitespace-nowrap"
          >
            <span>▶ {isHindi ? '55s रील देखें' : 'Watch 55s Reel'}</span>
          </button>
        </div>

        {/* Centered Single-Row Segmented Category Bar (Apple Frosted Glass) */}
        <div className="inline-flex flex-wrap items-center justify-center gap-1.5 p-1.5 rounded-2xl apple-glass">
          {CATEGORIES_META.map((cat) => {
            const active = activeCategory === cat.id;
            return (
              <button
                key={cat.id}
                type="button"
                onClick={() => handleSelectCategory(cat.id)}
                className={`px-3.5 py-2 rounded-xl text-xs sm:text-sm font-semibold transition-all duration-300 cursor-pointer flex items-center gap-1.5 whitespace-nowrap ${
                  active
                    ? 'bg-white text-black shadow-md scale-[1.01]'
                    : 'text-zinc-400 hover:bg-white/[0.06] hover:text-white'
                }`}
              >
                <span>{cat.icon}</span>
                <span>{isHindi ? cat.hi : cat.en}</span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Apple-Style Frosted Subject Slide Carousel with Transparent Edge Fades & Nav Arrows */}
      <div className="relative group mb-6">
        {filteredSubjects.length > 3 && (
          <>
            <button
              type="button"
              onClick={() => scrollStripBy(-320)}
              aria-label="Slide subjects left"
              className="hidden md:flex items-center justify-center w-9 h-9 rounded-full apple-glass text-white/80 hover:text-white hover:bg-white/[0.12] transition-all cursor-pointer active:scale-95 absolute -left-3 top-1/2 -translate-y-1/2 z-20"
            >
              ‹
            </button>
            <button
              type="button"
              onClick={() => scrollStripBy(320)}
              aria-label="Slide subjects right"
              className="hidden md:flex items-center justify-center w-9 h-9 rounded-full apple-glass text-white/80 hover:text-white hover:bg-white/[0.12] transition-all cursor-pointer active:scale-95 absolute -right-3 top-1/2 -translate-y-1/2 z-20"
            >
              ›
            </button>
          </>
        )}

        <div
          ref={stripRef}
          className="flex items-center gap-3 overflow-x-auto py-1 px-4 sm:px-6 scrollbar-none scroll-smooth snap-x snap-mandatory apple-strip-mask"
        >
          {filteredSubjects.map((sub, idx) => {
            const isSelected = activeSub.id === sub.id;
            return (
              <button
                key={sub.id}
                type="button"
                onClick={() => handleSelectSubject(sub.id, idx)}
                className={`shrink-0 snap-center flex items-center gap-3 px-4 py-2.5 rounded-2xl transition-all duration-300 cursor-pointer text-left backdrop-blur-xl ${
                  isSelected
                    ? 'bg-white/[0.11] border border-white/40 shadow-[inset_0_1px_0_rgba(255,255,255,0.18),0_12px_30px_rgba(0,0,0,0.45)] -translate-y-0.5'
                    : 'apple-glass-card hover:bg-white/[0.06] hover:border-white/20 hover:-translate-y-0.5'
                }`}
              >
                <img
                  src={sub.cover}
                  alt={sub.title}
                  className="w-9 h-12 rounded-lg object-cover border border-white/15 shrink-0"
                />
                <div>
                  <div className={`text-xs sm:text-sm font-semibold leading-tight whitespace-nowrap ${isSelected ? 'text-white' : 'text-zinc-300'}`}>
                    {isHindi ? sub.titleHi : sub.title}
                  </div>
                  <div className="text-[10px] font-mono text-zinc-400 mt-0.5 whitespace-nowrap">
                    ₹22 · 22 Pages · EN/HI/GU
                  </div>
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* SPLIT WORKSPACE: LEFT = Notes Details & Checkout | RIGHT = Live 5-Page Preview */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
        {/* LEFT PANEL: Selected Note Details, Style/Language & Checkout */}
        <div
          key={`left-${activeSub.id}`}
          className="lg:col-span-5 rounded-3xl apple-glass p-6 sm:p-7 flex flex-col justify-between animate-apple-swap"
        >
          <div>
            {/* RTechLab Official Header */}
            <div className="flex items-center justify-between gap-2 mb-4 pb-3 border-b border-white/[0.08]">
              <div className="flex items-center gap-2">
                <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                <span className="text-[11px] font-mono uppercase tracking-wider text-zinc-300 font-semibold">
                  RTechLab® Verified Edition
                </span>
              </div>
              <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-white/[0.05] text-zinc-400 border border-white/[0.08]">
                {activeSub.badge}
              </span>
            </div>

            {/* Cover Thumb + Title */}
            <div className="flex items-start gap-4 mb-5">
              <button
                type="button"
                onClick={() =>
                  onOpenCover({
                    title: `${activeSub.title} — 22-Page Desk Reference`,
                    image: activeSub.cover,
                    subtitle: '22 Pages · Minimalist & Handwritten Editions',
                  })
                }
                className="shrink-0 group relative cursor-pointer"
                title="Zoom Cover"
              >
                <img
                  src={activeSub.cover}
                  alt={activeSub.title}
                  className="w-20 h-28 rounded-xl object-cover border border-white/15 shadow-lg group-hover:scale-[1.03] transition-transform"
                />
                <span className="absolute bottom-1 right-1 text-[9px] font-mono px-1.5 py-0.5 rounded bg-black/80 text-zinc-200 border border-white/15">
                  🔍
                </span>
              </button>
              <div>
                <h3 className="text-xl sm:text-2xl font-bold text-white tracking-tight leading-snug">
                  {isHindi ? activeSub.titleHi : activeSub.title}
                </h3>
                <p className="text-xs text-zinc-400 mt-1">
                  {isHindi
                    ? '22-पेज प्रिंटेबल डेस्क रेफरेंस · राहुल पटेल (10+ Yrs Exp)'
                    : '22-Page Printable Desk Reference · By Rahul Patel (10+ Yrs Exp)'}
                </p>
                <div className="flex items-baseline gap-2 mt-2.5">
                  <span className="text-3xl font-extrabold text-white">₹22</span>
                  <span className="text-xs font-mono text-zinc-500 line-through">₹99</span>
                  <span className="text-[10px] font-mono text-emerald-400 font-semibold bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                    ₹1 / PAGE
                  </span>
                </div>
              </div>
            </div>

            {/* Key Highlights */}
            <ul className="space-y-2 mb-5 text-xs sm:text-sm text-zinc-300 bg-white/[0.02] border border-white/[0.06] rounded-2xl p-4">
              {(isHindi ? activeSub.bulletsHi : activeSub.bullets).map((b, idx) => (
                <li key={idx} className="flex items-start gap-2">
                  <span className="text-zinc-400 font-bold mt-0.5">✓</span>
                  <span>{b}</span>
                </li>
              ))}
            </ul>

            {/* Style Selector */}
            <div className="mb-4">
              <div className="text-[11px] font-mono text-zinc-400 uppercase tracking-wider mb-1.5">
                {isHindi ? '1. स्टाइल चुनें' : '1. Choose Style'}
              </div>
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => setStyleChoice('minimalist')}
                  className={`py-2 px-3 rounded-xl text-xs font-semibold border transition-all cursor-pointer ${
                    styleChoice === 'minimalist'
                      ? 'bg-white text-black border-white'
                      : 'bg-white/[0.03] border-white/10 text-zinc-400 hover:text-white'
                  }`}
                >
                  Minimalist Print
                </button>
                <button
                  type="button"
                  onClick={() => setStyleChoice('handwritten')}
                  className={`py-2 px-3 rounded-xl text-xs font-semibold border transition-all cursor-pointer ${
                    styleChoice === 'handwritten'
                      ? 'bg-white text-black border-white'
                      : 'bg-white/[0.03] border-white/10 text-zinc-400 hover:text-white'
                  }`}
                >
                  Handwritten Ink
                </button>
              </div>
            </div>

            {/* Language Selector */}
            <div className="mb-5">
              <div className="text-[11px] font-mono text-zinc-400 uppercase tracking-wider mb-1.5">
                {isHindi ? '2. भाषा चुनें' : '2. Choose Language'}
              </div>
              <div className="grid grid-cols-3 gap-2">
                {[
                  { id: 'en', label: 'English' },
                  { id: 'hi', label: 'हिंदी' },
                  { id: 'gu', label: 'ગુજરાતી' },
                ].map((l) => (
                  <button
                    key={l.id}
                    type="button"
                    onClick={() => setLangChoice(l.id)}
                    className={`py-2 px-2 rounded-xl text-xs font-semibold border transition-all cursor-pointer ${
                      langChoice === l.id
                        ? 'bg-white text-black border-white'
                        : 'bg-white/[0.03] border-white/10 text-zinc-400 hover:text-white'
                    }`}
                  >
                    {l.label}
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Primary Actions: Buy Full 22P + Download Free 5P */}
          <div className="space-y-2.5 pt-3 border-t border-white/[0.08]">
            <button
              type="button"
              onClick={() => onBuy22(activeSub, styleChoice, langChoice)}
              className="w-full py-3.5 px-5 rounded-full bg-emerald-400 hover:bg-emerald-300 text-black text-sm font-bold transition-all shadow-lg active:scale-[0.99] cursor-pointer flex items-center justify-center gap-2"
            >
              <span>
                {isHindi ? `पूरे 22 पेजेस अनलॉक करें — ₹22 (${styleLabel} · ${langLabel})` : `Unlock Full 22 Pages — ₹22 (${styleLabel} · ${langLabel})`}
              </span>
              <span>→</span>
            </button>
            <a
              href={freePdfHref}
              download
              className="w-full py-2.5 px-4 rounded-full bg-white/[0.05] hover:bg-white/[0.1] border border-white/10 text-zinc-300 hover:text-white text-xs font-semibold transition-all flex items-center justify-center gap-2"
            >
              <span>⬇ {isHindi ? `5-पेज फ्री सैंपल PDF डाउनलोड करें` : `Download 5-Page Free Sample PDF`}</span>
            </a>
          </div>
        </div>

        {/* RIGHT PANEL: Always-Open Live 5-Page Preview Studio */}
        <div className="lg:col-span-7 rounded-3xl apple-glass p-5 sm:p-6 flex flex-col justify-between">
          {/* Top Preview Controls */}
          <div className="flex flex-wrap items-center justify-between gap-2.5 mb-4 pb-3 border-b border-white/[0.08]">
            <div className="flex items-center gap-2">
              <span className="text-xs font-semibold text-white">
                {isHindi ? '5-पेज लाइव प्रिव्यू' : '5-Page Preview'}
              </span>
              <span className="text-[11px] font-mono px-2.5 py-0.5 rounded-full bg-white/[0.05] text-zinc-300 border border-white/10">
                {styleLabel} · {langLabel}
              </span>
            </div>

            {/* Minimal ‹ 1 / 5 › Preview Controls */}
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => changePreviewPage(previewPage - 1)}
                disabled={previewPage === 1}
                className={`w-8 h-8 rounded-full border text-sm font-bold flex items-center justify-center transition-all ${
                  previewPage === 1
                    ? 'border-white/5 text-white/25 cursor-not-allowed'
                    : 'border-white/15 text-white bg-white/[0.05] hover:bg-white/[0.14] cursor-pointer active:scale-95'
                }`}
                aria-label="Previous preview page"
              >
                ‹
              </button>
              <span className="text-xs font-mono text-zinc-400 min-w-[44px] text-center">
                <strong className="text-white">{previewPage}</strong> / 5
              </span>
              <button
                type="button"
                onClick={() => changePreviewPage(previewPage + 1)}
                disabled={previewPage === 5}
                className={`w-8 h-8 rounded-full border text-sm font-bold flex items-center justify-center transition-all ${
                  previewPage === 5
                    ? 'border-white/5 text-white/25 cursor-not-allowed'
                    : 'border-white/15 text-white bg-white/[0.05] hover:bg-white/[0.14] cursor-pointer active:scale-95'
                }`}
                aria-label="Next preview page"
              >
                ›
              </button>
            </div>
          </div>

          {/* Preview Canvas with Smooth Apple Slide Transition */}
          <div className="relative flex-1 flex items-center justify-center rounded-2xl bg-black/30 backdrop-blur-md border border-white/[0.06] p-3 sm:p-4 min-h-[360px] sm:min-h-[480px] overflow-hidden">
            <img
              key={`${previewImgSrc}-${slideDir}`}
              src={previewImgSrc}
              alt={`${activeSub.title} ${styleLabel} ${langLabel} Page ${previewPage} of 5`}
              className={`w-full h-auto max-h-[500px] object-contain mx-auto rounded-xl shadow-2xl ${
                slideDir === 'prev' ? 'animate-apple-slide-prev' : 'animate-apple-slide-next'
              }`}
            />
          </div>

          {/* Preview Footer Caption */}
          <div className="flex flex-wrap items-center justify-between gap-2 mt-3.5 pt-3 border-t border-white/[0.08] text-[11px] font-mono text-zinc-400">
            <span>
              {isHindi
                ? `पेज ${previewPage} / 5 · यही 5 पेजेस फ्री PDF डाउनलोड में मिलेंगे`
                : `Page ${previewPage} of 5 · Matches the Free 5-Page PDF Download 1:1`}
            </span>
            {previewPage === 5 ? (
              <button
                type="button"
                onClick={() => onBuy22(activeSub, styleChoice, langChoice)}
                className="text-emerald-400 hover:text-emerald-300 font-semibold underline underline-offset-4 cursor-pointer"
              >
                {isHindi ? 'फुल 22 पेजेस अनलॉक करें (₹22) →' : 'Unlock Pages 6–22 Now (₹22) →'}
              </button>
            ) : (
              <span className="text-zinc-400">
                {isHindi ? 'प्रिंट-रेडी A4 · बिना एड्स 22P' : 'Print-Ready A4 · Clean 22P Full PDF'}
              </span>
            )}
          </div>
        </div>
      </div>

      {/* BOTTOM STRIP: Topic-Related Free RTechLab Tools & Quiz (Apple Frosted Glass) */}
      <div
        key={`tools-${activeSub.id}`}
        className="mt-6 rounded-3xl apple-glass p-5 sm:p-6 animate-apple-swap"
      >
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 mb-4">
          <div>
            <span className="text-[11px] font-mono uppercase tracking-wider text-zinc-400 font-semibold">
              {isHindi ? 'टॉपिक से जुड़े फ्री प्रैक्टिस टूल्स' : 'Free Topic-Related Practice Tools'}
            </span>
            <h4 className="text-base sm:text-lg font-bold text-white mt-0.5">
              {isHindi
                ? `${activeSub.titleHi} के लिए फ्री टूल्स और क्विज़`
                : `Free Interactive Tools & Quiz for ${activeSub.title}`}
            </h4>
          </div>
          <Link
            to={isHindi ? '/hi/tools' : '/tools'}
            className="text-xs font-mono text-zinc-300 hover:text-white underline underline-offset-4"
          >
            {isHindi ? 'सभी 40+ फ्री टूल्स देखें →' : 'Explore All 40+ Free Tools →'}
          </Link>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-3">
          {relatedTools.map((tool) => (
            <Link
              key={tool.slug}
              to={isHindi ? `/hi/tools/${tool.slug}` : `/tools/${tool.slug}`}
              className="group p-4 rounded-2xl apple-glass-card hover:bg-white/[0.06] hover:border-white/25 hover:-translate-y-0.5 transition-all duration-300 flex flex-col justify-between"
            >
              <div>
                <div className="flex items-center justify-between gap-2 mb-1.5">
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-white/[0.05] text-zinc-300 border border-white/10">
                    FREE TOOL
                  </span>
                  <span className="text-xs text-zinc-500 group-hover:text-white transition-colors">→</span>
                </div>
                <div className="text-sm font-bold text-white">
                  {tool.name}
                </div>
                <p className="text-[11px] text-zinc-400 mt-1 line-clamp-2 leading-relaxed">
                  {tool.blurb}
                </p>
              </div>
              <div className="flex flex-wrap gap-1 mt-2.5">
                {(tool.tags || []).slice(0, 2).map((tg) => (
                  <span key={tg} className="text-[9px] font-mono px-1.5 py-0.5 rounded bg-white/[0.04] text-zinc-400">
                    {tg}
                  </span>
                ))}
              </div>
            </Link>
          ))}

          {/* Matching Free Quiz Card */}
          <Link
            to={isHindi ? `/hi${activeSub.quizTo}` : activeSub.quizTo}
            className="group p-4 rounded-2xl apple-glass-card hover:bg-white/[0.06] hover:border-emerald-400/40 hover:-translate-y-0.5 transition-all duration-300 flex flex-col justify-between"
          >
            <div>
              <div className="flex items-center justify-between gap-2 mb-1.5">
                <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 font-semibold">
                  PRACTICE QUIZ
                </span>
                <span className="text-xs text-zinc-400 group-hover:text-emerald-400">→</span>
              </div>
              <div className="text-sm font-bold text-white">
                {isHindi ? activeSub.quizLabelHi : activeSub.quizLabel}
              </div>
              <p className="text-[11px] text-zinc-400 mt-1 leading-relaxed">
                {isHindi
                  ? 'इंटरव्यू से पहले अपनी तैयारी टेस्ट करें और तुरंत स्कोर देखें।'
                  : 'Test your interview readiness with instant scoring & explanations.'}
              </p>
            </div>
            <div className="text-[11px] font-mono text-emerald-400 font-semibold mt-2.5">
              {isHindi ? 'फ्री क्विज़ शुरू करें →' : 'Start Free Quiz →'}
            </div>
          </Link>
        </div>
      </div>
    </div>
  );
}
