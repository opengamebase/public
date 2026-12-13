# Copyright, Infringement Notice & Takedown Policy

> **Not legal advice.** This is an operational policy for a pre-alpha open-source project. Rights
> holders should consult their own counsel. Nothing here waives any statutory right or creates
> liability beyond applicable law.

## 0. Scope — read this first

**Today:** `opengamebase.com` is a static UI prototype. It does **not** host a catalog, accept
uploads, run a submission pipeline or hold user accounts. The only material we publish is this
repository (specification, reference code, documentation, brand assets) and the static pages.

**We still accept and act on infringement notices** about that published material — for example a
logo, a screenshot, a document or a code fragment. If you believe anything we publish infringes
your rights, tell us and we will review it and remove or delist it where appropriate.

**When a hosted service exists**, the full process in the specification applies: §11.7 (notice →
takedown within 4 hours → verification → notification of both parties → audit trail), §19.7
(`dmca_case_id` in `submission_events`, `attribution.txt` returning 410), and RV-11.3 (a delisted
item leaves the search index immediately while its detail page stays reachable with a neutral
"delisted" notice). Those are **contract requirements for a future service, not a current SLA**.

## 1. How to send a notice — "please remove / delist this"

**Current channel (the official repository is private):**
Contact the repository owner privately through the GitHub project profile and state clearly
that the message is a legal notice:

```
https://github.com/opengamebase
```

A structured GitHub issue form (`takedown.yml`) and the repository Security tab are prepared
in the engineering tree, but they are **not anonymously reachable** while the official
repository remains private. Do not treat those repository URLs as a working public intake
path today. A monitored `contactLegal` mailbox and a registered copyright agent are listed
as pre-launch blockers in `docs/LEGAL.md`. No mailbox or agent address is invented or
published here. `contactLegalConfigured` in `packages/ogb-identity/identity.json` remains
`false`.

If your notice contains personal data or confidential evidence, do **not** paste it into a
public page or public issue. Use the project-profile private contact and include only what is
needed to identify the material and reach you.

**Not accepted:** social-media direct messages, replies to release posts, or messages to
individual contributors. Only the current channel above is offered as intake today. This is
not a delivery guarantee and not legal advice.

## 2. What to include

To act quickly we need the same core evidence set that most jurisdictions expect (the US DMCA
§512(c)(3) elements are a useful superset):

1. Your physical or electronic signature.
2. Identification of the copyrighted work (or a representative list for multiple works).
3. Identification of the material you believe infringes, with the **exact URL** and, where useful,
   a screenshot or line reference — enough for us to locate it.
4. Your name, organisation (if any), postal address, telephone number and email.
5. A statement that you have a **good-faith belief** the use is not authorised by the rights
   holder, its agent or the law.
6. A statement that the information is accurate and that you are the rights holder or authorised
   to act for them (under penalty of perjury where that concept applies locally).
7. If you are also reporting trademark, publicity-rights or database-right claims, say so
   separately and include the registration or other basis.

**Minimise personal data.** We need enough to identify and contact you; we do not need identity
documents, full addresses of third parties or unrelated material. We do not publish the reporter's
identity on any page — public pages use a neutral reason such as "delisted following a rights
notice" (spec §11.7).

## 3. What we do

| Stage | Static-site stage (today) | Hosted service (future, spec §11.7) |
|---|---|---|
| Acknowledge | Target: **5 business days** | Automatic acknowledgement |
| Initial action | Temporarily hide / remove the disputed repository or site material while we verify | **Delist within 4 hours**, before verification; remove from search immediately |
| Notify involved parties | Via the repository thread / private channel | Author + reporter, with case id |
| Counter-notice | Same channel, see §4 | Formal counter-notice workflow |
| Restore / keep down | After review, restore or keep removed; record the decision | Restore after a valid counter-notice and the applicable waiting period, otherwise permanent delist |
| Audit trail | Git history + issue thread | `submission_events` + `dmca_case_id`; attribution evidence retained (§19.7) |

We may request clarification if a notice is incomplete, but we will not use an incomplete notice
as a reason to ignore an otherwise identifiable claim. Where a notice is manifestly abusive we may
decline it and explain why.

