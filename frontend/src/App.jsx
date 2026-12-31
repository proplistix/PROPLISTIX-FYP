import { useEffect, useState } from 'react'

/* PROPLISTIX Phase 2 prototype UI (React + Tailwind).
   Hash routing keeps the demo deployable as static files served by FastAPI. */

const api = async (path, options = {}) => {
  const token = localStorage.getItem('proplistix_token')
  const res = await fetch(path, {
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
    ...options,
  })
  const data = await res.json().catch(() => ({}))
  if (!res.ok) {
    const detail = data.detail
    const err = new Error(
      typeof detail === 'string' ? detail : 'Something went wrong. Please try again.')
    err.fieldErrors = detail?.field_errors
    err.status = res.status
    throw err
  }
  return data
}

export const formatPKR = (value) => {
  if (value >= 10_000_000) return `PKR ${(value / 10_000_000).toFixed(2).replace(/\.?0+$/, '')} Crore`
  if (value >= 100_000) return `PKR ${(value / 100_000).toFixed(1).replace(/\.0$/, '')} Lakh`
  return `PKR ${value.toLocaleString('en-PK')}`
}
const fullPKR = (v) => `PKR ${v.toLocaleString('en-PK')}`
const sizeLabel = (l) =>
  l.size_marla >= 20
    ? `${l.size_kanal} Kanal (${l.size_sqft.toLocaleString()} sq ft)`
    : `${l.size_marla} Marla (${l.size_sqft.toLocaleString()} sq ft)`

function useHashRoute() {
  const [route, setRoute] = useState(window.location.hash.slice(1) || '/')
  useEffect(() => {
    const onChange = () => setRoute(window.location.hash.slice(1) || '/')
    window.addEventListener('hashchange', onChange)
    return () => window.removeEventListener('hashchange', onChange)
  }, [])
  return route
}
const go = (path) => { window.location.hash = path }

function Cover({ listing, tall }) {
  const h = listing.cover_hue ?? 210
  return (
    <div className={`relative overflow-hidden ${tall ? 'h-72' : 'h-44'}`}
      style={{ background: `linear-gradient(135deg, hsl(${h},55%,32%), hsl(${(h + 45) % 360},60%,52%))` }}>
      <svg className="absolute inset-0 h-full w-full opacity-25" viewBox="0 0 400 200" preserveAspectRatio="none">
        <path d="M0 160 L90 90 L160 135 L240 70 L320 125 L400 80 L400 200 L0 200 Z" fill="#fff" />
        <circle cx="330" cy="42" r="20" fill="#fff" />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center text-white">
        <svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6">
          <path d="M3 11.5 12 4l9 7.5" /><path d="M5.5 10v9h13v-9" /><path d="M10 19v-5h4v5" />
        </svg>
        <span className="mt-1 text-sm font-semibold tracking-wide">{listing.area}</span>
        <span className="text-xs opacity-80">{listing.property_type} · {sizeLabel(listing)}</span>
      </div>
      <span className="absolute left-3 top-3 rounded-full bg-black/45 px-2.5 py-0.5 text-[11px] font-semibold text-white">
        DEMO LISTING
      </span>
    </div>
  )
}

function Header({ user, setUser }) {
  return (
    <header className="sticky top-0 z-20 bg-emerald-900 text-white shadow">
      <div className="mx-auto flex max-w-7xl items-center gap-6 px-4 py-3">
        <button onClick={() => go('/')} className="text-left">
          <span className="text-xl font-extrabold tracking-tight">PROPLISTIX</span>
          <span className="block text-[11px] uppercase tracking-widest text-emerald-200">
            Lahore property verification
          </span>
        </button>
        <nav className="ml-auto flex items-center gap-2 text-sm">
          <button className="rounded px-3 py-1.5 hover:bg-emerald-800" onClick={() => go('/')}>Listings</button>
          {user && (
            <button className="rounded px-3 py-1.5 hover:bg-emerald-800" onClick={() => go('/saved')}>
              Saved
            </button>
          )}
          {user ? (
            <>
              <span className="hidden px-2 text-emerald-100 sm:inline">Hi, {user.full_name.split(' ')[0]}</span>
              <button className="rounded bg-white px-3 py-1.5 font-semibold text-emerald-900"
                onClick={() => { localStorage.removeItem('proplistix_token'); localStorage.removeItem('proplistix_user'); setUser(null); go('/') }}>
                Log out
              </button>
            </>
          ) : (
            <>
              <button className="rounded px-3 py-1.5 hover:bg-emerald-800" onClick={() => go('/login')}>Log in</button>
              <button className="rounded bg-amber-400 px-3 py-1.5 font-semibold text-emerald-950"
                onClick={() => go('/register')}>Sign up</button>
            </>
          )}
        </nav>
      </div>
    </header>
  )
}

