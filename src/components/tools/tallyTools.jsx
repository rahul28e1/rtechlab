import React, { useMemo, useState } from 'react';
import { Callout, Field, Panel, Stat } from './toolUi';
import cbicRates from '../../data/cbicGstRates.json';

const GST_SLABS = ['All', '0%', '5%', '12%', '18%', '28%'];

const GST_PRODUCT_ALIASES = {
  laptop: ['8471'],
  computer: ['8471'],
  pc: ['8471'],
  desktop: ['8471'],
  mobile: ['8517'],
  smartphone: ['8517'],
  phone: ['8517'],
  iphone: ['8517'],
  ac: ['8415'],
  'air conditioner': ['8415'],
  fridge: ['8418'],
  refrigerator: ['8418'],
  tv: ['8528'],
  television: ['8528'],
  monitor: ['8528'],
  cement: ['2523'],
  medicine: ['3004'],
  tablet: ['3004', '8471'],
  car: ['8703'],
  suv: ['8703'],
  bike: ['8711'],
  motorcycle: ['8711'],
  scooter: ['8711'],
  gold: ['7113', '7108'],
  jewellery: ['7113'],
  notebook: ['4820'],
  books: ['4901'],
  book: ['4901', '4820'],
  hotel: ['9963'],
  restaurant: ['9963'],
  food: ['9963'],
  rent: ['9972', '9973'],
  lease: ['9973'],
  software: ['9983', '8523'],
  it: ['9983'],
  saas: ['9983'],
  transport: ['9965'],
  freight: ['9965'],
  accounting: ['9982'],
  audit: ['9982'],
  ca: ['9982'],
  education: ['9992'],
  coaching: ['9992'],
  hospital: ['9993'],
  medical: ['9993', '3004'],
};

const QUICK_SEARCH_CHIPS = ['Laptop', 'Mobile', 'AC', 'Cement', 'Restaurant', 'Software', 'Gold', 'Car'];

