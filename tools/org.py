#!/usr/bin/env python3
"""docs/org.json -> docs/ORG.md (Mermaid, renders on GitHub) and docs/org.html (self-contained page).
Edit only org.json, then run: python3 tools/org.py"""
import html, json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
o = json.loads((root / 'docs/org.json').read_text())
e = html.escape

# Markdown
md = [f"# 에이전트 조직도와 업무 관계도 ({o['asof']})", '', '자동 생성: `docs/org.json` 수정 후 `python3 tools/org.py`.', o['note'], '',
      '## 조직도', '', '```mermaid', 'flowchart TD', f'  O["{o["owner"]}"] --> L["{o["lead"]}"]']
for i, t in enumerate(o['teams']):
    md.append(f'  L --> T{i}["{t["name"]}"]')
    prev = f'T{i}'
    for j, a in enumerate(t['agents']):
        md.append(f'  {prev} --- A{i}_{j}["{a["name"]}<br/>{a["when"]} · {a["out"]}"]')
        prev = f'A{i}_{j}'
md += ['```', '', '## 업무 관계도 (마인드맵)', '', '```mermaid', 'mindmap', '  root((앱 시리즈))']
for s in o['series']:
    md.append(f'    ["{s["app"]}"]')
    md += [f'      ["{l}"]' for l in s['leaves']]
md += ['```', '', '## 산출물 흐름', '', '제작 → `auto/*` → 검증·병합 → `main` → 실서비스. `new/*`, `preview/*`는 자동 병합되지 않고 소유자 승인이 필요.', '']
(root / 'docs/ORG.md').write_text('\n'.join(md))

# mind map SVG: centre -> app -> leaves, sized for a 360px phone
colors = ['--c1', '--c2', '--c3']
svg, y, mids = [], 8, []
for s, c in zip(o['series'], colors):
    top = y
    for leaf in s['leaves']:
        svg.append((c, 'leaf', y + 11, leaf))
        y += 25
    mids.append((top + (y - top - 3) / 2, s['app'], c))
    y += 14
h, cy, out = y, y / 2, []
for my, app, c in mids:
    out.append(f'<path d="M46 {cy:.0f}C66 {cy:.0f} 56 {my:.0f} 72 {my:.0f}" fill="none" stroke="var({c})" stroke-width="2.5"/>')
for c, _, ly, leaf in svg:
    my = next(m for m, _, col in mids if col == c)
    out.append(f'<path d="M180 {my:.0f}C194 {my:.0f} 184 {ly:.0f} 198 {ly:.0f}" fill="none" stroke="var({c})"/>')
    out.append(f'<text x="201" y="{ly + 4:.0f}" font-size="11.5">{e(leaf)}</text>')
for my, app, c in mids:
    name, _, sub = app.partition(' (')
    if not sub and len(name) > 14:
        name, sub = name.rsplit(' ', 1)[0], name.rsplit(' ', 1)[1] + ')'
    out.append(f'<rect x="72" y="{my - 21:.0f}" width="108" height="42" rx="10" fill="var(--card)" stroke="var({c})" stroke-width="2"/>')
    out.append(f'<text x="126" y="{my - 3:.0f}" text-anchor="middle" font-size="11" font-weight="700">{e(name)}</text>')
    out.append(f'<text x="126" y="{my + 12:.0f}" text-anchor="middle" font-size="10">{e(sub.rstrip(")"))}</text>')
out.append(f'<circle cx="24" cy="{cy:.0f}" r="23" fill="var(--fg)"/><text x="24" y="{cy - 2:.0f}" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--bg)">앱</text>'
           f'<text x="24" y="{cy + 12:.0f}" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--bg)">시리즈</text>')
mind = f'<svg viewBox="0 0 370 {h}" role="img" aria-label="앱 시리즈 업무 관계도">{"".join(out)}</svg>'

teams = ''.join(
    f'<li><div class="team">{e(t["name"])}</div><ul>' + ''.join(
        f'<li><div class="node"><b>{e(a["name"])}</b><span>{e(a["when"])} → {e(a["out"])}</span><em>{e(a["right"])}</em></div></li>' for a in t['agents'])
    + '</ul></li>' for t in o['teams'])

(root / 'docs/org.html').write_text(f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>(Agent) OML 조직도</title>
<meta name="claude:search" content="앱 시리즈를 만드는 에이전트들의 조직도와 업무 관계 마인드맵. 누가 언제 무엇을 만들고 검수하는지 보여 준다.">
<meta name="robots" content="noindex">
<style>
:root{{--bg:#f7f6f2;--fg:#1f2328;--card:#fff;--line:#c9c5ba;--mute:#666;--c1:#c2410c;--c2:#1d4ed8;--c3:#047857}}
@media(prefers-color-scheme:dark){{:root{{--bg:#15171a;--fg:#e8e6e1;--card:#202328;--line:#454a52;--mute:#a5a9b0;--c1:#fb923c;--c2:#93c5fd;--c3:#6ee7b7}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.45 system-ui,sans-serif}}
main{{max-width:560px;margin:auto;padding:16px}}h1{{font-size:20px}}h2{{font-size:16px;margin-top:28px}}
p{{color:var(--mute);font-size:13px}}svg{{width:100%;height:auto}}svg text{{fill:var(--fg)}}
ul{{list-style:none;margin:0;padding:0 0 0 14px}}li{{position:relative;padding:8px 0 0 14px}}
li::before{{content:"";position:absolute;left:0;top:0;bottom:0;border-left:2px solid var(--line)}}
li:last-child::before{{bottom:auto;height:26px}}li::after{{content:"";position:absolute;left:0;top:26px;width:14px;border-top:2px solid var(--line)}}
.top,.team,.node{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:7px 11px}}
.top,.team{{font-weight:700}}.node b{{display:block}}.node span,.node em{{display:block;font-size:12.5px;color:var(--mute);font-style:normal}}
</style></head><body><main>
<h1>조직도와 업무 관계도</h1><p>기준일 {e(o['asof'])}. {e(o['note'])}</p>
<h2>업무 관계도</h2>{mind}
<h2>조직도 (하이라키)</h2>
<div class="top">{e(o['owner'])}</div><ul><li><div class="top">{e(o['lead'])}</div><ul>{teams}</ul></li></ul>
<h2>흐름</h2><p>제작 → auto/* 브랜치 → 검증·병합 → main → 실서비스. new/*, preview/*는 자동 병합되지 않고 소유자 승인이 필요합니다.</p>
</main></body></html>
''')
print('wrote docs/ORG.md, docs/org.html')