function ListingCard({ listing, user, savedIds, onToggleSave }) {
  const saved = savedIds.includes(listing.id)
  return (
    <article className="overflow-hidden rounded-xl bg-white shadow-sm ring-1 ring-slate-200 transition hover:shadow-md">
      <div className="relative cursor-pointer" onClick={() => go(`/listing/${listing.id}`)}>
        <Cover listing={listing} />
      </div>
      <div className="p-4">
        <div className="flex items-start justify-between gap-2">
          <p className="text-lg font-bold text-emerald-800">{formatPKR(listing.price_pkr)}</p>
          <button aria-label={saved ? 'Remove from saved' : 'Save property'}
            className={`text-xl leading-none ${saved ? 'text-red-500' : 'text-slate-300 hover:text-red-400'}`}
            onClick={() => (user ? onToggleSave(listing.id) : go('/login'))}>
            {saved ? '♥' : '♡'}
          </button>
        </div>
        <h3 className="mt-1 cursor-pointer font-semibold text-slate-800 hover:text-emerald-800"
          onClick={() => go(`/listing/${listing.id}`)}>{listing.title}</h3>
        <p className="mt-1 text-sm text-slate-500">
          {listing.area} · {sizeLabel(listing)}
          {listing.bedrooms > 0 && ` · ${listing.bedrooms} bed · ${listing.bathrooms} bath`}
        </p>
        <p className="mt-2 text-xs text-slate-400">
          Scheme: {listing.scheme_name} · Posted {listing.posted_on} · Source: {listing.source}
        </p>
        <button className="mt-3 w-full rounded-lg bg-emerald-700 py-2 text-sm font-semibold text-white hover:bg-emerald-800"
          onClick={() => go(`/report/${listing.id}`)}>
          Verify this property
        </button>
      </div>
    </article>
  )
}

