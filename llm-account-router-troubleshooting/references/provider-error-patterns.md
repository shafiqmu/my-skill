# Provider Error Patterns — observed log signatures

Real transcript excerpts from a multi-account router (Kiro + Antigravity/Google)
session. Use to match symptoms fast.

## Kiro / Bedrock (claude-sonnet-4.5)
Endpoint: `https://runtime.us-east-1.kiro.dev/generateAssistantResponse`
```
🟣 ▶ POST kimi-kiro → kiro/claude-sonnet-4.5 · FMT: openai→kiro · STREAM · 36 MSG · ACC:Account 7
🟣 ✗ ERROR 400 · kiro/claude-sonnet-4.5 · 903ms
[400]: {"message":"Bedrock error message: The model returned the following errors:
The request body is not valid JSON.","reason":"REQUEST_BODY_INVALID_JSON"}
⚠️ [AUTH] Account 7 locked modelLock_claude-sonnet-4.5 for 30s [400]
```
Diagnosis: **payload format bug**, not account. Fix the OpenAI→Kiro transform.

## Antigravity / Google CloudCode
Endpoint: `https://cloudcode-pa.googleapis.com/v1internal:generateContent`
(and `:streamGenerateContent?alt=sse`)
```
⚠️ [FALLBACK] ⇄ ACC:gotakmontor@gmail.com UNAVAILABLE (403) → NEXT ACCOUNT
🟤 ✗ ERROR 403 · antigravity/claude-opus-4-6-thinking · 3334ms
[403]: HTTP 403
⚠️ [AUTH] prasetyodaliman@gmail.com locked modelLock_claude-opus-4-6-thinking for 120s [403]
⚠️ [AUTH] antigravity | all 9 accounts locked for gemini-3.5-flash-low (reset after 29s)
ProjectId onboardUser attempt 1 failed: onboardUser done but no project_id in response, retrying...
ProjectId onboardUser attempt 2 failed: onboardUser HTTP 429: {... "code": 429, ...}
🔑 TOKEN REFRESHED · antigravity/gemini-3-flash   (token refresh STILL succeeds)
```

Account-status UI (per Gmail row) tells the real story:
```
active · OAuth · [403]: HTTP 403 #7 · success
```
`active` + `OAuth` + `success` = auth healthy. The `403` is **model-access denial**,
NOT a ban. `429` = quota exhausted for that project. Token refresh succeeding further
confirms the account itself is fine.

## Model-manager UI symptom
- Title "Available Models", dropdown "Thinking: Auto"
- Top red error: `The operation was aborted due to timeout`
- Every card (`ag/gemini-3-flash-agent`, `ag/gemini-3.5-flash-low`,
  `ag/gemini-pro-agent`, `ag/claude-sonnet-4-6`, `ag/claude-opus-4-6-thinking`,
  `ag/gpt-oss-120b-medium`, `ag/gemini-3-flash`, …) shows a red X = disabled/invalid.
- No green/valid card.
Diagnosis: backend failed to **verify** the models (timeout/provider down), separate
from the 403/429 account issues. Reload/restart the manager; if it persists after
reload, the accounts genuinely lost model access.

## Resolution checklist that worked in principle
1. Kiro 400 → fix OpenAI→Kiro JSON transform (strict, no extra fields, bool stream).
2. Google Console per account: enable `cloudcode-pa` API, check IAM/Quotas, verify Billing.
3. Confirm whether the `antigravity/*` models are invite-only / not GA for those accounts.
4. Router: disable models that 403 consistently; lengthen cooldown so accounts aren't
   pointlessly locked 120s each.
5. Fix `onboardUser` to not proceed when `project_id` is empty (retry onboard first).
6. Restart router + reload UI, then 1 test request per provider.

Note: router config / account-mapping files were NOT found under C:\Users\Pongo (only an
unrelated `cloudflare-agents` repo). If the user provides the config path, patch the
transform there rather than only advising.
