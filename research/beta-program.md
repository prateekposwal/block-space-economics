# BSAHI Beta Program — Plan, Record & Owner Runbook

**Status:** LIVE · **Registration:** private, by email to
**beta@bitcoinsahi.com** (since 2026-12-29; previously a public GitHub issue —
see §7 migration)
**Pages:** beta.html (register) · beta-login.html (access) ·
products/send-widget.html · products/sccr-index.html
**Tooling:** `tools/agents/27-beta-manager.js` (operator-run, local only)

---

## 1. What the beta is

**First 100 users** get free access to the Send Widget and the SCCR Index for
**six months**. No card required. After the 100th, new registrations go to a
waitlist. Expiry/plan/cap are parameters (`BETA_CAP`, `FREE_MONTHS` in
beta-manager), not hardcoded in the pages.

## 2. How registration works now (private by default)

```
visitor fills beta.html form
    │  form only composes a pre-filled email (mailto:) — nothing is sent
    │  by the site, nothing is posted publicly
    ▼
visitor presses send → beta@bitcoinsahi.com inbox (private)
    │
    ▼
operator runs beta-manager locally (§5) ──► private/beta-ledger.json
    │                                        (gitignored: name/email/raw key)
    ├──► data/beta-users.json   PUBLIC roster: spot/product/plan/expiry +
    │                           SHA-256 hash of the key. No PII, no raw key.
    └──► data/beta-status.json  PUBLIC counts only (registered/cap/open)
    │
    ▼
operator emails the key privately to the registrant → beta-login.html
    │  browser hashes the presented key (js/beta-gate.js) and matches it
    ▼  against the public roster; active + unexpired → unlocked
product pages
```

Rules that keep this private:

- **Never** register anyone via a public GitHub issue, and never post a name,
  email, or key in an issue/PR/commit message. The old issue template is
  deleted and `.github/workflows/beta-register.yml` is a deprecated no-op
  stub (manual dispatch only, prints a notice).
- **Never run beta-manager in GitHub Actions** or any ephemeral environment:
  the private ledger would be created there and lost, and dedupe/cap/spot
  numbering (which read the ledger) silently reset. That is exactly what the
  old workflow did.
- `private/` is gitignored. The ledger is the only place name/email/raw key
  exist — **back it up privately** (encrypted). If it is lost you cannot
  re-send keys, dedupe by email, or tell who holds which spot.

## 3. Data model

Public roster `data/beta-users.json` (schema `bsahi.beta-users/2`, deployed):

```json
{ "id": "beta-0001", "label": "Beta #1", "key_sha256": "<hex>",
  "product": "both", "plan": "beta-free-6mo", "spot": 1,
  "registered_at": "ISO", "expiry": "ISO (+6 months)", "active": true }
```

Private ledger `private/beta-ledger.json` (never committed/deployed): same
plus `email`, `name`, raw `key`, `source`. Keys are random 32-byte
base64url (`crypto.randomBytes`), **not** derived from the email, so a leaked
key reveals no identity and cannot be forged from a known address.

## 4. Honest limits (static-site reality)

- **Client-side key check is not access control.** GitHub Pages serves the
  product pages and data to anyone who requests the URL; the gate
  (`js/beta-gate.js`) only hides/reveals UI in the browser. It keeps casual
  visitors in the funnel and, with hashed keys, means the public roster
  contains nothing worth stealing — but it must never be described as
  securing the underlying content, and nothing sensitive may live behind it.
- **Registration is manual.** Spot is confirmed only when the operator
  replies with a key. There is no automated confirmation email.
- **Known bug — spot numbering reads the ledger, not the roster.** If
  `private/beta-ledger.json` is missing/empty where you run beta-manager, the
  next registration is numbered spot 1 / `beta-0001` again and
  `beta-status.json` resets its count, even though the roster already has
  users. Before registering anyone on a new machine, restore the real ledger
  (or reconstruct it) and sanity-check `--status` against the roster.
  Proper fix (not yet done): derive next spot/id from the roster maximum.
- **Known bug — `js/beta-nav.js` is stale.** It still tries to decode keys as
  `email|spot|bsahi-beta` and match roster entries by `email`, neither of
  which exists in the current random-key/hashed-roster scheme, so the
  logged-in nav chip will not recognise current keys. The gate
  (`js/beta-gate.js`) and beta-login are correct. Fix beta-nav to hash-and-
  match like the gate.