function ListingsPage({ user, savedIds, onToggleSave }) {
  const [listings, setListings] = useState([])
  const [areas, setAreas] = useState([])
  const [total, setTotal] = useState(0)
  const [error, setError] = useState('')
  const [filters, setFilters] = useState({
    q: '', area: '', property_type: '', bedrooms: '', max_price: '', sort: 'newest',
  })

  useEffect(() => { api('/api/areas').then((d) => setAreas(d.areas)).catch(() => {}) }, [])
  useEffect(() => {
    const params = new URLSearchParams()
    Object.entries(filters).forEach(([k, v]) => { if (v) params.set(k, v) })
    api(`/api/listings?${params}`)
      .then((d) => { setListings(d.listings); setTotal(d.total); setError('') })
      .catch((e) => setError(e.message))
  }, [filters])

  const set = (k) => (e) => setFilters((f) => ({ ...f, [k]: e.target.value }))
  const inputCls = 'rounded-lg border border-slate-300 px-3 py-2 text-sm focus:border-emerald-600 focus:outline-none'

  return (
    <main className="mx-auto max-w-7xl px-4 py-6">
      <section className="rounded-2xl bg-gradient-to-r from-emerald-900 to-emerald-700 px-6 py-8 text-white">
        <h1 className="text-3xl font-extrabold">Buy in Lahore with your eyes open.</h1>
        <p className="mt-2 max-w-2xl text-emerald-100">
          Browse listings, then run a one-click verification: LDA legal status,
          neighbourhood livability and full tax &amp; closing costs — with an
          explanation and data source for every score.
        </p>
        <p className="mt-3 inline-block rounded-full bg-white/15 px-3 py-1 text-xs font-semibold">
          Phase 2 prototype · demo seed listings · 3 of 8 agents live
        </p>
      </section>

      <section className="mt-6 flex flex-wrap gap-3 rounded-xl bg-white p-4 shadow-sm ring-1 ring-slate-200">
        <input className={`${inputCls} min-w-52 flex-1`} placeholder="Search area, scheme or title…"
          value={filters.q} onChange={set('q')} />
        <select className={inputCls} value={filters.area} onChange={set('area')}>
          <option value="">All areas</option>
          {areas.map((a) => <option key={a} value={a}>{a}</option>)}
        </select>
        <select className={inputCls} value={filters.property_type} onChange={set('property_type')}>
          <option value="">All types</option>
          {['House', 'Plot', 'Flat', 'Commercial'].map((t) => <option key={t}>{t}</option>)}
        </select>
        <select className={inputCls} value={filters.bedrooms} onChange={set('bedrooms')}>
          <option value="">Any bedrooms</option>
          {[1, 2, 3, 4, 5, 6].map((n) => <option key={n} value={n}>{n}+ bed</option>)}
        </select>
        <select className={inputCls} value={filters.max_price} onChange={set('max_price')}>
          <option value="">Any price</option>
          <option value="10000000">Up to PKR 1 Crore</option>
          <option value="20000000">Up to PKR 2 Crore</option>
          <option value="40000000">Up to PKR 4 Crore</option>
        </select>
        <select className={inputCls} value={filters.sort} onChange={set('sort')}>
          <option value="newest">Newest first</option>
          <option value="price_asc">Price: low to high</option>
          <option value="price_desc">Price: high to low</option>
          <option value="size_desc">Size: largest first</option>
        </select>
      </section>

      <p className="mt-5 text-sm text-slate-500">{total} demo listing{total === 1 ? '' : 's'} found</p>
      {error && <p className="mt-3 rounded-lg bg-red-50 p-3 text-sm text-red-700">{error}</p>}
      {listings.length === 0 && !error && (
        <div className="mt-6 rounded-xl bg-white p-10 text-center text-slate-500 ring-1 ring-slate-200">
          No properties match your filters.
          <button className="ml-2 font-semibold text-emerald-700"
            onClick={() => setFilters({ q: '', area: '', property_type: '', bedrooms: '', max_price: '', sort: 'newest' })}>
            Clear filters
          </button>
        </div>
      )}
      <section className="mt-4 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
        {listings.map((l) => (
          <ListingCard key={l.id} listing={l} user={user} savedIds={savedIds} onToggleSave={onToggleSave} />
        ))}
      </section>
    </main>
  )
}

function DetailsPage({ id, user, savedIds, onToggleSave }) {
  const [listing, setListing] = useState(null)
  const [error, setError] = useState('')
  useEffect(() => {
    api(`/api/listings/${id}`).then(setListing).catch((e) => setError(e.message))
  }, [id])
  if (error) return <main className="mx-auto max-w-4xl px-4 py-10 text-red-700">{error}</main>
  if (!listing) return <main className="mx-auto max-w-4xl px-4 py-10 text-slate-500">Loading…</main>
  const saved = savedIds.includes(listing.id)
  const specs = [
    ['Price', `${formatPKR(listing.price_pkr)} (${fullPKR(listing.price_pkr)})`],
    ['Size', sizeLabel(listing)],
    ['Type', listing.property_type],
    ['Bedrooms', listing.bedrooms || '—'],
    ['Bathrooms', listing.bathrooms || '—'],
    ['Area / Society', listing.area],
    ['Housing scheme', listing.scheme_name],
    ['Developer', listing.developer],
    ['Posted', listing.posted_on],
    ['Source', `${listing.source} (prototype seed data)`],
  ]
  return (
    <main className="mx-auto max-w-5xl px-4 py-6">
      <button className="text-sm font-semibold text-emerald-700" onClick={() => go('/')}>← Back to listings</button>
      <div className="mt-3 overflow-hidden rounded-2xl bg-white shadow-sm ring-1 ring-slate-200">
        <Cover listing={listing} tall />
        <div className="p-6">
          <div className="flex flex-wrap items-start justify-between gap-3">
            <div>
              <h1 className="text-2xl font-extrabold text-slate-900">{listing.title}</h1>
              <p className="mt-1 text-slate-500">{listing.area}, Lahore · {sizeLabel(listing)}</p>
            </div>
            <p className="text-2xl font-extrabold text-emerald-800">{formatPKR(listing.price_pkr)}</p>
          </div>
          <p className="mt-4 leading-relaxed text-slate-700">{listing.description}</p>
          <dl className="mt-6 grid gap-x-8 gap-y-3 sm:grid-cols-2">
            {specs.map(([k, v]) => (
              <div key={k} className="flex justify-between border-b border-slate-100 pb-2 text-sm">
                <dt className="font-semibold text-slate-500">{k}</dt><dd className="text-right text-slate-800">{v}</dd>
              </div>
            ))}
          </dl>
          <p className="mt-5 text-sm text-slate-500">
            Location: {listing.latitude}, {listing.longitude} ·{' '}
            <a className="font-semibold text-emerald-700 underline" target="_blank" rel="noreferrer"
              href={`https://www.openstreetmap.org/?mlat=${listing.latitude}&mlon=${listing.longitude}#map=15/${listing.latitude}/${listing.longitude}`}>
              View on OpenStreetMap
            </a>
          </p>
          <div className="mt-6 flex flex-wrap gap-3">
            <button className="rounded-lg bg-emerald-700 px-5 py-2.5 font-semibold text-white hover:bg-emerald-800"
              onClick={() => go(`/report/${listing.id}`)}>
              Generate Verification Report
            </button>
            <button className="rounded-lg border border-slate-300 px-5 py-2.5 font-semibold text-slate-700"
              onClick={() => (user ? onToggleSave(listing.id) : go('/login'))}>
              {saved ? '♥ Saved' : '♡ Save property'}
            </button>
          </div>
        </div>
      </div>
    </main>
  )
}