export const CbicGstFinder = () => {
  const [query, setQuery] = useState('');
  const [typeFilter, setTypeFilter] = useState('all'); // 'all' | 'G' | 'S'
  const [slabFilter, setSlabFilter] = useState('All');
  const [limit, setLimit] = useState(40);
  const [selected, setSelected] = useState(null);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    const aliasCodes = [];
    if (q) {
      for (const [kw, codes] of Object.entries(GST_PRODUCT_ALIASES)) {
        if (q === kw || kw.startsWith(q) && q.length >= 3 || q.includes(kw)) {
          aliasCodes.push(...codes);
        }
      }
    }
    return cbicRates.filter((item) => {
      if (typeFilter !== 'all' && item.t !== typeFilter) return false;
      if (slabFilter !== 'All') {
        const ig = (item.igst || '').replace(/\s+/g, '').toLowerCase();
        if (slabFilter === '0%' && ig !== '0%' && ig !== 'nil' && ig !== 'exempt') return false;
        if (slabFilter !== '0%' && !ig.startsWith(slabFilter.toLowerCase())) return false;
      }
      if (!q) return true;
      const hsnLower = (item.hsn || '').toLowerCase();
      return (
        (item.desc || '').toLowerCase().includes(q) ||
        hsnLower.includes(q) ||
        (item.sch || '').toLowerCase().includes(q) ||
        aliasCodes.some((c) => hsnLower.includes(c))
      );
    });
  }, [query, typeFilter, slabFilter]);

  const visible = filtered.slice(0, limit);

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        <div className="md:col-span-2">
          <Field label="Search Product, Service, or HSN / SAC Code (e.g., Laptop, Mobile, Cement, 8471)">
            <input
              type="text"
              value={query}
              onChange={(e) => {
                setQuery(e.target.value);
                setLimit(40);
              }}
              placeholder="Type product name (Laptop, AC, Cement...) or HSN/SAC code..."
              className="w-full px-3.5 py-2.5 rounded-xl bg-black/50 border border-white/15 text-sm text-white placeholder-zinc-500 focus:outline-none focus:border-emerald-400"
            />
          </Field>
          <div className="flex flex-wrap items-center gap-1.5 mt-2">
            <span className="text-[11px] font-mono text-zinc-500">Quick search:</span>
            {QUICK_SEARCH_CHIPS.map((chip) => (
              <button
                key={chip}
                type="button"
                onClick={() => {
                  setQuery(chip);
                  setLimit(40);
                }}
                className="px-2.5 py-0.5 rounded-full bg-white/[0.04] hover:bg-white/[0.1] border border-white/10 text-[11px] font-mono text-zinc-300 hover:text-white cursor-pointer transition-colors"
              >
                {chip}
              </button>
            ))}
          </div>
        </div>
        <div>
          <Field label="Category (Goods / Services)">
            <div className="grid grid-cols-3 gap-1.5">
              {[
                { id: 'all', label: 'All' },
                { id: 'G', label: 'Goods' },
                { id: 'S', label: 'Services' },
              ].map((t) => (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => {
                    setTypeFilter(t.id);
                    setLimit(40);
                  }}
                  className={`py-2.5 rounded-xl text-xs font-semibold border cursor-pointer transition-all ${
                    typeFilter === t.id
                      ? 'bg-white text-black border-white'
                      : 'bg-white/[0.04] text-zinc-300 border-white/10 hover:text-white'
                  }`}
                >
                  {t.label}
                </button>
              ))}
            </div>
          </Field>
        </div>
      </div>

      {/* GST Slab Filter Pills */}
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-1.5">
          <span className="text-xs font-mono text-zinc-400 mr-1">IGST Slab:</span>
          {GST_SLABS.map((s) => (
            <button
              key={s}
              type="button"
              onClick={() => {
                setSlabFilter(s);
                setLimit(40);
              }}
              className={`px-3 py-1 rounded-full text-xs font-mono border cursor-pointer transition-all ${
                slabFilter === s
                  ? 'bg-emerald-400 text-black border-emerald-400 font-bold'
                  : 'bg-white/[0.04] text-zinc-300 border-white/10 hover:border-white/25'
              }`}
            >
              {s}
            </button>
          ))}
        </div>
        <div className="text-xs font-mono text-zinc-400">
          Showing <strong className="text-white">{visible.length}</strong> of{' '}
          <strong className="text-emerald-400">{filtered.length}</strong> official CBIC entries
        </div>
      </div>

      {selected && (
        <Panel title={`Selected HSN/SAC: ${selected.hsn || 'N/A'} (${selected.t === 'G' ? `Schedule ${selected.sch}` : 'Service'})`}>
          <p className="text-sm text-zinc-200 mb-3">{selected.desc}</p>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
            <Stat label="CGST Rate" value={selected.cgst || '—'} />
            <Stat label="SGST / UTGST" value={selected.sgst || '—'} />
            <Stat label="IGST Rate" value={selected.igst || '—'} accent />
            <Stat label="Cess" value={selected.cess || 'Nil'} />
          </div>
        </Panel>
      )}

      {/* Results Table */}
      <div className="rounded-2xl border border-white/10 overflow-hidden bg-black/30">
        <div className="overflow-x-auto max-h-[520px] overflow-y-auto">
          <table className="w-full text-left border-collapse text-xs sm:text-sm">
            <thead className="sticky top-0 bg-[#14161c] border-b border-white/10 text-[11px] font-mono uppercase text-zinc-400">
              <tr>
                <th className="py-2.5 px-3">Type</th>
                <th className="py-2.5 px-3">HSN / SAC</th>
                <th className="py-2.5 px-3">Description (CBIC Official)</th>
                <th className="py-2.5 px-3 text-right">CGST</th>
                <th className="py-2.5 px-3 text-right">SGST</th>
                <th className="py-2.5 px-3 text-right">IGST</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-white/[0.06]">
              {visible.map((item, idx) => (
                <tr
                  key={`${item.t}-${item.sno}-${idx}`}
                  onClick={() => setSelected(item)}
                  className="hover:bg-white/[0.04] cursor-pointer transition-colors"
                >
                  <td className="py-2.5 px-3 font-mono text-[11px] text-zinc-400 whitespace-nowrap">
                    {item.t === 'G' ? `Goods (${item.sch})` : 'Service'}
                  </td>
                  <td className="py-2.5 px-3 font-mono text-emerald-300 font-semibold whitespace-nowrap">
                    {item.hsn || '—'}
                  </td>
                  <td className="py-2.5 px-3 text-zinc-200 max-w-md">{item.desc}</td>
                  <td className="py-2.5 px-3 font-mono text-right text-zinc-300 whitespace-nowrap">
                    {item.cgst || '—'}
                  </td>
                  <td className="py-2.5 px-3 font-mono text-right text-zinc-300 whitespace-nowrap">
                    {item.sgst || '—'}
                  </td>
                  <td className="py-2.5 px-3 font-mono text-right font-bold text-white whitespace-nowrap">
                    {item.igst || '—'}
                  </td>
                </tr>
              ))}
              {visible.length === 0 && (
                <tr>
                  <td colSpan={6} className="py-8 text-center text-zinc-400">
                    No matching CBIC GST items found. Try another keyword or HSN code.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      {visible.length < filtered.length && (
        <div className="text-center">
          <button
            type="button"
            onClick={() => setLimit((l) => l + 60)}
            className="px-5 py-2 rounded-full bg-white/[0.06] hover:bg-white/[0.12] border border-white/15 text-xs font-semibold text-white cursor-pointer"
          >
            Load More ({filtered.length - visible.length} remaining)
          </button>
        </div>
      )}

      <Callout>
        Source: Official CBIC GST Goods &amp; Services Rate Schedule (2,078 entries). Click any row to inspect full CGST / SGST / IGST / Cess details for Tally Prime billing.
      </Callout>
    </div>
  );
};

