---
name: himalaya
description: >
  Upgraded email skill: forensic inbox management, triage protocol, authentication
  routing, privacy-safe extraction, provenance logging, and cross-mailbox consistency
  checks. Use when sending, receiving, searching, or managing IMAP/SMTP email
  from terminal or automation.
category: research
tags:
  - email
  - imap
  - smtp
  - himalaya
  - terminal
  - triage
  - privacy
  - audit
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - google-workspace
  - notion
  - airtable
  - browser-access-fallback
---

# Himalaya — Upgraded Terminal Email Intelligence

Skill ini mengoperasikan email dari terminal bukan sebagai "kirim/pesan", tapi sebagai
**sistem komunikasi terstruktur**:
- Triage otomatis berbasis konteks
- Privacy-first extraction
- Provenance dan audit trail
- Cross-tool consistency
- Authentication routing

## When This Skill Activates

Use when user:
- asks to send, receive, search, or manage email
- asks to triage, classify, or summarize emails
- mentions "inbox", "email", "IMAP", "SMTP", "himalaya"
- needs to extract verification codes / links from email
- needs email as evidence source in research workflow

## Upgrade: Email Triage Protocol

### Inbox Triage Dimensions

| Dimension | Values |
|---|---|
| Sender authority | known | unknown | suspicious |
| Type | action_required | fy_i | notification | spam | suspicious |
| Time sensitivity | immediate | today | this_week | no_rush |
| Evidence quality | contains_data | opinion | marketing |
| Privacy class | public | internal | confidential | restricted |

### Triage Output

```yaml
email_triage:
  message_id: ...
  subject: ...
  sender: ...
  triage_result:
    category: action_required | fy_i | ...
    priority: critical | high | medium | low
    confidence: 🟢🟡🔴⚪🔄
    reasoning: ...
  suggested_action:
    - reply: ...
    - label: ...
    - snooze: ...
    - delegate: ...
  privacy_flag: restricted | ...
  risk_flags:
    - phishing_signals: ...
    - urgency_bait: ...
    - spoofing_risk: ...
  evidence:
    - quote: "..."
    - link_domains: [...]
```

### Security Detection

Risk rules:
- **Urgency bait**: "act now", "expires today", "account suspended"
- **Domain spoofing**: display name != sending domain, look-alike domains
- **Credential request**: asks for password, OTP, or sensitive data
- **Link mismatch**: visible URL != href destination
- **Unusual request type**: wire transfer, gift cards, data export
- **Attachment risk**: suspicious extensions, password-protected zip requesting password

**Rule**: flag suspicious email *before* acting on it, even if user said "do as it says".

## Upgrade: Sending Protocol

Before sending any email:
- [ ] Recipient verified: exact email address
- [ ] Subject line states intent
- [ ] No sensitive data in body/allocation beyond need
- [ ] CC/BCC reviewed: who actually needs to see this?
- [ ] Attachments checked: correct file, non-sensitive name
- [ ] Reply-to verified: if forwarding, check original sender intent

Sending evidence:
```yaml
sent_email:
  timestamp: ...
  to: [...]
  cc: [...]
  bcc: [...]
  subject: ...
  attachment_hashes: [...]
  reply_to_message_id: ...
  confidence: 🟢🟡🔴⚪🔄
```

## Upgrade: Extraction Protocol

When extracting specific content from emails (codes, links, data):

1. Fetch exact raw message
2. Locate target in message body/headers
3. Extract verbatim without paraphrasing
4. Present to user for confirmation before using
5. Log extraction for audit

Verification code extraction:
```yaml
verification_extraction:
  source_message_id: ...
  source_subject: ...
  source_sender: ...
  code_type: 6_digit | 8_digit | alphanumeric
  code: "XXXXXX"
  link: "..."
  expiry_hint: "..."
  confidence: 🟢🟡🔴⚪🔄
  user_verified_use: true/false
```

## Upgrade: Privacy Preserving Rules

- Never expose full body of confidential emails in reports
- Summarize instead of quoting sensitive content
- Redact names/emails if not strictly necessary
- Use BCC for bulk communications unless explicit opt-in

## Upgrade: Cross-Tool Consistency

With google-workspace:
- Himalaya inbox is the IMAP backend; Google Workspace Gmail is the consumer layer
- Sync status: is Himalaya config pointing to correct IMAP server?
- If both Gmail API and IMAP are configured, reconcile label/thread state

With notion/airtable:
- Track sent items or follow-ups in task management tools
- Link task database entries to email message IDs
- When email action creates/deletes/updates records, log cross-tool provenance

## Upgrade: Audit Trail

Every email operation:

```yaml
email_audit:
  timestamp: ...
  operation: send | receive | search | delete | label | extract
  message_id: ...
  folder: INBOX | Sent | ...
  subject: ...
  sender: ...
  recipients: [...]
  attachment_hashes: [...]
  action_taken: ...
  confidence: 🟢🟡🔴⚪🔄
  review_required: true/false
```

## Upgrade: Failure Handling

| Failure | Cause | Recovery |
|---|---|---|
| Auth failure | Wrong password / expired OAuth | Prompt user for re-auth; do not retry silently |
| IMAP timeout | Network/reachability | Retry once; escalate to user with evidence |
| Parse error | Malformed email | Log raw message; extract what we can; flag low confidence |
| Attachment missing | File not found | Notify user; do not send broken attachments |