const BADGE_STYLES = {
  Approved: 'bg-emerald-100 text-emerald-800 ring-emerald-300',
  'Under Process': 'bg-amber-100 text-amber-800 ring-amber-300',
  Illegal: 'bg-red-100 text-red-800 ring-red-300',
  'Not Found': 'bg-slate-200 text-slate-700 ring-slate-300',
  'Needs manual review': 'bg-orange-100 text-orange-800 ring-orange-300',
}

function ScoreRing({ score }) {
  const r = 52, c = 2 * Math.PI * r
  const colour = score >= 75 ? '#059669' : score >= 50 ? '#d97706' : '#dc2626'
  return (
    <div className="relative h-32 w-32">
      <svg viewBox="0 0 128 128" className="h-32 w-32 -rotate-90">
        <circle cx="64" cy="64" r={r} fill="none" stroke="#e2e8f0" strokeWidth="11" />
        <circle cx="64" cy="64" r={r} fill="none" stroke={colour} strokeWidth="11"
          strokeLinecap="round" strokeDasharray={c}
          strokeDashoffset={c - (c * score) / 100} />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="text-3xl font-extrabold" style={{ color: colour }}>{score}</span>
        <span className="text-[11px] uppercase tracking-wide text-slate-500">out of 100</span>
      </div>
    </div>
  )
}

