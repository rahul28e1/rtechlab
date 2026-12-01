import React, { useMemo, useState } from 'react';
import { Link } from 'react-router';

const DESK_EDITIONS = [
  {
    id: 'tally',
    category: 'accounting',
    title: 'Tally Prime 2027',
    subtitle: '28 Groups, 24 Vouchers, Rule 46 GST, BRS & TDS 26Q',
    cover: '/images/covers/tally-22-cover.jpg',
    sampleUrl: '/downloads/Tally-Prime-5Page-Free-Preview-Minimalist-English.pdf',
  },
  {
    id: 'office-365',
    category: 'accounting',
    title: 'Microsoft Office 365',
    subtitle: '150+ Shortcuts, XLOOKUP, Dynamic Arrays & Power Query',
    cover: '/images/covers/office-22-cover.jpg',
    sampleUrl: '/downloads/Office-365-5Page-Free-Preview-Minimalist-English.pdf',
  },
  {
    id: 'ccna',
    category: 'networking',
    title: 'Cisco CCNA 200-301',
    subtitle: 'OSI Model, VLSM Subnetting, OSPF, ACLs & NAT',
    cover: '/images/covers/ccna-22-cover.jpg',
    sampleUrl: '/downloads/Cisco-CCNA-200-301-5Page-Free-Preview-Minimalist-English.pdf',
  },
  {
    id: 'linux',
    category: 'networking',
    title: 'Linux & Shell Mastery',
    subtitle: 'FHS, chmod/chown, grep/awk/sed, systemd & Docker',
    cover: '/images/covers/linux-22-cover.jpg',
    sampleUrl: '/downloads/Linux-Shell-Mastery-5Page-Free-Preview-Minimalist-English.pdf',
  },
  {
    id: 'hacking',
    category: 'networking',
    title: 'Ethical Hacking & Security',
    subtitle: 'Nmap, Enumeration, OWASP Top 10 & IT Act 2000',
    cover: '/images/covers/eh-22-cover.jpg',
    sampleUrl: '/downloads/Ethical-Hacking-Security-5Page-Free-Preview-Minimalist-English.pdf',
  },
  {
    id: 'python',
    category: 'coding',
    title: 'Python & Automation',
    subtitle: 'Data Structures, OOP, File I/O, Pandas & FastAPI',
    cover: '/images/covers/python-22-cover.jpg',
    sampleUrl: '/downloads/Python-Programming-Automation-5Page-Free-Preview-Minimalist-English.pdf',
  },
  {
    id: 'git',
    category: 'coding',
    title: 'Git & GitHub Mastery',
    subtitle: '3-Tree Model, Branching, Rebase, Reflog & CI/CD',
    cover: '/images/covers/git-22-cover.jpg',
    sampleUrl: '/downloads/Git-GitHub-Mastery-5Page-Free-Preview-Minimalist-English.pdf',
  },
  {
    id: 'ai',
    category: 'coding',
    title: 'AI Prompt Engineering',
    subtitle: 'RTF, CO-STAR, RAG, Vector DBs & AI Agents',
    cover: '/images/covers/ai-22-cover.jpg',
    sampleUrl: '/downloads/AI-Prompt-Engineering-5Page-Free-Preview-Minimalist-English.pdf',
  },
];

const TRACK_TABS = [
  { id: 'all', label: 'All (8)' },
  { id: 'accounting', label: 'Accounting & Office' },
  { id: 'networking', label: 'Networking & Cyber' },
  { id: 'coding', label: 'Coding & AI' },
];

export function FeaturedNotesShelf() {
  const [track, setTrack] = useState('all');

  const visibleBooks = useMemo(() => {
    if (track === 'all') return DESK_EDITIONS;
    return DESK_EDITIONS.filter((b) => b.category === track);
  }, [track]);

  return (
    <section className="py-14 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto border-t border-white/[0.06]">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-7">
        <div>
          <span className="text-[11px] font-mono uppercase tracking-widest text-zinc-400 font-semibold">
            22-Page Printable Desk Editions · ₹1 / Page
          </span>
          <h2 className="text-2xl sm:text-4xl font-black text-white tracking-tight mt-1">
            Pick Your Career Track Notes
          </h2>
          <p className="text-sm text-[#86868B] max-w-xl mt-1">
            Minimalist Print &amp; Handwritten Ink styles in English, हिंदी &amp; ગુજરાતી — with a free 5-page preview.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <div className="inline-flex flex-wrap items-center gap-1 p-1 rounded-xl apple-glass">
            {TRACK_TABS.map((t) => (
              <button
                key={t.id}
                type="button"
                onClick={() => setTrack(t.id)}
                className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all cursor-pointer whitespace-nowrap ${
                  track === t.id ? 'bg-white text-black' : 'text-zinc-400 hover:text-white'
                }`}
              >
                {t.label}
              </button>
            ))}
          </div>
          <Link
            to="/notes"
            className="text-xs sm:text-sm font-semibold text-emerald-400 hover:text-emerald-300 whitespace-nowrap ml-2"
          >
            Open Live Studio →
          </Link>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {visibleBooks.map((book) => (
          <div
            key={book.id}
            className="apple-glass-card rounded-2xl p-4 flex flex-col justify-between hover:border-white/25 hover:-translate-y-0.5 transition-all duration-300 animate-apple-swap"
          >
            <div>
              <div className="flex items-start gap-3.5 mb-3">
                <img
                  src={book.cover}
                  alt={book.title}
                  className="w-16 h-22 rounded-xl object-cover border border-white/15 shrink-0 shadow-lg"
                />
                <div className="min-w-0">
                  <span className="text-[10px] font-mono text-zinc-400 uppercase tracking-wider">
                    22 Pages · Dual Style
                  </span>
                  <h3 className="text-base font-bold text-white tracking-tight leading-snug mt-0.5">
                    {book.title}
                  </h3>
                  <div className="flex items-baseline gap-1.5 mt-1.5">
                    <span className="text-xl font-black text-white">₹22</span>
                    <span className="text-[10px] font-mono text-zinc-500 line-through">₹99</span>
                  </div>
                </div>
              </div>
              <p className="text-xs text-zinc-400 leading-relaxed mb-4 line-clamp-2">
                {book.subtitle}
              </p>
            </div>

            <div className="grid grid-cols-2 gap-2 pt-3 border-t border-white/[0.06]">
              <a
                href={book.sampleUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="py-2 px-2 rounded-xl bg-white/[0.05] hover:bg-white/[0.12] border border-white/10 text-zinc-200 text-xs font-semibold text-center transition-all"
              >
                Free 5P PDF
              </a>
              <Link
                to={`/notes?book=${book.id}`}
                className="py-2 px-2 rounded-xl bg-emerald-400 hover:bg-emerald-300 text-black text-xs font-bold text-center transition-all"
              >
                Preview &amp; Buy
              </Link>
            </div>
          </div>
        ))}
      </div>

      {/* Clean link to Master Handbooks (@ ₹49) & Career Suites (@ ₹149) */}
      <div className="mt-6 flex flex-wrap items-center justify-between gap-3 px-5 py-3.5 rounded-2xl apple-glass-card text-xs sm:text-sm">
        <span className="text-zinc-300">
          Need full theory textbooks, lab files &amp; interview vaults? Explore <strong className="text-white">Master Handbooks (₹49) &amp; Career Suites (₹149)</strong>.
        </span>
        <Link
          to="/notes#store-49"
          className="font-semibold text-emerald-400 hover:text-emerald-300 whitespace-nowrap"
        >
          View Master Handbooks →
        </Link>
      </div>
    </section>
  );
}
