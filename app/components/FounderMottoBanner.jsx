import React from 'react';
import { Link, useLocation } from 'react-router';

export function FounderMottoBanner() {
  const location = useLocation();
  const isHindi = location.pathname.startsWith('/hi');

  return (
    <section className="py-14 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto border-t border-white/[0.06]">
      <div className="apple-glass rounded-3xl p-6 sm:p-10 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        {/* Portrait + Identity */}
        <div className="lg:col-span-4 flex flex-col items-center text-center">
          <div className="relative w-40 h-48 sm:w-48 sm:h-56 rounded-2xl overflow-hidden border border-white/15 shadow-2xl bg-[#0e1015]">
            <img
              src="/brand/rahul-patel.jpg"
              alt="Rahul Patel — Founder & Systems Architect, RTechLab"
              className="w-full h-full object-cover object-top"
            />
          </div>
          <div className="mt-4">
            <div className="text-base font-bold text-white">Rahul Patel</div>
            <div className="text-xs text-zinc-400">
              {isHindi
                ? 'संस्थापक, RTechLab · निदेशक, IANT पालनपुर'
                : 'Founder, RTechLab · Director, IANT Palanpur'}
            </div>
          </div>
        </div>

        {/* RTechLab Motto + Authentic Story */}
        <div className="lg:col-span-8 space-y-4">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/[0.05] border border-white/10 text-[11px] font-mono text-zinc-300">
            <img
              src="/brand/rtechlab-icon-transparent.png"
              alt="RTechLab"
              className="w-4 h-4 object-contain"
            />
            <span>RTECHLAB MOTTO · LEARN · PRINT · CRACK IT</span>
          </div>

          <h2 className="text-2xl sm:text-4xl font-black text-white tracking-tight leading-[1.12]">
            {isHindi
              ? '“हर छात्र महंगे कोर्स या कठिन अंग्रेज़ी की वजह से पीछे न रहे — यही RTechLab का मिशन है।”'
              : '“Real tech & accounting skills shouldn’t be locked behind ₹5,000 courses or English-only books.”'}
          </h2>

          <p className="text-sm sm:text-base text-zinc-300 leading-relaxed">
            {isHindi
              ? '10+ सालों में 3,000+ छात्रों को पढ़ाने के बाद एक सच दिखा: छात्र टैलेंट की कमी से नहीं, बल्कि परीक्षा और इंटरव्यू से ठीक पहले क्विक रिवीजन न होने से अटकते हैं। इसीलिए RTechLab पर हर विषय को 22 प्रिंटेबल पेजों (₹22 — ₹1/पेज) में English, हिंदी और ગુજરાતી में तैयार किया गया है — साथ में 45+ फ्री लाइव टूल्स।'
              : 'After teaching 3,000+ students over 10+ years, one truth stood out: students don’t fail for lack of talent — they get stuck because they lack fast revision in their own language before exams and interviews. That’s why every RTechLab Desk Edition distills complete workflows into 22 printable pages (₹1/page) in English, हिंदी & ગુજરાતી.'}
          </p>

          <div className="grid grid-cols-3 gap-3 pt-2">
            <div className="p-3 rounded-2xl bg-white/[0.03] border border-white/[0.08] text-center sm:text-left">
              <div className="text-lg sm:text-2xl font-extrabold text-white">3,000+</div>
              <div className="text-[11px] text-zinc-400">Students Mentored</div>
            </div>
            <div className="p-3 rounded-2xl bg-white/[0.03] border border-white/[0.08] text-center sm:text-left">
              <div className="text-lg sm:text-2xl font-extrabold text-white">10+ Yrs</div>
              <div className="text-[11px] text-zinc-400">Classroom &amp; IT Exp</div>
            </div>
            <div className="p-3 rounded-2xl bg-white/[0.03] border border-white/[0.08] text-center sm:text-left">
              <div className="text-lg sm:text-2xl font-extrabold text-emerald-400">3 Langs</div>
              <div className="text-[11px] text-zinc-400">English · हिंदी · ગુજરાતી</div>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-3 pt-2">
            <Link
              to={isHindi ? '/hi/notes' : '/notes'}
              className="px-5 py-2.5 rounded-full bg-emerald-400 hover:bg-emerald-300 text-black text-xs sm:text-sm font-bold transition-all"
            >
              {isHindi ? '22-पेज नोट्स एक्सप्लोर करें →' : 'Explore 22-Page Notes →'}
            </Link>
            <Link
              to={isHindi ? '/hi/about' : '/about'}
              className="px-5 py-2.5 rounded-full bg-white/[0.06] hover:bg-white/[0.12] border border-white/10 text-white text-xs sm:text-sm font-semibold transition-all"
            >
              {isHindi ? 'हमारी पूरी कहानी →' : 'Read Full Story →'}
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}