function AgentCard({ result }) {
  const unavailable = result.status !== 'Done'
  const badge = result.details?.badge
  return (
    <article className={`rounded-xl p-5 ring-1 ${unavailable ? 'bg-slate-50 ring-slate-200' : 'bg-white ring-slate-200 shadow-sm'}`}>
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h3 className="font-bold text-slate-900">{result.agent}</h3>
        <div className="flex items-center gap-2">
          {badge && (
            <span className={`rounded-full px-3 py-1 text-xs font-bold ring-1 ${BADGE_STYLES[badge]}`}>{badge}</span>
          )}
          {unavailable
            ? <span className="rounded-full bg-slate-200 px-3 py-1 text-xs font-bold text-slate-600">Unavailable</span>
            : <span className="rounded-full bg-emerald-700 px-3 py-1 text-xs font-bold text-white">{result.score}/100</span>}
        </div>
      </div>
      {result.details?.critical_warning && (
        <p className="mt-3 rounded-lg bg-red-50 p-3 text-sm font-semibold text-red-800 ring-1 ring-red-200">
          ⚠ This scheme appears on the LDA list of illegal housing schemes.
        </p>
      )}
      <p className="mt-3 text-sm leading-relaxed text-slate-700">{result.explanation}</p>

      {result.agent === 'Neighbourhood & Accessibility' && result.details?.amenities && (
        <div className="mt-4 space-y-2">
          {Object.values(result.details.amenities).map((a) => (
            <div key={a.label} className="text-sm">
              <div className="flex justify-between text-slate-600">
                <span>{a.label}</span>
                <span>{a.distance_m == null ? 'not found nearby' : `${a.distance_m} m`} · {a.sub_score}/100</span>
              </div>
              <div className="mt-1 h-2 rounded-full bg-slate-200">
                <div className="h-2 rounded-full bg-emerald-600" style={{ width: `${a.sub_score}%` }} />
              </div>
            </div>
          ))}
        </div>
      )}

      {result.agent === 'Dynamic Taxation & Closing Costs' && result.details?.buyer_items && (
        <div className="mt-4 overflow-hidden rounded-lg ring-1 ring-slate-200">
          <table className="w-full text-sm">
            <tbody>
              {result.details.buyer_items.map((i) => (
                <tr key={i.tax_name} className="border-b border-slate-100">
                  <td className="px-3 py-2 text-slate-700">{i.tax_name} ({(i.rate * 100).toFixed(1)}%)</td>
                  <td className="px-3 py-2 text-right font-semibold">{fullPKR(i.amount_pkr)}</td>
                </tr>
              ))}
              <tr className="bg-emerald-50 font-bold text-emerald-900">
                <td className="px-3 py-2">Buyer taxes &amp; closing costs</td>
                <td className="px-3 py-2 text-right">{fullPKR(result.details.buyer_total_pkr)}</td>
              </tr>
              <tr className="font-bold text-slate-900">
                <td className="px-3 py-2">Total incl. price</td>
                <td className="px-3 py-2 text-right">{fullPKR(result.details.total_with_taxes_pkr)}</td>
              </tr>
              <tr className="text-slate-500">
                <td className="px-3 py-2">{result.details.seller_item.tax_name} (seller)</td>
                <td className="px-3 py-2 text-right">{fullPKR(result.details.seller_item.amount_pkr)}</td>
              </tr>
            </tbody>
          </table>
        </div>
      )}

      <p className="mt-4 text-xs text-slate-400">Data source: {result.data_source}</p>
    </article>
  )
}

function ReportPage({ id, user }) {
  const [listing, setListing] = useState(null)
  const [report, setReport] = useState(null)
  const [buyerFiler, setBuyerFiler] = useState('filer')
  const [sellerFiler, setSellerFiler] = useState('filer')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => { api(`/api/listings/${id}`).then(setListing).catch((e) => setError(e.message)) }, [id])

  const generate = async () => {
    setBusy(true); setError('')
    try {
      const data = await api(`/api/listings/${id}/verification`, {
        method: 'POST',
        body: JSON.stringify({ buyer_filer_status: buyerFiler, seller_filer_status: sellerFiler }),
      })
      setReport(data)
    } catch (e) {
      setError(e.message)
    } finally { setBusy(false) }
  }

  if (!listing) return <main className="mx-auto max-w-5xl px-4 py-10 text-slate-500">{error || 'Loading…'}</main>

  return (
    <main className="mx-auto max-w-5xl px-4 py-6">
      <button className="text-sm font-semibold text-emerald-700" onClick={() => go(`/listing/${id}`)}>
        ← Back to property
      </button>
      <h1 className="mt-3 text-2xl font-extrabold text-slate-900">Verification Report</h1>
      <p className="mt-1 text-slate-600">{listing.title} · {formatPKR(listing.price_pkr)} · {listing.area}</p>

      <section className="mt-5 flex flex-wrap items-end gap-4 rounded-xl bg-white p-5 shadow-sm ring-1 ring-slate-200">
        <label className="text-sm font-semibold text-slate-700">
          Buyer filer status
          <select className="mt-1 block rounded-lg border border-slate-300 px-3 py-2"
            value={buyerFiler} onChange={(e) => setBuyerFiler(e.target.value)}>
            <option value="filer">Filer</option><option value="non_filer">Non-filer</option>
          </select>
        </label>
        <label className="text-sm font-semibold text-slate-700">
          Seller filer status
          <select className="mt-1 block rounded-lg border border-slate-300 px-3 py-2"
            value={sellerFiler} onChange={(e) => setSellerFiler(e.target.value)}>
            <option value="filer">Filer</option><option value="non_filer">Non-filer</option>
          </select>
        </label>
        {user ? (
          <button disabled={busy} onClick={generate}
            className="rounded-lg bg-emerald-700 px-5 py-2.5 font-semibold text-white hover:bg-emerald-800 disabled:opacity-60">
            {busy ? 'Running agents…' : report ? 'Re-run verification' : 'Generate Verification Report'}
          </button>
        ) : (
          <button onClick={() => go('/login')}
            className="rounded-lg bg-amber-400 px-5 py-2.5 font-semibold text-emerald-950">
            Log in to generate report
          </button>
        )}
        <p className="w-full text-xs text-slate-400">
          The Master Orchestrator runs the worker agents concurrently. In this Phase 2
          prototype 3 of 8 agents are live; the rest report as Unavailable (NFR-R1).
        </p>
      </section>

      {error && <p className="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-700">{error}</p>}

      {report && (
        <>
          <section className="mt-6 flex flex-wrap items-center gap-6 rounded-2xl bg-white p-6 shadow-sm ring-1 ring-slate-200">
            <ScoreRing score={report.trust_valuation_score} />
            <div className="min-w-64 flex-1">
              <h2 className="text-xl font-extrabold text-slate-900">
                Trust &amp; Valuation Score{report.is_partial ? ' (partial)' : ''}
              </h2>
              <p className="mt-2 text-sm leading-relaxed text-slate-600">
                Based on {report.contributing_agents.length} of 8 agents:{' '}
                {report.contributing_agents.join(', ')}.
                {report.unavailable_agents.length > 0 && (
                  <> Unavailable in this prototype: {report.unavailable_agents.join(', ')}.</>
                )}
              </p>
              <p className="mt-2 text-xs text-slate-400">{report.disclaimer}</p>
            </div>
          </section>
          <section className="mt-6 grid gap-5 lg:grid-cols-2">
            {report.agent_results.map((r) => <AgentCard key={r.agent} result={r} />)}
          </section>
        </>
      )}
    </main>
  )
}

