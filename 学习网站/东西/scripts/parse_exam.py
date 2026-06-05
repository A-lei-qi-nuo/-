#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parse docx exam papers (v2) - supports both formats"""

from docx import Document
import re, json, sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

doc = Document(r'C:\Users\t90_0\Desktop\PYTHON四级资料\四级真题--电子版.docx')
paragraphs = [p.text.strip() for p in doc.paragraphs]

# Find all paper boundaries
paper_pattern = re.compile(r'^(\d{4})年(\d{1,2})月全国青少年软件编程')
papers = []

i = 0
while i < len(paragraphs):
    text = paragraphs[i]
    m = paper_pattern.search(text)
    if m:
        year = m.group(1)
        month = m.group(2).zfill(2)
        date_str = f"{year}-{month}"
        
        choice_start = None
        judge_start = None
        prog_start = None
        
        j = i + 1
        while j < len(paragraphs) and j < i + 600:
            t = paragraphs[j]
            if re.match(r'^[一二三]、单选题', t) or re.match(r'^一、单选题', t):
                choice_start = j
            elif re.match(r'^二、判断题', t):
                judge_start = j
            elif re.match(r'^三、编程题', t):
                prog_start = j
            # Stop at next paper date line (but not too early)
            if j > i + 15 and paper_pattern.search(t):
                break
            # Stop at next 试卷 or 试题 header
            if j > i + 30 and (re.match(r'^[试卷试题]', t) or re.match(r'^试卷\d+', t)):
                break
            j += 1
        
        papers.append({
            'id': date_str,
            'title': f"{date_str} Python四级考试真题",
            'date': date_str,
            'choice_start': choice_start,
            'judge_start': judge_start,
            'prog_start': prog_start,
            'end_idx': j
        })
    i += 1


# Question pattern: "1、" or "1." or "1．"
Q_PATTERN = re.compile(r'^(\d{1,2})[、.\uff0e](.+)')
# Option pattern: "A、" or "A." or "A．"  
OPT_START = re.compile(r'^[A-D][、.\uff0e]')
# Judge pattern: "（ ）26、" or "( )26、"
JUDGE_PATTERN = re.compile(r'[（(]\s*[）)]?\s*(\d{1,2})[、.\uff0e](.*)')


def parse_choice_questions(paragraphs, start, end):
    questions = []
    q_id = 1
    i = start
    
    while i < end and i < len(paragraphs):
        text = paragraphs[i]
        qm = Q_PATTERN.match(text)
        if qm:
            q_text = qm.group(2).strip()
            full_question = [q_text]
            
            k = i + 1
            while k < end and k < len(paragraphs):
                line = paragraphs[k]
                is_opt = bool(OPT_START.match(line))
                is_next = bool(Q_PATTERN.match(line)) and not is_opt
                
                if is_next:
                    break
                if is_opt:
                    break
                full_question.append(line)
                k += 1
            
            q_body = '\n'.join(full_question).strip()
            
            # Collect option lines
            opt_parts = []
            while k < end and k < len(paragraphs):
                ol = paragraphs[k]
                if OPT_START.match(ol):
                    opt_parts.append(ol)
                    k += 1
                else:
                    break
            
            options_text = ' '.join(opt_parts)
            
            # Extract individual options - handle both A、xxx and A.xxx formats
            options = []
            # Try Chinese comma separator first
            opts = re.findall(r'[A-D][、.\uff0e]([^ABCD\n]+?)(?=\s*[A-D][、.\uff0e]|\s*$)', options_text)
            if opts:
                options = [o.strip().rstrip('、.') for o in opts]
            
            if len(options) != 4:
                # Fallback: split by option letter markers
                options = []
                splits = re.split(r'\s+(?=[A-D][、.\uff0e])\s*', options_text)
                for sp in splits:
                    sp = sp.strip()
                    if sp:
                        m2 = re.match(r'[A-D][、.\uff0e]\s*(.*)', sp)
                        if m2:
                            options.append(m2.group(1).strip())
            
            questions.append({
                'id': q_id, 'type': 'choice',
                'question': q_body,
                'options': options if len(options) == 4 else ['A','B','C','D'],
                'answer': 0, 'explanation': ''
            })
            q_id += 1
            i = k
        else:
            i += 1
    return questions


def parse_judge_questions(paragraphs, start, end):
    questions = []
    q_id = 1
    i = start
    
    while i < end and i < len(paragraphs):
        text = paragraphs[i]
        jm = JUDGE_PATTERN.match(text)
        if jm:
            q_text = jm.group(2).strip()
            full_text = [q_text]
            k = i + 1
            while k < end:
                line = paragraphs[k]
                if JUDGE_PATTERN.match(line):
                    break
                if re.match(r'^[二三]、', line):
                    break
                full_text.append(line)
                k += 1
            
            body = '\n'.join(full_text).strip()
            questions.append({
                'id': q_id, 'type': 'judge',
                'question': body,
                'answer': True, 'explanation': ''
            })
            q_id += 1
            i = k
        else:
            i += 1
    return questions


def parse_programming_questions(paragraphs, start, end):
    questions = []
    q_id = 1
    i = start
    
    while i < end and i < len(paragraphs):
        text = paragraphs[i]
        pm = Q_PATTERN.match(text)  # same pattern: "36、..."
        if pm:
            desc = pm.group(2).strip()
            lines = [desc]
            k = i + 1
            while k < end:
                line = paragraphs[k]
                nqm = Q_PATTERN.match(line)
                if nqm and k > i + 1:
                    break
                if re.match(r'^[试卷试题]', line) and k > i + 5:
                    break
                lines.append(line)
                k += 1
            
            body = '\n'.join(lines).strip()
            
            code_template = '# 请补全代码'
            for pat in [r'(i\s*=\s*input[\s\S]*)', r'(def\s+\w+[\s\S]*?(?=print|\n\s*\n))']:
                cm = re.search(pat, body)
                if cm:
                    code_template = cm.group(1).strip()
                    break
            
            questions.append({
                'id': q_id, 'type': 'programming',
                'question': body[:800],
                'code': code_template[:1000],
                'answer': '# 参考答案见原卷',
                'explanation': ''
            })
            q_id += 1
            i = k
        else:
            i += 1
    return questions


# Build output
exam_papers_js = []
for idx, paper in enumerate(papers):
    cs = paper['choice_start']
    js_ = paper['judge_start']
    ps = paper['prog_start']
    ed = paper['end_idx']
    
    choices = parse_choice_questions(paragraphs, cs, js_ if js_ else ps) if cs else []
    judges = parse_judge_questions(paragraphs, js_, ps if ps else ed) if js_ else []
    progs = parse_programming_questions(paragraphs, ps, ed) if ps else []
    
    total = len(choices) + len(judges) + len(progs)
    
    print(f"[{idx+1:2d}] {paper['id']}: {len(choices):2d}选/{len(judges):2d}判/{len(progs):2d}编", flush=True)
    
    if total > 0:
        exam_papers_js.append({
            'id': paper['id'], 'title': paper['title'], 'date': paper['date'],
            'totalQuestions': total, 'duration': 90,
            'questions': choices, 'judgeQuestions': judges, 'programmingQuestions': progs
        })

with open('/tmp/exam_papers_parsed.json', 'w', encoding='utf-8') as f:
    json.dump(exam_papers_js, f, ensure_ascii=False, indent=2)

print(f"\nDone! {len(exam_papers_js)} valid papers.", flush=True)
