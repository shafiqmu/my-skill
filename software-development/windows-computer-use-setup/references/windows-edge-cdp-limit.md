# Windows Edge CDP limitation

`cua-driver page.execute_javascript` on Microsoft Edge on Windows can fail with a bookmark-URL / CDP fallback error when the browser is not launched with remote-debugging enabled. In that state, do not chase the suggested bookmark workaround.

## Safe fallbacks
- Use `page.query_dom` for selector discovery.
- Use `page.get_text` for visible text extraction.
- Use `get_window_state` UIA tree plus screenshot for interactive-element discovery.
- Use pixel/element clicks only after grounding in one of the above reads.

## Trigger
Any Edge automation task where JS evaluation is required but the browser is a normal launched window without `--remote-debugging-port`.