- **For true self-serve automation** a backend is required (e.g. a
  Cloudflare Worker or hosted form endpoint + private datastore + email
  sending). That needs an owner-created account and a secret held server-side
  — never in this repo or in client JS. Until then, email registration above
  is the private path.

## 5. Owner runbook

All commands run **locally, in the checkout that holds the real
`private/beta-ledger.json`**. After any change to the roster/status, commit
and push `data/beta-users.json` + `data/beta-status.json` only — never
`private/`.

### Issue a key (new registration email received)

```bash
# 1. Sanity: status should agree with the roster before you add anyone
node tools/agents/27-beta-manager.js --status

# 2. Register (email, name, product, source). Prints spot/expiry/key once.
node tools/agents/27-beta-manager.js --register "user@x.com" "Name" "both" "email"

# 3. Verify the issued key works against the roster
node tools/agents/27-beta-manager.js --verify "<key>"

# 4. Commit + push the public roster/status, then email the key privately
#    to the registrant (spot, expiry, login URL). Never post it publicly.
```

Duplicate email → returns `status:"duplicate"` with the existing spot and no
key; re-send the key from the ledger, or rotate (below) if exposure is
suspected. Beyond the cap → `status:"waitlist"`, no key; reply accordingly.

### Revoke a key

Set `"active": false` on the user's entry in `data/beta-users.json` (and in
the ledger), commit + push. Verification then fails with "account not
active" and the gate drops the stored key. (There is no `--revoke` CLI yet.)

### Rotate a key (lost, shared, or ever posted publicly)

1. Generate a replacement and its hash:
   `node -e "const c=require('crypto');const k=c.randomBytes(32).toString('base64url');console.log(k);console.log(c.createHash('sha256').update(k).digest('hex'))"`
2. Replace `key_sha256` on the user's roster entry with the new hash; update
   `key` in the ledger. The old key stops working as soon as this is pushed.
3. Commit + push, then email the new key privately to the registered
   address. Confirm identity first if the request didn't come from that
   address.

### Extend / inspect

- Extend a user: edit `expiry` in both roster and ledger, commit + push.
- List registrations (PII — terminal only, never paste publicly):
  `node tools/agents/27-beta-manager.js --list`

## 6. Parameters

| Parameter | Value | Where |
|---|---|---|
| Beta cap | 100 | `beta-manager.js` `BETA_CAP` |
| Free months | 6 | `beta-manager.js` `FREE_MONTHS` |
| Plan name | beta-free-6mo | registration |
| Public roster | data/beta-users.json | beta-manager |
| Private ledger | private/beta-ledger.json (gitignored) | beta-manager |
| Status counts | data/beta-status.json | beta-manager |

## 7. Migration from public-issue registration (owner actions)

Before 2026-12-29 registration ran through a public GitHub issue: name +
email in the issue body, key posted in a public closing comment, processed
by the now-deprecated workflow. The roster in this repo's history is already
PII-free (hashed keys only; verified 2026-12-29 — one entry, spot 1), so no
repo-history purge is needed for `data/beta-users.json`. Still to do:

1. **Audit public issues** for beta registrations (title `Beta: …` / label
   `beta`). For each: note the registrant, then delete the issue if GitHub
   admin permissions allow (closing alone leaves name/email/key readable),
   or at minimum edit out the personal data and key. Deletion does not purge
   search-engine caches, scrapes, or notification emails already sent.
2. **Rotate every key that was ever posted publicly** (§5) — including
   checking whether the current spot-1 key was ever exposed — and email the
   replacement privately. Treat any publicly posted key as compromised.
3. **Confirm the real ledger exists** on the operator machine and matches
   the roster (1 registered). If it doesn't, reconstruct it before the next
   registration (§4 bug) and re-issue keys you cannot recover.
4. Confirm **beta@bitcoinsahi.com actually receives mail** and is monitored —
   it is now the only registration path.

## 8. Follow-ups

- [x] Private email registration (beta.html mailto) + privacy/terms updated
- [x] Public issue template deleted; beta-register workflow deprecated
- [x] Hashed, PII-free public roster + client-side hash verification
- [ ] Owner migration steps in §7 (issue audit, key rotation, ledger check)
- [ ] Fix beta-manager spot numbering to derive from roster maximum
- [ ] Fix `js/beta-nav.js` to hash-and-match current keys
- [ ] Optional: backend form endpoint (owner account + server-side secret)
      for automated private registration/confirmation email
- [ ] /developers page with embed docs + beta access

---

*Bitcoin Sahi — beta program plan, record & runbook. Registration privatised
2026-12-29.*
