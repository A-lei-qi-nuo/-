#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert parsed JSON exam papers to JS format for data.js"""

import json, sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('/tmp/exam_papers_parsed.json', 'r', encoding='utf-8') as f:
    papers = json.load(f)

def esc(s):
    """Escape string for JS double-quote context"""
    if not s:
        return ''
    s = s.replace('\\', '\\\\')
    s = s.replace('"', '\\"')
    s = s.replace('\n', '\\n')
    return s

def esc_template(s):
    """Escape for JS template literal (backtick)"""
    if not s:
        return ''
    s = s.replace('\\', '\\\\')
    s = s.replace('`', '\\`')
    s = s.replace('${', '\\${')
    return s

lines = ['const examPapers = [']

for p in papers:
    lines.append('    {')
    lines.append('        id: "%s",' % p['id'])
    lines.append('        title: "%s",' % p['title'])
    lines.append('        date: "%s",' % p['date'])
    lines.append('        totalQuestions: %d,' % p['totalQuestions'])
    lines.append('        duration: %d,' % p['duration'])

    # Choice questions
    lines.append('        questions: [')
    for q in p['questions']:
        qt = esc_template(q['question'])
        opts = [esc(o) for o in q['options']]
        opts_str = ', '.join('"%s"' % o for o in opts)
        exp = esc(q['explanation'])
        lines.append('            { id: %d, type: "%s", question: `%s`, options: [%s], answer: %d, explanation: "%s" },' % (
            q['id'], q['type'], qt, opts_str, q['answer'], exp))
    lines.append('        ],')

    # Judge questions
    lines.append('        judgeQuestions: [')
    for q in p['judgeQuestions']:
        qt = esc_template(q['question'])
        exp = esc(q['explanation'])
        ans = str(q['answer']).lower()
        lines.append('            { id: %d, type: "%s", question: `%s`, answer: %s, explanation: "%s" },' % (
            q['id'], q['type'], qt, ans, exp))
    lines.append('        ],')

    # Programming questions
    lines.append('        programmingQuestions: [')
    for q in p['programmingQuestions']:
        qt = esc_template(q['question'])[:800]
        code = esc_template(q.get('code', ''))[:1000]
        ans = esc_template(q.get('answer', ''))
        exp = esc(q['explanation'])
        lines.append('            { id: %d, type: "%s", question: `%s`, code: `%s`, answer: `%s`, explanation: "%s" },' % (
            q['id'], q['type'], qt, code, ans, exp))
    lines.append('        ]')
    lines.append('    },')

lines.append('];')

js_content = '\n'.join(lines)
output_path = '/tmp/exam_papers_js.txt'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

total_q = sum(len(p['questions']) for p in papers)
total_j = sum(len(p['judgeQuestions']) for p in papers)
total_p = sum(len(p['programmingQuestions']) for p in papers)

print("Generated: %d bytes, %d papers" % (len(js_content), len(papers)))
print("Stats: %d choices + %d judges + %d programming = %d total" % (total_q, total_j, total_p, total_q+total_j+total_p))
print("Output: " + output_path)
