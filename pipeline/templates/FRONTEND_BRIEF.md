# Frontend Brief & Full UI Interaction Inventory

## 1. Real Product References (3 real shipped product screenshots recommended)
- Reference 1: `<path or URL>` — What to borrow (layout hierarchy / typography / spacing / density):
- Reference 2: `<path or URL>` — What to borrow:
- Reference 3: `<path or URL>` — What to borrow:

## 2. Real Brand Assets Inventory (Never fabricate missing facts)
- **Supplied real assets** (logos, real product screenshots, verified pricing/metrics, real copy):
- **Absent assets** (use honest replaceable slots and list at handoff; never invent testimonials, fake metrics, or fake logo walls):
- **Surface Mode** (pick one): `Persuade` (landing/pricing) / `Operate` (app/dashboard) / `Read` (docs/editorial) / `Experience` (showcase)

## 3. Full Interaction & 5-State Matrix (`real` P1 discipline: zero half-wired dead buttons)

| UI Control / Form / Route | 5 UI States (Empty / Loading / Error / Overflow / Unauthorized) | Backend Endpoint & Validation | Domain State Machine | Auth / Concurrency / Idempotency | Scope (In-Scope / Deferred & Hidden) |
|---|---|---|---|---|---|
| Example: Checkout button | Disabled spinner while pending; actionable error message; 401 -> login | `POST /api/orders` | `Order: DRAFT -> PAID` | Session + `Idempotency-Key` | In-Scope |

## 4. Delivery Checklist
- [ ] Hero or 3 candidate directions rendered and screenshot-reviewed before building remaining sections.
- [ ] On redesigns, all existing links, forms, and routes inventoried and verified preserved.
- [ ] Deterministic UI check clean (`impeccable audit/critique/harden` or `sloplint.mjs --render`).
- [ ] Driven end-to-end in a real browser across multiple widths, with automated test suite passing simultaneously.