export const GstInvoiceCalculator = () => {
  const [amount, setAmount] = useState('10000');
  const [rate, setRate] = useState(18);
  const [mode, setMode] = useState('exclusive'); // 'exclusive' | 'inclusive'
  const [supplyType, setSupplyType] = useState('intra'); // 'intra' | 'inter'

  const calc = useMemo(() => {
    const val = Math.max(0, parseFloat(amount) || 0);
    let base = val;
    let totalGst = 0;
    let gross = val;
    if (mode === 'exclusive') {
      base = val;
      totalGst = (val * rate) / 100;
      gross = base + totalGst;
    } else {
      gross = val;
      base = (val * 100) / (100 + rate);
      totalGst = gross - base;
    }
    const halfGst = totalGst / 2;
    return {
      base: base.toFixed(2),
      totalGst: totalGst.toFixed(2),
      halfGst: halfGst.toFixed(2),
      gross: gross.toFixed(2),
    };
  }, [amount, rate, mode]);

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Field label={mode === 'exclusive' ? 'Taxable Amount (₹)' : 'Total Invoice Amount (Incl. GST ₹)'}>
          <input
            type="number"
            value={amount}
            onChange={(e) => setAmount(e.target.value)}
            className="w-full px-3.5 py-2.5 rounded-xl bg-black/50 border border-white/15 text-sm text-white focus:outline-none focus:border-emerald-400"
          />
        </Field>
        <Field label="Calculation Mode">
          <div className="grid grid-cols-2 gap-2">
            <button
              type="button"
              onClick={() => setMode('exclusive')}
              className={`py-2.5 rounded-xl text-xs font-semibold border cursor-pointer ${
                mode === 'exclusive' ? 'bg-white text-black border-white' : 'bg-white/[0.04] text-zinc-300 border-white/10'
              }`}
            >
              Add GST (+)
            </button>
            <button
              type="button"
              onClick={() => setMode('inclusive')}
              className={`py-2.5 rounded-xl text-xs font-semibold border cursor-pointer ${
                mode === 'inclusive' ? 'bg-white text-black border-white' : 'bg-white/[0.04] text-zinc-300 border-white/10'
              }`}
            >
              Reverse GST (-)
            </button>
          </div>
        </Field>
        <Field label="Supply Type (Tally Ledger)">
          <div className="grid grid-cols-2 gap-2">
            <button
              type="button"
              onClick={() => setSupplyType('intra')}
              className={`py-2.5 rounded-xl text-xs font-semibold border cursor-pointer ${
                supplyType === 'intra' ? 'bg-white text-black border-white' : 'bg-white/[0.04] text-zinc-300 border-white/10'
              }`}
            >
              Intra-State (CGST+SGST)
            </button>
            <button
              type="button"
              onClick={() => setSupplyType('inter')}
              className={`py-2.5 rounded-xl text-xs font-semibold border cursor-pointer ${
                supplyType === 'inter' ? 'bg-white text-black border-white' : 'bg-white/[0.04] text-zinc-300 border-white/10'
              }`}
            >
              Inter-State (IGST)
            </button>
          </div>
        </Field>
      </div>

      <Field label="GST Slab">
        <div className="flex flex-wrap gap-2">
          {[0, 5, 12, 18, 28].map((r) => (
            <button
              key={r}
              type="button"
              onClick={() => setRate(r)}
              className={`px-4 py-2 rounded-xl text-xs font-mono font-bold border cursor-pointer ${
                rate === r ? 'bg-emerald-400 text-black border-emerald-400' : 'bg-white/[0.04] text-zinc-300 border-white/10'
              }`}
            >
              {r}% GST
            </button>
          ))}
        </div>
      </Field>

      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        <Stat label="Taxable Value" value={`₹${calc.base}`} />
        {supplyType === 'intra' ? (
          <>
            <Stat label={`CGST (${rate / 2}%)`} value={`₹${calc.halfGst}`} />
            <Stat label={`SGST (${rate / 2}%)`} value={`₹${calc.halfGst}`} />
          </>
        ) : (
          <Stat label={`IGST (${rate}%)`} value={`₹${calc.totalGst}`} />
        )}
        <Stat label="Total Invoice Value" value={`₹${calc.gross}`} accent />
      </div>

      <Panel title="Tally Prime Voucher Entry Preview (F8 Sales)">
        <div className="font-mono text-xs text-zinc-300 space-y-1">
          <div>Dr. Party / Cash A/c ................................ ₹{calc.gross}</div>
          <div>&nbsp;&nbsp;&nbsp;Cr. Sales @ {rate}% A/c ........................... ₹{calc.base}</div>
          {supplyType === 'intra' ? (
            <>
              <div>&nbsp;&nbsp;&nbsp;Cr. Output CGST @ {rate / 2}% ........................ ₹{calc.halfGst}</div>
              <div>&nbsp;&nbsp;&nbsp;Cr. Output SGST @ {rate / 2}% ........................ ₹{calc.halfGst}</div>
            </>
          ) : (
            <div>&nbsp;&nbsp;&nbsp;Cr. Output IGST @ {rate}% .......................... ₹{calc.totalGst}</div>
          )}
        </div>
      </Panel>
    </div>
  );
};

