# Jotsort security

How Jotsort, an AI organizer for students, protects the people who use it.

Jotsort's source code is private on purpose: several of its defenses only work if attackers don't know exactly how they're set up. This repo explains the approach at a level that's useful to read without helping anyone get around it.

📄 **[Jotsort: 19 Layers of Defense (public edition, PDF)](Jotsort-Security-Public-Edition.pdf)**, a plain-English walkthrough with a key to the jargon on every slide.

## At a glance

<!-- stats:start -->

| | |
|---|---|
| Layers of defense | 19, in five groups from the browser to the database |
| Attackers reported to AbuseIPDB (last 90 days) | 20+ |
| Addresses blocked automatically (last 90 days) | 25+ |
| Passwords stored | 0 (sign-in is through Google) |

<!-- stats:end -->

<!-- stats-date:start -->

*Figures updated daily, rounded down. Last update: 2026-12-09 (UTC).*

<!-- stats-date:end -->

## The five groups

**1. At the browser and the edge.** A strict Content Security Policy, pinned third-party code (Subresource Integrity), HSTS and anti-framing headers. Attackers are blocked automatically at Cloudflare's edge, for longer each time they return, and every new attacker is checked against AbuseIPDB and GreyNoise threat intelligence.

**2. Catching attackers.** Decoys sit where attackers look, filled with convincing invented data and served slowly, so every visit is caught and the attacker's time is wasted. Every planted credential is unique, so any use of one raises an alert that says where it was taken, and a decoy record inside the database reveals if the database is ever copied. Confirmed attacks are reported to AbuseIPDB so other sites can block them too.

**3. Identity and sessions.** Google sign-in with full token verification, invite-only sign-up, random session tokens stored only as hashes in locked-down cookies, step-up sign-in for admin tools, per-user device lists, new-device alerts, and CSRF protection on every change.

**4. Protecting the data.** Every database query is scoped to the signed-in user. Notes are encrypted with AES-256-GCM using a separate key per account. Rate limits and spending caps stop guessing attacks and runaway costs, and secrets never ship to the browser or the repository.

**5. Recovery and accountability.** Error monitoring with alerts, a 30-day trash, a hash-chained, tamper-evident audit log, a plain-language privacy policy, and a disclosure policy with safe harbor for researchers.

## Reporting a vulnerability

Please use the report form on Jotsort's security page. It's listed in the site's `/.well-known/security.txt`. Good-faith research is welcome and covered by safe harbor.

## Built with

Cloudflare Workers, D1, Web Crypto, Web Push and the Claude API.