## 4. Counter-notice (if your material was removed)

If you believe material was removed by mistake, send a counter-notice through the same channel
containing: your signature; identification of the removed material and its former location; a
good-faith statement that removal was a mistake or misidentification; your contact details; and,
where applicable law requires, consent to the jurisdiction of the relevant court. We will forward
it to the original reporter and restore the material after the applicable statutory or reasonable
waiting period if no further action is notified. Under Chinese law (Civil Code art. 1196) the
restoration follows a reasonable period without a complaint or litigation notice; the exact period
must be confirmed by counsel.

## 5. Repeat infringers and bad-faith notices

- **Repeat-infringer policy.** Once accounts and submissions exist, we will terminate, in
  appropriate circumstances, accounts of repeat infringers, and keep a record of the decisions.
  Today there are no accounts; for repository contributions the equivalent is handled under
  `CODE_OF_CONDUCT.md` and contributor moderation. Registration of a DMCA designated agent and a
  published repeat-infringer policy are **pre-launch blockers** (`docs/LEGAL.md` §5).
- **Wrongful notices.** A knowingly material misrepresentation may expose the reporter to
  liability (for example DMCA §512(f) damages, or equivalent local rules). We may restrict abusive
  reporters and preserve the notice as evidence.
- **No admission.** Acting on a notice is a mitigation step, not an admission of liability or a
  determination of ownership. We do not adjudicate disputed ownership; we defer to the parties or
  a competent authority.

## 6. Other jurisdictions

One intake, common evidence set, local rules applied on top:

| Jurisdiction | Instrument | Local addition |
|---|---|---|
| United States | DMCA §512(c), §512(g), §512(i) | Designated agent, counter-notice procedure, repeat-infringer policy |
| European Union | DSA Reg. (EU) 2022/2065 Art. 16/17/20; DSM Directive Art. 17 | Statement of reasons, internal complaints, transparency reporting once thresholds apply |
| United Kingdom | UK GDPR; Online Safety Act 2023 | Children and illegal-content duties if a UGC service is operated |
| China | Civil Code art. 1194–1197; Regulations on Protection of the Right of Communication through Information Network art. 14–17; PIPL | Notice → necessary measures → counter-notice → restoration; good-faith declaration; personal-data minimisation |
| Brazil | Marco Civil da Internet, Lei 12.965/2014 art. 19 | Judicial order generally required for third-party content liability; voluntary removal preserved |
| Canada | Copyright Act notice-and-notice | Forwarding obligations differ from takedown |
| India | IT Act 2000 §79; Intermediary Rules 2021 | Grievance officer and local timelines where applicable |
| Japan / Korea / Australia / Singapore | Provider-liability and safe-harbour regimes | Local forms, deadlines and language may apply |

Applicability, deadlines, designated contacts and reporting duties are **pre-launch counsel work**,
not settled by this document. We accept notices in English and Chinese; we will make a reasonable
effort to understand notices in other languages and may ask for a translation.

### 中国法域补充说明（中文）

依据《中华人民共和国民法典》第 1194–1197 条与《信息网络传播权保护条例》第 14–17 条，
权利人可向平台提交**通知**，并提供权属证明、侵权材料的准确定位信息及真实性、善意声明；
平台应采取删除、屏蔽、断开链接等必要措施并转送通知。被指侵权方可提交**反通知**
（不存在侵权行为的声明与相应证明），平台在合理期限内未收到投诉或诉讼通知的，应终止
已采取的措施。虚假通知造成损失的，通知人依法承担责任；我们保留通知与处理记录，
且不在公开页面披露举报人身份。具体期限、形式与主管机关要求以适用法律及有资质法务
意见为准。

## 7. Relationship to other policies

- Privacy of reporters and subjects: `docs/PRIVACY.md`
- Content eligibility and licences: `docs/CONTENT_POLICY.md`
- Name, logo and fork renaming: `docs/TRADEMARK.md`
- Overall disclaimer and pre-launch blockers: `docs/LEGAL.md`
- Security vulnerabilities (a different channel): `SECURITY.md`
- Specification obligations: §11.7, §19.7, §22.4, Appendix F

---

*Document status: operational baseline, pre-alpha. Counsel review: pending.*