function AuthPage({ mode, setUser }) {
  const isRegister = mode === 'register'
  const [form, setForm] = useState({ full_name: '', email: '', password: '', confirm_password: '' })
  const [showPassword, setShowPassword] = useState(false)
  const [error, setError] = useState('')
  const [fieldErrors, setFieldErrors] = useState({})
  const [notice, setNotice] = useState('')
  const set = (k) => (e) => setForm((f) => ({ ...f, [k]: e.target.value }))
  const inputCls = 'mt-1 w-full rounded-lg border border-slate-300 px-3 py-2.5 focus:border-emerald-600 focus:outline-none'

  const submit = async (e) => {
    e.preventDefault(); setError(''); setFieldErrors({})
    try {
      if (isRegister) {
        await api('/api/auth/register', { method: 'POST', body: JSON.stringify(form) })
        setNotice('Account created successfully. Please log in.')
        setTimeout(() => go('/login'), 900)
      } else {
        const data = await api('/api/auth/login', {
          method: 'POST',
          body: JSON.stringify({ email: form.email, password: form.password }),
        })
        localStorage.setItem('proplistix_token', data.access_token)
        localStorage.setItem('proplistix_user', JSON.stringify(data.user))
        setUser(data.user)
        go('/')
      }
    } catch (err) {
      setError(err.message); setFieldErrors(err.fieldErrors || {})
    }
  }

  const field = (label, key, props = {}) => (
    <label className="block text-sm font-semibold text-slate-700">
      {label}
      <input className={inputCls} value={form[key]} onChange={set(key)} {...props} />
      {fieldErrors[key] && <span className="mt-1 block text-xs font-normal text-red-600">{fieldErrors[key]}</span>}
    </label>
  )

  return (
    <main className="mx-auto max-w-md px-4 py-10">
      <form onSubmit={submit} className="rounded-2xl bg-white p-7 shadow-sm ring-1 ring-slate-200">
        <h1 className="text-2xl font-extrabold text-slate-900">{isRegister ? 'Create account' : 'Welcome back'}</h1>
        <p className="mt-1 text-sm text-slate-500">
          {isRegister ? 'Save properties and view full verification reports.' : 'Log in to access saved properties and reports.'}
        </p>
        <div className="mt-5 space-y-4">
          {isRegister && field('Full Name', 'full_name', { placeholder: 'Enter your full name' })}
          {field('Email', 'email', { placeholder: 'Enter your Email', type: 'email' })}
          <div className="relative">
            {field('Password', 'password', {
              placeholder: 'Enter your password',
              type: showPassword ? 'text' : 'password',
            })}
            <button type="button" aria-label="Show or hide password"
              className="absolute right-3 top-9 text-sm text-slate-500"
              onClick={() => setShowPassword((s) => !s)}>
              {showPassword ? 'Hide' : 'Show'}
            </button>
          </div>
          {isRegister && field('Confirm Password', 'confirm_password', {
            placeholder: 'Confirm your password',
            type: showPassword ? 'text' : 'password',
          })}
        </div>
        {isRegister && (
          <p className="mt-3 text-xs text-slate-400">
            Password: 8–20 characters with uppercase, lowercase, a digit and a special character.
          </p>
        )}
        {notice && <p className="mt-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-800">{notice}</p>}
        {error && <p className="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-700">{error}</p>}
        <button className="mt-6 w-full rounded-lg bg-emerald-700 py-2.5 font-semibold text-white hover:bg-emerald-800">
          {isRegister ? 'Register' : 'Log In'}
        </button>
        <p className="mt-4 text-center text-sm text-slate-500">
          {isRegister
            ? <>Already have an account? <button type="button" className="font-semibold text-emerald-700" onClick={() => go('/login')}>Log in</button></>
            : <>New to PROPLISTIX? <button type="button" className="font-semibold text-emerald-700" onClick={() => go('/register')}>Sign up</button></>}
        </p>
      </form>
    </main>
  )
}