const TALLY_VOUCHERS = [
  { key: 'F4', name: 'Contra Voucher', use: 'Cash ↔ Bank, Bank ↔ Bank, Cash Deposit/Withdraw', drCr: 'Dr: Receiver Bank/Cash | Cr: Giver Bank/Cash' },
  { key: 'F5', name: 'Payment Voucher', use: 'Paying Vendors, Rent, Salary, Electricity, Expenses', drCr: 'Dr: Expense / Party | Cr: Cash / Bank' },
  { key: 'F6', name: 'Receipt Voucher', use: 'Receiving Payment from Customers, Capital, Commission', drCr: 'Dr: Cash / Bank | Cr: Customer / Income' },
  { key: 'F7', name: 'Journal Voucher', use: 'Non-cash adjustments, Depreciation, TDS, Provisions', drCr: 'Dr: Expense / Asset | Cr: Provision / Party' },
  { key: 'F8', name: 'Sales Voucher', use: 'Selling Goods or Services (Cash or Credit Invoice + GST)', drCr: 'Dr: Customer / Cash | Cr: Sales + Output GST' },
  { key: 'F9', name: 'Purchase Voucher', use: 'Buying Goods or Fixed Assets on Credit/Cash + ITC', drCr: 'Dr: Purchase + Input GST | Cr: Supplier / Cash' },
  { key: 'Alt + F5', name: 'Debit Note (Purchase Return)', use: 'Goods returned to Supplier or Purchase rate difference', drCr: 'Dr: Supplier | Cr: Purchase Return + Input GST' },
  { key: 'Alt + F6', name: 'Credit Note (Sales Return)', use: 'Goods returned by Customer or Sales discount', drCr: 'Dr: Sales Return + Output GST | Cr: Customer' },
  { key: 'Ctrl + F8', name: 'Sales Order', use: 'Recording customer order before delivery', drCr: 'Non-accounting order tracking' },
  { key: 'Ctrl + F9', name: 'Purchase Order', use: 'Issuing PO to vendor before goods receipt', drCr: 'Non-accounting order tracking' },
];

