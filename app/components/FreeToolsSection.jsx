import React from 'react';
import { Link } from 'react-router';

const tools = [
  {
    to: '/tools/cbic-gst-rates',
    name: 'CBIC GST Product Rate Finder',
    badge: '2,078 Official Items',
    desc: 'Search official CBIC GST Goods & Services by product, HSN/SAC code, or tax slab (0%–28%).',
  },
  {
    to: '/tools/tally-vouchers',
    name: 'Tally Voucher & 28-Group Finder',
    badge: 'Tally Prime',
    desc: 'Instant lookup for F4–F9 vouchers, Debit/Credit rules, and 28 predefined Balance Sheet groups.',
  },
  {
    to: '/tools/subnet-calculator',
    name: 'Subnet & VLSM Calculator',
    badge: 'Cisco CCNA',
    desc: 'Instant CIDR breakdown, usable IP ranges, wildcard masks, and VLSM subnet planning.',
  },
  {
    to: '/tools/linux-terminal',
    name: 'Linux CLI Sandbox',
    badge: 'Linux & DevOps',
    desc: 'Interactive Linux shell practice for file permissions, pipes, users, and server diagnostics.',
  },
  {
    to: '/tools/office-toolkit',
    name: 'Office 365 Formula Finder',
    badge: 'Excel & Word',
    desc: 'Searchable XLOOKUP, dynamic arrays, Power Query patterns, and desktop keyboard shortcuts.',
  },
  {
    to: '/tools/ai-token-calculator',
    name: 'AI Token & Cost Calculator',
    badge: 'AI & Prompts',
    desc: 'Estimate LLM token length, API pricing, and context window budgets across top AI models.',
  },
];

export function FreeToolsSection() {
  return (
    <section className="py-16 px-4 sm:px-6 lg:px-8 border-t border-white/[0.06] max-w-7xl mx-auto">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-9">
        <div>
          <div className="text-[11px] font-mono uppercase tracking-widest text-zinc-400 mb-1.5 font-semibold">
            100% Free Practical Utilities
          </div>
          <h2 className="text-2xl sm:text-4xl font-black text-white tracking-tight">
            Free Tools For Every Student Track
          </h2>
        </div>
        <Link
          to="/tools"
          className="text-xs sm:text-sm font-semibold text-emerald-400 hover:text-emerald-300 whitespace-nowrap"
        >
          Explore All 45+ Free Tools →
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {tools.map((tool) => (
          <Link
            key={tool.to}
            to={tool.to}
            className="group p-6 rounded-2xl apple-glass-card hover:border-white/30 hover:bg-white/[0.05] hover:-translate-y-0.5 transition-all duration-300 flex flex-col justify-between"
          >
            <div>
              <div className="flex items-center justify-between gap-2 mb-3">
                <span className="text-[10px] font-mono font-medium text-zinc-300 bg-white/[0.05] px-2.5 py-0.5 rounded-full border border-white/10">
                  {tool.badge}
                </span>
                <span className="text-xs text-zinc-500 group-hover:text-white transition-colors">→</span>
              </div>
              <h3 className="text-lg font-bold text-white tracking-tight mb-1.5">
                {tool.name}
              </h3>
              <p className="text-xs sm:text-sm text-[#86868B] leading-relaxed">
                {tool.desc}
              </p>
            </div>
          </Link>
        ))}
      </div>
    </section>
  );
}
