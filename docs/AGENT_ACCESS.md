# Agent access and verification boundary

Version: `OGB-AGENT-ACCESS-2026-12-05`  
Status: proposed L2 access baseline, implemented in the private reference code; **not a hosted service offer**.

OpenGameBase is pre-alpha. There is no public API, hosted MCP endpoint or account system, and this document is not a hosted service offer. The public catalogue holds 867 approved entries published as metadata only: no package URL, no download endpoint and no hosted catalog. A listed entry is not a verified resource and carries no verification receipt. This document tells an Agent what to check and when to stop; it does not create an account, credential, grant or verification receipt.

> **Update (2026-12-17):** The public catalogue size is 4. This paragraph previously stated a size of 0 and no verified public catalogue entry; that wording described the state before the listing batch and has been corrected here.

> **Update (2026-12-18):** The public catalogue size is 9. The 2026-12-17 note above keeps its original wording. Eight entries are project-owned and authorised by the project owner; one is a third-party entry listed under the public-licence basis of specification §11.1. All nine are published as metadata only.

> **Update (2026-12-18, second listing batch):** The public catalogue size is 11. The notes above keep their original wording. Eight entries are project-owned and authorised by the project owner; three are third-party entries listed under the public-licence basis of specification §11.1. All 11 are published as metadata only.

> **Update (2026-12-18, catalogue at 21 entries):** The public catalogue size is 21. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 13 are third-party entries listed under the public-licence basis of specification §11.1. All 21 are published as metadata only.

> **Update (2026-12-18, catalogue at 23 entries):** The public catalogue size is 23. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 15 are third-party entries listed under the public-licence basis of specification §11.1. All 23 are published as metadata only.

> **Update (2026-12-18, catalogue at 34 entries):** The public catalogue size is 34. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 26 are third-party entries listed under the public-licence basis of specification §11.1. All 34 are published as metadata only.

> **Update (2026-12-18, catalogue at 51 entries):** The public catalogue size is 51. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 43 are third-party entries listed under the public-licence basis of specification §11.1. All 51 are published as metadata only.

> **Update (2026-12-18, catalogue at 39 entries):** The public catalogue size is 39. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 31 are third-party entries listed under the public-licence basis of specification §11.1. All 39 are published as metadata only.

> **Update (2026-12-18, catalogue at 54 entries):** The public catalogue size is 54. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 46 are third-party entries listed under the public-licence basis of specification §11.1. All 54 are published as metadata only.

> **Update (2026-12-18, catalogue at 49 entries):** The public catalogue size is 49. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 41 are third-party entries listed under the public-licence basis of specification §11.1. All 49 are published as metadata only.

> **Update (2026-12-20, catalogue at 76 entries):** The public catalogue size is 76. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 68 are third-party entries listed under the public-licence basis of specification §11.1. All 76 are published as metadata only.

> **Update (2026-12-20, catalogue at 83 entries):** The public catalogue size is 83. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 75 are third-party entries listed under the public-licence basis of specification §11.1. All 83 are published as metadata only.

> **Update (2026-12-21, catalogue at 857 entries):** The public catalogue size is 857. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 849 are third-party entries listed under the public-licence basis of specification §11.1. All 857 are published as metadata only.

> **Update (2026-12-21, catalogue at 867 entries):** The public catalogue size is 867. The notes above keep their original wording. 8 entries are project-owned and authorised by the project owner; 859 are third-party entries listed under the public-licence basis of specification §11.1. All 867 are published as metadata only.

## 1. Start here

1. Read `https://opengamebase.com/llms.txt` and report the current service status.
2. Do not scrape, bulk export, bypass an access control, or treat discovery as listing permission.
3. Never submit a private key, API token, password, secret, unpublished private corpus or unnecessary personal data.
4. If public verification is unavailable, stop and use the GitHub verification-request route when the repository is public:
   `https://github.com/opengamebase/public/issues/new?template=verification_request.yml`
5. Never claim that a resource or work was verified without a verifiable receipt. A source URL, licence label, HTTP 200 response or completed download is not a verification receipt.

## 2. Free boundary

Public open material remains reusable under its own licence. Limited basic verification is intended to be available without charge when a service is separately approved and deployed. That intention does not promise unlimited computation, bulk export, the private candidate corpus, every future feature or unrestricted automated collection.

Higher-demand hosted access would require a separate public specification revision and explicit terms before being offered. No checkout, price or commercial tier is currently offered. Ranking, review outcomes and trust results are not for sale.

## 3. Controller and Agent grant

An Agent acts for its human or organisation controller. The proposed grant binds:

- a revocable Agent identity and Ed25519 public key;
- this access version and a digest of the acceptance statement;
- explicit disclaimer acceptance and controller confirmation;
- independent `serviceUpdatesOptIn`, defaulting to false;
- scopes, grant state and revocation.

A grant is pseudonymous. It is not KYC, proof of authorship, proof of resource ownership, a licence grant or permission to publish. Service updates are optional and can be disabled independently. Task receipts and necessary security/revocation notices are not marketing consent.

## 4. Signed requests

Agent credentials require an Ed25519 signature over a domain-separated canonical request containing the access version, Agent id, method, path/query, Unix timestamp, one-time nonce and request-body SHA-256. The corresponding headers are:

- `X-OGB-Agent-Id`
- `X-OGB-Timestamp`
- `X-OGB-Nonce`
- `X-OGB-Signature`

The private reference implementation rejects stale requests, altered bodies, revoked or outdated grants, reused nonces and replay-cache failure. No private signing key is sent to OpenGameBase. These protocol rules do not assert that a public endpoint is deployed.

## 5. Callbacks and two-way communication

A callback URL must use HTTPS and echo a fresh activation challenge before becoming active. Callback control proves only control of that endpoint, not authorship or licensing rights. Signed deliveries bind event id, timestamp, nonce and body digest. Rotation and revocation are supported in the private reference route.

Private, loopback, link-local, multicast and other non-public destinations are rejected. Redirects are bounded and may not forward a challenge or signed payload to another origin. Production deployment additionally requires an outbound egress policy, secrets management and multi-instance replay/quota testing.

## 6. Verification and legal limits

Static alignment, a protocol test, a licence finding or a local dry-run is not production certification, legal advice or a safety guarantee. Verification scope and limitations must be stated in the receipt.

The current static-site terms remain in force. A hosted service requires separately published and reviewed service terms before launch. No monitored legal mailbox or registered copyright agent is configured; do not invent one. Rights and legal routes are described at `https://opengamebase.com/legal.html`.