const TALLY_GROUPS = [
  { ledger: 'Cash-in-Hand / Petty Cash', group: 'Cash-in-Hand', stmt: 'Balance Sheet (Current Assets)' },
  { ledger: 'HDFC / SBI Current A/c', group: 'Bank Accounts', stmt: 'Balance Sheet (Current Assets)' },
  { ledger: 'Bank Overdraft (OD) / CC A/c', group: 'Bank OD A/c', stmt: 'Balance Sheet (Current Liabilities)' },
  { ledger: 'Proprietor Capital / Equity', group: 'Capital Account', stmt: 'Balance Sheet (Capital)' },
  { ledger: 'Drawings (Personal Use)', group: 'Capital Account', stmt: 'Balance Sheet (Deducted from Capital)' },
  { ledger: 'Customer / Buyer A/c', group: 'Sundry Debtors', stmt: 'Balance Sheet (Current Assets)' },
  { ledger: 'Supplier / Vendor A/c', group: 'Sundry Creditors', stmt: 'Balance Sheet (Current Liabilities)' },
  { ledger: 'CGST / SGST / IGST / TDS Payable', group: 'Duties & Taxes', stmt: 'Balance Sheet (Current Liabilities)' },
  { ledger: 'Office Rent, Salary, Electricity', group: 'Indirect Expenses', stmt: 'Profit & Loss A/c (Debit)' },
  { ledger: 'Wages, Freight Inward, Carriage', group: 'Direct Expenses', stmt: 'Trading A/c (Debit)' },
  { ledger: 'Computer, Furniture, Machinery', group: 'Fixed Assets', stmt: 'Balance Sheet (Assets)' },
  { ledger: 'Discount Received / Interest Income', group: 'Indirect Incomes', stmt: 'Profit & Loss A/c (Credit)' },
  { ledger: 'Outstanding Rent / Salary Payable', group: 'Current Liabilities', stmt: 'Balance Sheet (Liabilities)' },
  { ledger: 'Prepaid Insurance / Advance', group: 'Current Assets', stmt: 'Balance Sheet (Assets)' },
];

export const TallyVoucherFinder = () => {
  const [search, setSearch] = useState('');
  const q = search.trim().toLowerCase();

  const vList = TALLY_VOUCHERS.filter(
    (v) => !q || v.key.toLowerCase().includes(q) || v.name.toLowerCase().includes(q) || v.use.toLowerCase().includes(q)
  );
  const gList = TALLY_GROUPS.filter(
    (g) => !q || g.ledger.toLowerCase().includes(q) || g.group.toLowerCase().includes(q) || g.stmt.toLowerCase().includes(q)
  );

  return (
    <div className="space-y-4">
      <Field label="Search Tally Voucher, Shortcut (F4–F9), or Ledger Name (e.g., Rent, Sundry, Purchase Return)">
        <input
          type="text"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Type e.g. F8, Rent, GST, Debit Note, Capital..."
          className="w-full px-3.5 py-2.5 rounded-xl bg-black/50 border border-white/15 text-sm text-white placeholder-zinc-500 focus:outline-none focus:border-emerald-400"
        />
      </Field>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <Panel title={`Tally Prime Vouchers & Shortcuts (${vList.length})`}>
          <div className="space-y-2.5 max-h-[420px] overflow-y-auto pr-1">
            {vList.map((v) => (
              <div key={v.key} className="p-3 rounded-xl bg-black/40 border border-white/[0.08]">
                <div className="flex items-center justify-between gap-2">
                  <span className="text-sm font-bold text-white">{v.name}</span>
                  <span className="text-xs font-mono px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-300 border border-emerald-500/25 font-bold">
                    {v.key}
                  </span>
                </div>
                <p className="text-xs text-zinc-400 mt-1">{v.use}</p>
                <p className="text-[11px] font-mono text-zinc-300 mt-1">{v.drCr}</p>
              </div>
            ))}
          </div>
        </Panel>

        <Panel title={`Ledger → Group Classifier (${gList.length})`}>
          <div className="space-y-2.5 max-h-[420px] overflow-y-auto pr-1">
            {gList.map((g) => (
              <div key={g.ledger} className="p-3 rounded-xl bg-black/40 border border-white/[0.08]">
                <div className="flex items-center justify-between gap-2">
                  <span className="text-sm font-bold text-white">{g.ledger}</span>
                  <span className="text-[11px] font-mono px-2 py-0.5 rounded bg-white/[0.08] text-zinc-200">
                    {g.group}
                  </span>
                </div>
                <p className="text-[11px] font-mono text-zinc-400 mt-1">{g.stmt}</p>
              </div>
            ))}
          </div>
        </Panel>
      </div>
    </div>
  );
};

