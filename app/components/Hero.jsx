import React from 'react';
import { Link, useLocation } from 'react-router';

const COVER_SHOWCASE = [
  { id: 'tally', img: '/images/covers/tally-22-cover.jpg', label: 'Tally Prime' },
  { id: 'office-365', img: '/images/covers/office-22-cover.jpg', label: 'Office 365' },
  { id: 'ccna', img: '/images/covers/ccna-22-cover.jpg', label: 'Cisco CCNA' },
  { id: 'linux', img: '/images/covers/linux-22-cover.jpg', label: 'Linux & Shell' },
  { id: 'hacking', img: '/images/covers/eh-22-cover.jpg', label: 'Ethical Hacking' },
  { id: 'python', img: '/images/covers/python-22-cover.jpg', label: 'Python' },
  { id: 'git', img: '/images/covers/git-22-cover.jpg', label: 'Git & GitHub' },
  { id: 'ai', img: '/images/covers/ai-22-cover.jpg', label: 'AI Prompts' },
];

export function Hero() {
  const location = useLocation();
  const isHindi = location.pathname.startsWith('/hi');

  return (
    <section className="relative overflow-hidden pt-12 sm:pt-20 pb-14 px-4 sm:px-6">
      {/* Apple-style ambient radial light */}
      <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[900px] h-[420px] bg-gradient-to-b from-white/[0.08] via-transparent to-transparent blur-3xl pointer-events-none -z-10" />

      <div className="max-w-6xl mx-auto text-center">
        {/* Clean Brand Pill */}
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full apple-glass text-xs font-medium text-zinc-200 mb-6">
          <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
          <span>
            {isHindi
              ? 'सीखें · प्रिंट करें · इंटरव्यू क्रैक करें · English · हिंदी · ગુજરાતી'
              : 'Learn · Print · Crack It · English · हिंदी · ગુજરાતી'}
          </span>
        </div>

        {/* Bold Apple Headline */}
        <h1 className="text-4xl sm:text-6xl lg:text-7xl font-black tracking-[-0.04em] text-white leading-[1.04] mb-5">
          {isHindi ? (
            <>
              असली स्किल्स। आपकी भाषा में।<br />
              <span className="bg-gradient-to-b from-[#EDEDED] via-[#A1A1A6] to-[#6E6E73] bg-clip-text text-transparent">
                सिर्फ ₹1 प्रति पेज से।
              </span>
            </>
          ) : (
            <>
              Real Tech &amp; Tally Skills.<br />
              <span className="bg-gradient-to-b from-[#EDEDED] via-[#A1A1A6] to-[#6E6E73] bg-clip-text text-transparent">
                In Your Own Language.
              </span>
            </>
          )}
        </h1>

        <p className="text-base sm:text-xl text-[#86868B] max-w-2xl mx-auto font-normal leading-relaxed mb-8 tracking-tight">
          {isHindi
            ? '22-पेज प्रिंटेबल डेस्क नोट्स (₹22), 45+ फ्री लाइव टूल्स (CBIC GST व Tally सहित) और सिस्टम डिज़ाइन सिम्युलेटर — बिना भारी कोर्सेस के।'
            : '22-Page Printable Desk Editions (₹22), 45+ Free Practical Tools (including CBIC GST & Tally), and Live System Simulators — built for fast revision & job interviews.'}
        </p>

        {/* Single-Line Crisp CTA Row */}
        <div className="flex flex-wrap items-center justify-center gap-3 mb-10 max-w-4xl mx-auto">
          <Link
            to={isHindi ? '/hi/notes' : '/notes'}
            className="inline-flex items-center justify-center gap-2 px-6 py-3 rounded-full bg-emerald-400 hover:bg-emerald-300 text-black font-bold text-sm transition-all shadow-lg shadow-emerald-500/20 active:scale-[0.98] whitespace-nowrap"
          >
            <span>{isHindi ? '22-पेज नोट्स देखें (₹22)' : 'Browse 22-Page Notes (₹22)'}</span>
            <span>→</span>
          </Link>
          <Link
            to={isHindi ? '/hi/tools' : '/tools'}
            className="inline-flex items-center justify-center gap-2 px-6 py-3 rounded-full apple-glass hover:bg-white/[0.1] text-white font-semibold text-sm transition-all active:scale-[0.98] whitespace-nowrap"
          >
            <span>{isHindi ? 'फ्री टूल्स (GST व IT)' : '45+ Free Practical Tools'}</span>
          </Link>
          <Link
            to={isHindi ? '/hi/system-design' : '/system-design'}
            className="inline-flex items-center justify-center gap-2 px-6 py-3 rounded-full apple-glass hover:bg-white/[0.1] text-zinc-300 hover:text-white font-semibold text-sm transition-all active:scale-[0.98] whitespace-nowrap"
          >
            <span>{isHindi ? 'लाइव सिम्युलेटर्स' : '7 Live Simulators'}</span>
          </Link>
        </div>

        {/* Cover Artwork Showcase Strip (All 8 22-Page Editions) */}
        <div className="max-w-5xl mx-auto mb-10">
          <div className="flex items-center justify-start sm:justify-center gap-3 overflow-x-auto pb-2 px-2 scrollbar-none apple-strip-mask">
            {COVER_SHOWCASE.map((item) => (
              <Link
                key={item.id}
                to={isHindi ? `/hi/notes` : `/notes?book=${item.id}`}
                className="group shrink-0 w-24 sm:w-28 text-center transition-transform duration-300 hover:-translate-y-1.5"
              >
                <div className="rounded-xl overflow-hidden border border-white/15 group-hover:border-white/40 shadow-xl bg-black/50">
                  <img
                    src={item.img}
                    alt={`${item.label} 22-Page Cover`}
                    className="w-full h-32 sm:h-36 object-cover"
                    loading="eager"
                  />
                </div>
                <span className="block text-[11px] font-medium text-zinc-400 group-hover:text-white mt-1.5 truncate">
                  {item.label}
                </span>
              </Link>
            ))}
          </div>
        </div>

        {/* Clean 4-Metric Strip */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-6 max-w-4xl mx-auto pt-7 border-t border-white/[0.08]">
          <div className="p-2 text-center">
            <div className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">8</div>
            <div className="text-xs text-[#86868B] font-medium mt-1">22-Page Desk Editions</div>
          </div>
          <div className="p-2 text-center border-l border-white/[0.08]">
            <div className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">45+</div>
            <div className="text-xs text-[#86868B] font-medium mt-1">Free GST, Tally &amp; IT Tools</div>
          </div>
          <div className="p-2 text-center border-l-0 md:border-l border-white/[0.08]">
            <div className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">7</div>
            <div className="text-xs text-[#86868B] font-medium mt-1">Live System Simulators</div>
          </div>
          <div className="p-2 text-center border-l border-white/[0.08]">
            <div className="text-2xl sm:text-3xl font-extrabold text-emerald-400 tracking-tight">₹22</div>
            <div className="text-xs text-[#86868B] font-medium mt-1">₹1 / Page · EN · HI · GU</div>
          </div>
        </div>
      </div>
    </section>
  );
}