function SavedPage({ user, savedIds, onToggleSave }) {
  const [listings, setListings] = useState([])
  useEffect(() => {
    if (user) api('/api/me/saved').then((d) => setListings(d.listings)).catch(() => {})
  }, [user, savedIds])
  if (!user) {
    return (
      <main className="mx-auto max-w-3xl px-4 py-12 text-center text-slate-600">
        Please <button className="font-semibold text-emerald-700" onClick={() => go('/login')}>log in</button> to see saved properties.
      </main>
    )
  }
  return (
    <main className="mx-auto max-w-7xl px-4 py-6">
      <h1 className="text-2xl font-extrabold text-slate-900">Saved properties</h1>
      {listings.length === 0
        ? <p className="mt-4 text-slate-500">No saved properties yet — tap the heart on any listing.</p>
        : (
          <section className="mt-5 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {listings.map((l) => (
              <ListingCard key={l.id} listing={l} user={user} savedIds={savedIds} onToggleSave={onToggleSave} />
            ))}
          </section>
        )}
    </main>
  )
}

export default function App() {
  const route = useHashRoute()
  const [user, setUser] = useState(() => {
    try { return JSON.parse(localStorage.getItem('proplistix_user')) } catch { return null }
  })
  const [savedIds, setSavedIds] = useState([])

  useEffect(() => {
    if (user) {
      api('/api/me/saved')
        .then((d) => setSavedIds(d.listings.map((l) => l.id)))
        .catch(() => setSavedIds([]))
    } else setSavedIds([])
  }, [user])

  const onToggleSave = async (id) => {
    try {
      const data = await api(`/api/listings/${id}/save`, { method: 'POST' })
      setSavedIds((ids) => (data.saved ? [...ids, id] : ids.filter((x) => x !== id)))
    } catch { /* surfaced on next action */ }
  }

  let page
  const listingMatch = route.match(/^\/listing\/(\d+)$/)
  const reportMatch = route.match(/^\/report\/(\d+)$/)
  if (listingMatch) page = <DetailsPage id={listingMatch[1]} user={user} savedIds={savedIds} onToggleSave={onToggleSave} />
  else if (reportMatch) page = <ReportPage id={reportMatch[1]} user={user} />
  else if (route === '/login') page = <AuthPage mode="login" setUser={setUser} />
  else if (route === '/register') page = <AuthPage mode="register" setUser={setUser} />
  else if (route === '/saved') page = <SavedPage user={user} savedIds={savedIds} onToggleSave={onToggleSave} />
  else page = <ListingsPage user={user} savedIds={savedIds} onToggleSave={onToggleSave} />

  return (
    <div className="min-h-screen bg-slate-100 text-slate-900">
      <Header user={user} setUser={setUser} />
      {page}
      <footer className="mt-12 bg-emerald-950 py-6 text-center text-sm text-emerald-200">
        PROPLISTIX · UCP BSDS Final Year Project · Group F26DS013 · Phase 2 prototype with demo seed data
        <span className="block text-xs text-emerald-300/80">
          Verification reports are decision support only — not legal, financial or religious advice.
        </span>
      </footer>
    </div>
  )
}