const TDS_SECTIONS = [
  { code: '194C (Ind/HUF)', desc: 'Payment to Contractors (Individual/HUF)', rate: 1, threshold: 30000 },
  { code: '194C (Others)', desc: 'Payment to Contractors (Company/Firm)', rate: 2, threshold: 30000 },
  { code: '194J (Tech)', desc: 'Technical Services / Royalty', rate: 2, threshold: 30000 },
  { code: '194J (Prof)', desc: 'Professional Fees (CA, Lawyer, Consultant)', rate: 10, threshold: 30000 },
  { code: '194I (Building)', desc: 'Rent of Land, Building or Furniture', rate: 10, threshold: 240000 },
  { code: '194H', desc: 'Commission or Brokerage', rate: 2, threshold: 15000 },
  { code: '194Q', desc: 'Purchase of Goods (> ₹50 Lakh)', rate: 0.1, threshold: 5000000 },
];

export const TdsCalculator = () => {
  const [secIdx, setSecIdx] = useState(3);
  const [amount, setAmount] = useState('50000');

  const sec = TDS_SECTIONS[secIdx];
  const val = Math.max(0, parseFloat(amount) || 0);
  const applicable = val > sec.threshold;
  const tds = applicable ? (val * sec.rate) / 100 : 0;
  const netPayable = val - tds;

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Field label="Select TDS Section">
          <select
            value={secIdx}
            onChange={(e) => setSecIdx(Number(e.target.value))}
            className="w-full px-3.5 py-2.5 rounded-xl bg-[#14161c] border border-white/15 text-sm text-white focus:outline-none focus:border-emerald-400"
          >
            {TDS_SECTIONS.map((s, idx) => (
              <option key={s.code} value={idx}>
                Sec {s.code} — {s.desc} ({s.rate}%)
              </option>
            ))}
          </select>
        </Field>
        <Field label="Bill / Payment Amount (Excl. GST ₹)">
          <input
            type="number"
            value={amount}
            onChange={(e) => setAmount(e.target.value)}
            className="w-full px-3.5 py-2.5 rounded-xl bg-black/50 border border-white/15 text-sm text-white focus:outline-none focus:border-emerald-400"
          />
        </Field>
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        <Stat label="TDS Rate" value={`${sec.rate}%`} />
        <Stat label="Single/Annual Limit" value={`₹${sec.threshold.toLocaleString('en-IN')}`} />
        <Stat label="TDS Deducted" value={`₹${tds.toFixed(2)}`} />
        <Stat label="Net Payable to Party" value={`₹${netPayable.toFixed(2)}`} accent />
      </div>

      <Panel title="Tally Prime Journal Entry (F7)">
        <div className="font-mono text-xs text-zinc-300 space-y-1">
          <div>Dr. Expense / {sec.desc} A/c .......... ₹{val.toFixed(2)}</div>
          <div>&nbsp;&nbsp;&nbsp;Cr. Party A/c .................................. ₹{netPayable.toFixed(2)}</div>
          <div>&nbsp;&nbsp;&nbsp;Cr. TDS Payable (Sec {sec.code}) ................ ₹{tds.toFixed(2)}</div>
        </div>
      </Panel>
    </div>
  );
};
