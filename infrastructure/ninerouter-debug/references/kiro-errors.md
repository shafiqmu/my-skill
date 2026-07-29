# Kiro / Bedrock error matrix (9Router)

The `kiro` backend = AWS Bedrock `generateAssistantResponse`.
Base URL: `https://runtime.us-east-1.kiro.dev/generateAssistantResponse`
(fallbacks: `https://codewhisperer.us-east-1.amazonaws.com/...`,
`https://q.us-east-1.amazonaws.com/...`).

## 402 — MONTHLY_REQUEST_COUNT
- Meaning: that kiro account hit its monthly request quota.
- Appears in `response.error` as:
  `{"message":"You have reached the limit.","reason":"MONTHLY_REQUEST_COUNT"}`
- 9Router console log: `ACCOUNT N UNAVAILABLE (402) → NEXT ACCOUNT`.
- 9Router falls through to the next account; if ALL are exhausted you get
  persistent 402s on every call.
- Fix: wait for quota reset, add more kiro accounts, or route the combo to a
  different provider.

## 400 — REQUEST_BODY_INVALID_JSON  (THE BIG ONE)
- Bedrock message: `The request body is not valid JSON.` reason
  `REQUEST_BODY_INVALID_JSON`.
- **CRITICAL:** This does NOT mean the JSON is syntactically malformed. 9Router
  builds the kiro body as a JS object then `JSON.stringify`s it, so syntax is
  always valid. Bedrock returns this generic error for:
  (a) **oversized payloads** (Converse/Kiro has a tight request-size cap), and
  (b) schema violations / unexpected fields.
- Captured incident: EVERY kiro call was a constant **~250 KB** and failed with
  this error. Root cause = a ~245 KB system prompt (`"You are Cline, a highly
  skilled software engineer..."`) injected by the calling app (Cline / Roo /
  editor), bloating the body past Bedrock's limit.
- 9Router console log:
  `✗ ERROR 400 · kiro/claude-sonnet-4.5 · ... REQUEST_BODY_INVALID_JSON`
  followed by `Account N locked modelLock_claude-sonnet-4.5 for 30s [400]`.
- Fix:
  1. Shrink the system prompt / instructions in the calling app — check
     `.clinerules`, `.roo`, custom instructions, project rules, anything huge
     concatenated into every request.
  2. OR redirect the combo (`kimi-kiro`) to a provider that accepts large prompts:
     anthropic-compatible or antigravity (`claude-sonnet-4-5` / `-thinking`).
  3. Verify: cut the system prompt to ~5KB and send ONE test request; if the 400
     disappears, the oversized-body hypothesis is confirmed.

## Account lock / cooldown
- A 400 or 402 triggers a per-model cooldown:
  `Account N locked modelLock_<model> for 30s`.
- While locked, requests keep failing. Disable the route or fix the payload
  rather than retrying blindly — the lock just masks the real error.

## Combo → model mapping
- Combo `kimi-kiro` → models `["kr/claude-sonnet-4.5"]`; `kr` is the internal
  prefix routing to the kiro provider.
- OpenAI→kiro translator builds the body:
  `{conversationState:{chatTriggerType:"MANUAL", conversationId, agentContinuationId, agentTaskType:"vibe", currentMessage:{userInputMessage:{content, modelId, origin:"AI_EDITOR", ...}}, history}, agentMode:"vibe", systemPrompt, inferenceConfig:{maxTokens, temperature, topP}}`
  then `JSON.stringify`s it before POST.
- The route label in logs shows as `kimi-kiro → kiro/claude-sonnet-4.5` with
  `FMT: openai→kiro`.
