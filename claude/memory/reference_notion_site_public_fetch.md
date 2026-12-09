---
name: notion-site-public-fetch
description: "남의 워크스페이스 공개 notion.site 페이지(FPP 강의자료 등) 읽는 법 — Notion MCP·WebFetch 실패, loadPageChunk JSON + curl로 성공"
metadata:
  node_type: memory
  type: reference
  originSessionId: 6761404d-e84d-4353-ae97-f581a8f3da24
  modified: 2026-12-09T14:56:55.835Z
---

`*.notion.site` 공개 페이지(예: FPP 강의자료 bronze-yarrow-a6c.notion.site)는
- Notion MCP fetch → "workspace this connection can't read" 실패
- WebFetch → JS 렌더라 "Notion" 한 단어만 옴

해법: `POST https://<site>.notion.site/api/v3/loadPageChunk` (body: pageId(대시 UUID), limit, cursor, chunkNumber)를 cursor 빌 때까지 반복 → block 트리를 걸어 마크다운화. 스크립트 사본: `memory/notion_site_dump.py` (`python3 -I notion_site_dump.py <page-uuid>`). 파이썬 urllib는 SSL 인증서 에러 → 스크립트는 curl subprocess 사용.
