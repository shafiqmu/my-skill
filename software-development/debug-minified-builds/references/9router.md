# 9Router — debugging notes

Local install (not VPS): `C:\Users\Pongo\AppData\Roaming\npm\node_modules\9router`
Config/data dir: `C:\Users\Pongo\AppData\Roaming\9router` (auth/, bin/, db/, logs/, tunnel/, runtime/, jwt-secret, machine-id)

## Build layout
- `src/` = CLI menus/tray only. Server/translator logic is NOT here.
- Real code: `app/.next-cli-build/server/chunks/*.js` (Next.js standalone minified).
- Translators register via `ai(fromFmt, toFmt, fn, respParser)` pattern.
  - Example: `ai(f.h.OPENAI, f.h.KIRO, function(a,b,c,d){...})` = OpenAI→kiro request translator.
  - Response parser is the 4th arg: `ai(f.h.KIRO, f.h.OPENAI, null, function(a,b){...})`.
- Format enums: `e.h.OPENAI`, `e.h.CLAUDE`, `e.h.KIRO`, `e.h.CURSOR`, `e.h.OLLAMA`, `e.h.GEMINI`, `e.h.ANTIGRAVITY`, etc. (module ~14170).
- Endpoint constants live in a separate chunk (e.g. chunk 7011 / 9660): `transport.baseUrl:"https://runtime.us-east-1.kiro.dev/generateAssistantResponse"`.
- Persona/feature injectors (e.g. `CAVEMAN`, `PONYTAIL`) live in other chunks (412, 8895) — SEPARATE from the translator.

## The OpenAI→kiro translator (chunk 6805.js, ~line 63)
Builds an object:
```
{ conversationState: { chatTriggerType:"MANUAL", conversationId, agentContinuationId, agentTaskType:"vibe",
    currentMessage:{ userInputMessage:{ content, modelId, origin:"AI_EDITOR", images?, userInputMessageContext? } },
    history }, agentMode:"vibe" }
```
Plus: `systemPrompt`, `inferenceConfig{maxTokens,temperature,topP}`, `additionalModelRequestFields`, optional `profileArn`.
Send path (module 74957 `execute`): `let a=JSON.stringify(r); fetch(q,{method:"POST",body:a,...})`.

## Why 400 "The request body is not valid JSON" on kiro/claude-sonnet-4.5
- The translator itself returns a clean object → `JSON.stringify` escapes correctly → it cannot produce syntax-invalid JSON on its own.
- The real culprit is the PERSONA/feature injector (`CAVEMAN:ultra · PONYTAIL:ultra` seen in logs) which is a separate layer. If it injects via string concatenation into the JSON (template literals on the serialized string) instead of mutating the object, an unescaped quote/newline in the persona text breaks the JSON → Bedrock rejects with "not valid JSON".
- Confirm by: (a) disabling persona in the route config and re-testing; (b) intercepting the outgoing request to `runtime.us-east-1.kiro.dev` (runtime has a `mitm/` module; `logs/mitm/` exists) to dump the raw malformed body.
- Note: `Account 12 (402)` in the same log is a separate dead/quota account, unrelated to the 400. Account 7 gets `modelLock` for 30s on the 400.

## To actually FIX (not just workaround)
Source is NOT shipped in the npm install — build metadata shows `resolvedPagePath:/Users/Working/router4/9router/src/...` (the dev build machine). Patch requires the real source repo at that path or equivalent. Workarounds: disable persona / disable the kiro route / swap backend in the dashboard.
