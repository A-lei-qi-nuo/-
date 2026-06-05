// Python四级考试学习系统 - 主应用逻辑

// ===== 状态管理 =====
let currentModuleIndex = 0;
let currentQuizIndex = 0;
let quizAnswers = {};
let quizSubmitted = false;
let currentExamPaper = null;
let currentExamQuestionIndex = 0;
let mockExamAnswers = {};
let mockExamSubmitted = false;
let examTimerInterval = null;
let examTimeRemaining = 90 * 60; // 90分钟
let currentExamAllQuestions = []; // 合并后的所有题目
let isSidebarCollapsed = false;
let programmingScores = {}; // 编程题AI评分结果 {index: {score: number, comment: string}}

// AI状态
let aiMode = 'companion';
let currentContext = '';
let isWaitingForAI = false;
let currentTypingMessage = null;
let typingInterval = null;

// 会话管理
let chatSessions = JSON.parse(localStorage.getItem('chatSessions') || '[]');
let currentSessionId = localStorage.getItem('currentSessionId') || null;
let currentMessages = [];

// API配置
let apiKey = localStorage.getItem('dashscope_api_key') || '';

// ===== 初始化 =====
document.addEventListener('DOMContentLoaded', () => {
    // 先检查版本选择
    initVersionSelector();
    
    initModuleList();
    initChat();
    loadSession(currentSessionId);
    renderChatHistory();
    checkApiKey();
    
    // 输入框回车发送
    document.getElementById('aiInput').addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendClick();
        }
    });
    
    // API Key配置 - 点击外部关闭
    document.addEventListener('click', (e) => {
        const popover = document.getElementById('apiKeyPopover');
        const trigger = document.getElementById('apiKeyTrigger');
        if (popover && trigger && !popover.contains(e.target) && !trigger.contains(e.target)) {
            popover.classList.remove('show');
        }
    });
});

// ===== 版本选择 =====
let selectedVersionName = localStorage.getItem('selected_content_version') || '';

function deepClone(obj) {
    return JSON.parse(JSON.stringify(obj));
}

function saveDefaultVersion() {
    // 把当前 data.js 的内置数据保存为默认版本（只保存一次）
    const alreadySaved = localStorage.getItem('__default_version_saved__');
    if (alreadySaved) return;
    
    const defaultData = {
        learningModules: deepClone(learningModules),
        examPapers: deepClone(examPapers),
        timestamp: new Date().toLocaleString('zh-CN'),
        name: '默认版本'
    };
    localStorage.setItem('__default_version__', JSON.stringify(defaultData));
    localStorage.setItem('__default_version_saved__', 'true');
}

function initVersionSelector() {
    // 先把内置数据保存为默认版本
    saveDefaultVersion();
    
    const versions = JSON.parse(localStorage.getItem('content_versions') || '{}');
    const versionKeys = Object.keys(versions);
    const hasShown = localStorage.getItem('version_selector_shown');

    // 强制弹窗条件：
    // 1. 用户从未选择过版本（selectedVersionName为空）且从未展示过弹窗
    // 2. 存在自定义版本且当前选择的版本不存在了
    const neverSelected = !selectedVersionName && !hasShown;
    const selectedGone = selectedVersionName && !versions[selectedVersionName] && selectedVersionName !== '__default__';
    const hasCustomVersions = versionKeys.length > 0 && !selectedVersionName;

    if (neverSelected || selectedGone || hasCustomVersions) {
        showVersionSelector(true);
        localStorage.setItem('version_selector_shown', 'true');
    } else if (selectedVersionName) {
        loadVersionData(selectedVersionName);
    }
}

function showVersionSelector(forceShow = false) {
    const versions = JSON.parse(localStorage.getItem('content_versions') || '{}');
    const versionKeys = Object.keys(versions);
    const container = document.getElementById('versionSelectorBody');

    // 读取默认版本信息
    const defaultVersion = JSON.parse(localStorage.getItem('__default_version__') || '{}');
    const defaultModuleCount = defaultVersion.learningModules?.length || learningModules.length;
    const defaultExamCount = defaultVersion.examPapers?.length || examPapers.length;

    let html = '';

    // 默认版本选项
    html += `
        <div class="version-option ${selectedVersionName === '__default__' ? 'active' : ''}" data-version="__default__" onclick="selectVersionOption(this)">
            <div class="version-option-info">
                <span class="version-option-name">[默认] 默认版本</span>
                <span class="version-option-meta">${defaultModuleCount} 个模块 · ${defaultExamCount} 套试卷 · 内置原始内容</span>
            </div>
            <div class="version-option-check"></div>
        </div>
    `;

    // 已保存的版本
    versionKeys.forEach(key => {
        const v = versions[key];
        const moduleCount = v.learningModules?.length || 0;
        const examCount = v.examPapers?.length || 0;
        html += `
            <div class="version-option ${selectedVersionName === key ? 'active' : ''}" data-version="${escapeHtml(key)}" onclick="selectVersionOption(this)">
                <div class="version-option-info">
                    <span class="version-option-name">[自定义] ${escapeHtml(key)}</span>
                    <span class="version-option-meta">${moduleCount} 个模块 · ${examCount} 套试卷 · ${v.timestamp || '未知时间'}</span>
                </div>
                <div class="version-option-check"></div>
            </div>
        `;
    });

    if (versionKeys.length === 0 && !forceShow) {
        return;
    }

    if (versionKeys.length === 0) {
        html += `
            <div class="empty-state" style="padding: 30px 0;">
                <div class="empty-state-icon">📭</div>
                <div style="color: var(--text-muted); font-size: 0.85rem;">暂无自定义版本</div>
                <div style="color: var(--text-muted); font-size: 0.78rem; margin-top: 6px;">请使用开发者工具创建并导出版本</div>
            </div>
        `;
    }

    container.innerHTML = html;
    document.getElementById('versionSelectorOverlay').classList.add('show');
}

function closeVersionSelector() {
    document.getElementById('versionSelectorOverlay').classList.remove('show');
}

let pendingVersionName = '';

function selectVersionOption(el) {
    document.querySelectorAll('.version-option').forEach(opt => opt.classList.remove('active'));
    el.classList.add('active');
    pendingVersionName = el.dataset.version || '';
}

function confirmVersionSelect() {
    const active = document.querySelector('.version-option.active');
    if (!active) return;

    const versionName = active.dataset.version || '';
    selectedVersionName = versionName;

    localStorage.setItem('selected_content_version', versionName);
    loadVersionData(versionName);

    closeVersionSelector();
    initModuleList();
    renderExamList();

    if (versionName === '__default__') {
        showToast('已切换到默认版本');
    } else {
        showToast(`已切换到版本：${versionName}`);
    }
}

function loadVersionData(versionName) {
    let v;
    if (versionName === '__default__') {
        v = JSON.parse(localStorage.getItem('__default_version__') || '{}');
    } else {
        const versions = JSON.parse(localStorage.getItem('content_versions') || '{}');
        v = versions[versionName];
    }
    if (!v) return;

    learningModules.length = 0;
    if (v.learningModules && Array.isArray(v.learningModules)) {
        learningModules.push(...v.learningModules);
    }

    examPapers.length = 0;
    if (v.examPapers && Array.isArray(v.examPapers)) {
        examPapers.push(...v.examPapers);
    }
}

// ===== 模块导航 =====
function initModuleList() {
    const list = document.getElementById('moduleList');
    list.innerHTML = '';
    
    // 添加真题栏目入口
    const examItem = document.createElement('li');
    examItem.className = 'module-item';
    examItem.innerHTML = `<button class="module-btn exam-nav" onclick="showExamPage()">[真题] 历年真题</button>`;
    list.appendChild(examItem);
    
    // 添加学习模块
    learningModules.forEach((module, index) => {
        const li = document.createElement('li');
        li.className = 'module-item';
        li.innerHTML = `<button class="module-btn" data-index="${index}" onclick="loadModule(${index})">${index + 1}. ${module.title}</button>`;
        list.appendChild(li);
    });
}

function loadModule(index) {
    currentModuleIndex = index;
    currentQuizIndex = 0;
    quizAnswers = {};
    quizSubmitted = false;
    
    // 更新导航状态
    document.querySelectorAll('.module-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelector(`.module-btn[data-index="${index}"]`).classList.add('active');
    
    // 隐藏其他页面
    document.getElementById('startScreen').style.display = 'none';
    document.getElementById('examPage').style.display = 'none';
    document.getElementById('mockExamContainer').classList.remove('active');
    document.getElementById('examResultPanel').classList.remove('active');
    document.getElementById('learningContent').style.display = 'block';
    document.body.classList.remove('exam-active');
    
    const module = learningModules[index];
    document.getElementById('moduleTitle').textContent = module.title;
    
    // 渲染知识点内容
    renderKnowledgeContent(module);
    
    // 渲染习题
    renderQuiz(module);
    
    // 更新进度
    updateProgress();
    
    // 更新AI上下文
    updateAIContext(`正在学习：${module.title}`);
    
    // 滚动到顶部
    const contentArea = document.querySelector('.content-area');
    if (contentArea) {
        contentArea.scrollTo({ top: 0, behavior: 'smooth' });
    } else {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
}

function renderKnowledgeContent(module) {
    const container = document.getElementById('knowledgeContent');
    container.innerHTML = '';

    // 将连续的 code 块合并，避免多个代码窗口分开展示
    const grouped = [];
    let codeBuffer = null;

    module.content.forEach(item => {
        if (item.type === 'code') {
            if (codeBuffer) {
                // 与上一个代码块合并：标题取首个，代码用空行拼接
                codeBuffer.code += '\n\n' + item.code;
                // 若有多个标题，拼接起来
                if (item.title && item.title !== codeBuffer.title) {
                    codeBuffer.title = codeBuffer.title + ' / ' + item.title;
                }
            } else {
                codeBuffer = { type: 'code', title: item.title, code: item.code };
            }
        } else {
            if (codeBuffer) {
                grouped.push(codeBuffer);
                codeBuffer = null;
            }
            grouped.push(item);
        }
    });
    if (codeBuffer) grouped.push(codeBuffer);

    grouped.forEach(item => {
        if (item.type === 'text') {
            const p = document.createElement('p');
            p.textContent = item.text;
            container.appendChild(p);
        } else if (item.type === 'code') {
            const codeWindow = createCodeWindow(item.title, item.code);
            container.appendChild(codeWindow);
        }
    });
}

/**
 * 智能代码格式化：检测代码是否已有缩进，无缩进时自动推断添加
 */
function smartFormatCode(code) {
    if (!code) return '';
    const lines = code.split('\n');
    // 检测是否已有缩进（至少一行有前导空格/Tab）
    const hasIndent = lines.some(l => l.length > 0 && /^[ \t]/.test(l));
    if (hasIndent) {
        return code; // 已有缩进，原样返回
    }
    // 无缩进，用 autoFormatIndent 自动推断
    return autoFormatIndent(code);
}

// ===== Python代码小窗口 =====
function createCodeWindow(title, code) {
    const div = document.createElement('div');
    div.className = 'python-code-window';

    // 先去除公共前缀缩进，再智能格式化（无缩进的代码自动推断缩进）
    const trimmedCode = trimCommonIndent(code);
    const formattedCode = smartFormatCode(trimmedCode);
    const highlightedCode = highlightPythonCode(formattedCode);

    div.innerHTML = `
        <div class="python-code-header">
            <span class="python-code-title">${escapeHtml(title || 'Python')}</span>
        </div>
        <div class="python-code-body" style="white-space: pre; tab-size: 4;">${highlightedCode}</div>
    `;

    return div;
}

/**
 * 去除代码块整体公共前缀缩进
 * 例如所有行都有4个空格前缀 → 全部去掉，保留相对缩进
 */
function trimCommonIndent(code) {
    if (!code) return '';
    const lines = code.split('\n');
    // 过滤空行后计算公共缩进量
    const nonEmpty = lines.filter(l => l.trim().length > 0);
    if (nonEmpty.length === 0) return code;
    const minIndent = nonEmpty.reduce((min, l) => {
        const m = l.match(/^(\s*)/);
        return Math.min(min, m ? m[1].length : 0);
    }, Infinity);
    if (minIndent === 0 || minIndent === Infinity) return code;
    return lines.map(l => l.slice(minIndent)).join('\n');
}

function highlightPythonCode(code) {
    // 使用token-based方式避免HTML嵌套问题
    const tokens = [];
    let remaining = code;
    
    // 定义所有匹配规则（按优先级）
    const rules = [
        // 注释
        { type: 'comment', regex: /#.*/g },
        // 三引号字符串
        { type: 'string', regex: /("""[\s\S]*?""")|('''[\s\S]*?''')/g },
        // 双引号字符串
        { type: 'string', regex: /"(?:[^"\\]|\\.)*"/g },
        // 单引号字符串
        { type: 'string', regex: /'(?:[^'\\]|\\.)*'/g },
        // 关键字
        { type: 'keyword', regex: /\b(?:nonlocal|global|lambda|yield|except|finally|return|import|class|while|break|False|True|None|from|pass|elif|else|with|and|not|for|def|try|as|in|is|or|if)\b/g },
        // 内置函数
        { type: 'builtin', regex: /\b(?:print|len|range|input|int|str|float|list|dict|tuple|set|type|sorted|sum|max|min|abs|round|enumerate|zip|map|filter|open|write|read|append|extend|pop|insert|remove|keys|values|items|join|split|strip|replace|startswith|endswith|find|index|count|format|upper|lower|title|capitalize|isdigit|isalpha|isspace|__init__|__str__|__repr__|__len__|__eq__|__lt__|__gt__|self|cls|super)\b/g },
        // 数字
        { type: 'number', regex: /\b\d+\.?\d*\b/g },
        // 函数定义后的函数名
        { type: 'function', regex: /\bdef\s+([a-zA-Z_][a-zA-Z0-9_]*)\b/g, replace: 'def <span class="function">$1</span>' },
        // 类定义后的类名
        { type: 'class-name', regex: /\bclass\s+([a-zA-Z_][a-zA-Z0-9_]*)\b/g, replace: 'class <span class="class-name">$1</span>' },
        // 装饰器
        { type: 'decorator', regex: /@\w+/g },
        // 运算符
        { type: 'operator', regex: /[+\-*/%=<>!&|^~]+/g }
    ];
    
    // 先对代码进行HTML转义
    let html = escapeHtml(code);
    
    // 使用占位符方式避免嵌套替换
    const placeholders = [];
    let placeholderId = 0;
    
    function addPlaceholder(content) {
        const id = `__PH${placeholderId++}__`;
        placeholders.push({ id, content });
        return id;
    }
    
    // 1. 先处理注释（整行替换）
    html = html.replace(/#.*/g, match => addPlaceholder(`<span class="comment">${match}</span>`));
    
    // 2. 处理三引号字符串
    html = html.replace(/("""[\s\S]*?""")|('''[\s\S]*?''')/g, match => addPlaceholder(`<span class="string">${match}</span>`));
    
    // 3. 处理普通字符串（需要跳过已替换的占位符）
    html = html.replace(/"(?:[^"\\]|\\.)*"/g, match => {
        if (match.includes('__PH')) return match;
        return addPlaceholder(`<span class="string">${match}</span>`);
    });
    html = html.replace(/'(?:[^'\\]|\\.)*'/g, match => {
        if (match.includes('__PH')) return match;
        return addPlaceholder(`<span class="string">${match}</span>`);
    });
    
    // 4. 处理装饰器
    html = html.replace(/@\w+/g, match => {
        if (match.includes('__PH')) return match;
        return addPlaceholder(`<span class="decorator">${match}</span>`);
    });
    
    // 5. 处理函数定义（特殊处理，保留def关键字）
    html = html.replace(/\bdef\s+([a-zA-Z_][a-zA-Z0-9_]*)\b/g, (match, name) => {
        if (match.includes('__PH')) return match;
        return addPlaceholder(`<span class="keyword">def</span> <span class="function">${name}</span>`);
    });
    
    // 6. 处理类定义
    html = html.replace(/\bclass\s+([a-zA-Z_][a-zA-Z0-9_]*)\b/g, (match, name) => {
        if (match.includes('__PH')) return match;
        return addPlaceholder(`<span class="keyword">class</span> <span class="class-name">${name}</span>`);
    });
    
    // 7. 处理关键字
    const keywords = ['nonlocal', 'global', 'lambda', 'yield', 'except', 'finally', 'return', 'import', 'while', 'break', 'False', 'True', 'None', 'from', 'pass', 'elif', 'else', 'with', 'and', 'not', 'for', 'try', 'as', 'in', 'is', 'or', 'if'];
    keywords.forEach(kw => {
        const regex = new RegExp(`\\b${kw}\\b`, 'g');
        html = html.replace(regex, match => {
            if (match.includes('__PH')) return match;
            return addPlaceholder(`<span class="keyword">${match}</span>`);
        });
    });
    
    // 8. 处理内置函数
    const builtins = ['print', 'len', 'range', 'input', 'int', 'str', 'float', 'list', 'dict', 'tuple', 'set', 'type', 'sorted', 'sum', 'max', 'min', 'abs', 'round', 'enumerate', 'zip', 'map', 'filter', 'open', 'write', 'read', 'append', 'extend', 'pop', 'insert', 'remove', 'keys', 'values', 'items', 'join', 'split', 'strip', 'replace', 'startswith', 'endswith', 'find', 'index', 'count', 'format', 'upper', 'lower', 'title', 'capitalize', 'isdigit', 'isalpha', 'isspace', '__init__', '__str__', '__repr__', '__len__', '__eq__', '__lt__', '__gt__', 'self', 'cls', 'super'];
    builtins.forEach(fn => {
        const regex = new RegExp(`\\b${fn}\\b`, 'g');
        html = html.replace(regex, match => {
            if (match.includes('__PH')) return match;
            return addPlaceholder(`<span class="builtin">${match}</span>`);
        });
    });
    
    // 9. 处理数字
    html = html.replace(/\b\d+\.?\d*\b/g, match => {
        if (match.includes('__PH')) return match;
        return addPlaceholder(`<span class="number">${match}</span>`);
    });
    
    // 10. 处理运算符
    html = html.replace(/[+\-*/%=<>!&|^~]+/g, match => {
        if (match.includes('__PH')) return match;
        return addPlaceholder(`<span class="operator">${match}</span>`);
    });
    
    // 最后还原所有占位符（按逆序避免短ID替换长ID的问题）
    placeholders.slice().reverse().forEach(({ id, content }) => {
        html = html.replace(id, content);
    });
    
    return html;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * 保留代码缩进：将每行前导空格转为 &nbsp;，防止HTML折叠空白
 * 注意：.python-code-body 已设 white-space: pre，空格本身不会折叠
 * 此函数仅供不带 pre 样式的普通元素使用（如 inline 内嵌代码）
 * 在带 white-space:pre 的容器内调用此函数会导致缩进翻倍，请勿使用
 */
function preserveIndent(html) {
    // white-space:pre 容器中不需要此转换，直接返回原始 html
    return html;
}

/**
 * 自动格式化Python代码缩进
 * 针对题目中无缩进的纯文本代码，智能推断正确的缩进层级
 * 
 * 改进点：
 * - 使用缩进栈精确跟踪嵌套层级
 * - 区分不同块类型（def/class vs if/for/while等）
 * - 正确处理嵌套函数定义
 * - 保留有意义的空行
 */
function autoFormatIndent(code) {
    const lines = code.split('\n');
    const INDENT = '    ';

    // 块类型定义
    const BLOCK_TYPES = {
        DEF: 'def',
        CLASS: 'class', 
        IF: 'if',
        ELIF: 'elif',
        ELSE: 'else',
        FOR: 'for',
        WHILE: 'while',
        TRY: 'try',
        EXCEPT: 'except',
        FINALLY: 'finally',
        WITH: 'with'
    };

    // 检测块起始类型
    function getBlockType(line) {
        const trimmed = line.trim();
        if (!trimmed.endsWith(':')) return null;
        
        for (const [key, type] of Object.entries(BLOCK_TYPES)) {
            if (trimmed.startsWith(type + ' ')) return type;
        }
        return null;
    }

    // 检测是否需要回退（elif/else/except/finally）
    function getDedentType(line) {
        const trimmed = line.trim();
        const dedents = ['elif', 'else', 'except', 'finally'];
        for (const d of dedents) {
            // 排除中文冒号，匹配英文冒号或空格
            if (new RegExp('^' + d + '(?:\\s*:|\\s+[^：])').test(trimmed)) return d;
        }
        return null;
    }

    // 缩进栈：每个元素记录 { type, level }
    const indentStack = [];
    let currentLevel = 0;
    const result = [];

    for (let i = 0; i < lines.length; i++) {
        const line = lines[i];
        const trimmed = line.trim();

        // 空行处理：保留单个空行，但不超过1个连续空行
        if (trimmed === '') {
            if (result.length > 0 && result[result.length - 1] !== '') {
                result.push('');
            }
            continue;
        }

        // === 缩进回退判断 ===

        // 1. elif/else/except/finally → 回退到对应的if/try层级
        const dedentType = getDedentType(trimmed);
        if (dedentType && indentStack.length > 0) {
            // 找到匹配的父级块
            let found = false;
            while (indentStack.length > 0) {
                const top = indentStack[indentStack.length - 1];
                if ((dedentType === 'elif' || dedentType === 'else') && top.type === 'if') {
                    currentLevel = top.level;
                    found = true;
                    break;
                }
                if ((dedentType === 'elif' || dedentType === 'else') && top.type === 'elif') {
                    currentLevel = top.level;
                    found = true;
                    break;
                }
                if ((dedentType === 'except' || dedentType === 'finally') && top.type === 'try') {
                    currentLevel = top.level;
                    found = true;
                    break;
                }
                // 弹出不匹配的块
                indentStack.pop();
            }
            if (!found) {
                // 如果没找到匹配，简单回退一级
                currentLevel = Math.max(0, currentLevel - 1);
            }
        }
        // 2. 新的def/class/@ → 弹回顶级（因为这些只能出现在模块顶层或类内部）
        else if (/^(def |class |@)/.test(trimmed) && currentLevel > 0) {
            // 检查是否在类内部：如果栈顶是class，则保持一级缩进
            const topBlock = indentStack.length > 0 ? indentStack[indentStack.length - 1] : null;
            if (topBlock && topBlock.type === 'class' && trimmed.startsWith('def ')) {
                currentLevel = 1;
            } else {
                currentLevel = 0;
                indentStack.length = 0; // 清空栈
            }
        }

        // 输出当前行（带当前缩进级别）
        result.push(INDENT.repeat(currentLevel) + trimmed);

        // 块起始语句且以冒号结尾 → 下一行+1级，并入栈
        const blockType = getBlockType(trimmed);
        if (blockType) {
            indentStack.push({ type: blockType, level: currentLevel });
            currentLevel++;
        }
    }

    return result.join('\n');
}

/**
 * 拆分代码+中文混同行
 * 例如: "sum=sum+i        运行以上程序，输出结果是15。"
 * → { code: "sum=sum+i", text: "运行以上程序，输出结果是15。" }
 * 如果不是混同行（纯代码或纯文本），返回 null
 * 注意：字符串字面量内部的中文不拆分（如 input("请输入整数")）
 */
function splitCodeAndChinese(line) {
    const trimmed = line.trim();
    if (!trimmed) return null;

    // 检测是否包含3个以上连续中文字符（非注释）
    const chinesePattern = /[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]{3,}/;
    if (!chinesePattern.test(trimmed)) return null;

    // 找到第一个中文的位置
    const splitIndex = trimmed.search(/[\u4e00-\u9fff]/);
    if (splitIndex <= 0) return null; // 行首就是中文

    // === 关键检查：中文是否在字符串字面量内部 ===
    const beforeChinese = trimmed.substring(0, splitIndex);
    // 统计前面的单引号和双引号数量（排除转义的）
    const singleQuotes = (beforeChinese.match(/'/g) || []).length;
    const doubleQuotes = (beforeChinese.match(/"/g) || []).length;
    // 如果某个引号类型是奇数，说明中文在字符串内部 → 不拆分
    if (singleQuotes % 2 === 1 || doubleQuotes % 2 === 1) return null;

    const codePart = beforeChinese.trim();
    const textPart = trimmed.substring(splitIndex).trim();

    // 代码部分必须看起来像有效代码
    if (!codePart || codePart.length < 2) return null;
    if (!/^[a-zA-Z_\d][\w\s()*+=/\-!,.\[\]'"`:{}]*$/.test(codePart)) return null;

    return { code: line.substring(0, splitIndex).replace(/\s+$/, ''), text: textPart };
}

/**
 * 智能渲染题目文本：自动检测代码块，用代码窗口展示
 * 适用于选择题/判断题题目中包含Python代码的情况
 */
function renderQuestionWithCode(text) {
    if (!text) return '';
    
    const lines = text.split('\n');
    const parts = [];  // { type: 'text'|'code', content: string }
    let currentCode = [];
    let inCodeBlock = false;
    
    // Python代码行特征（用于自动检测）
    function isCodeLine(line) {
        const trimmed = line.trim();
        if (!trimmed) return false; // 空行不作为代码起始判断，但在代码块内保留
        
        // 明确的代码模式（优先级最高）
        if (/^(def |class |import |from |@|print\(|input\(|return |for |while |if |elif |else(?!\s*：)|except |finally |try:|with |yield |raise |assert |pass |break |continue|global |nonlocal )/.test(trimmed)) return true;
        
        // 赋值语句（包括 = += -= *= /= //= %= **= 等）- 限制长度避免误判长文本
        if (/^[a-zA-Z_]\w*\s*(\+|-|\*|\/|\/\/|%|\*\*)?=[^=]/.test(trimmed) && trimmed.length < 80 && !/[，。！？；：""''（）【】]/.test(trimmed)) return true;
        
        // 函数调用（含括号）- 排除纯中文内容
        if (/^[a-zA-Z_]\w*\([^)]*\)$/.test(trimmed) && trimmed.length < 80 && !/[\u4e00-\u9fff]/.test(trimmed)) return true;
        
        // 缩进行（4空格或以上开头）- 在代码块内时更敏感
        if (/^(    |\t).+/.test(trimmed)) return true;
        
        // 列表/字典字面量（以 [ 或 { 开头）
        if (/^[\[\{]/.test(trimmed) && !/[\u4e00-\u9fff]/.test(trimmed)) return true;
        
        return false;
    }
    
    // 判断一行是否为明显的中文文本（用于代码块内判断是否应退出）
    function isChineseText(line) {
        const trimmed = line.trim();
        if (!trimmed) return false;
        // 如果以纯中文开头且没有代码特征，视为中文文本
        if (/^[\u4e00-\u9fff]/.test(trimmed) && !/[a-zA-Z_]\w*\s*[\+\-\*/%]?=/.test(trimmed) && !/^(def |class |import |from |return |for |while |if |elif |else |except |finally |try:|with |print\(|input\()/.test(trimmed)) return true;
        // 如果是选项（A. B. C. D.）
        if (/^[A-D][\.\．、]/.test(trimmed)) return true;
        return false;
    }

    for (let i = 0; i < lines.length; i++) {
        const line = lines[i];
        const codeLike = isCodeLine(line);

        if (codeLike && !inCodeBlock) {
            // 检查是否为代码+中文混同行（如 "sum=sum+i    运行结果为15。"）
            const mixedSplit = splitCodeAndChinese(line);
            if (mixedSplit) {
                currentCode = [mixedSplit.code];
                inCodeBlock = true;
                currentCode._trailingText = mixedSplit.text;
            } else {
                currentCode = [line];
                inCodeBlock = true;
            }
        } else if (inCodeBlock) {
            // 在代码块内时，只要不是明显的中文文本行，就保留在代码块中
            if (isChineseText(line)) {
                parts.push({ type: 'code', content: currentCode.join('\n') });
                if (currentCode._trailingText) {
                    parts.push({ type: 'text', content: currentCode._trailingText });
                }
                parts.push({ type: 'text', content: line });
                currentCode = [];
                inCodeBlock = false;
            } else {
                currentCode.push(line);
            }
        } else {
            parts.push({ type: 'text', content: line });
        }
    }
    
    // 处理末尾残留的代码块
    if (currentCode.length > 0) {
        parts.push({ type: 'code', content: currentCode.join('\n') });
    }
    
    // 渲染成HTML，连续相邻的代码块合并为一个窗口
    let html = '';
    // 先合并连续的 code 类型 parts
    const mergedParts = [];
    for (const part of parts) {
        const last = mergedParts[mergedParts.length - 1];
        if (part.type === 'code' && last && last.type === 'code') {
            // 合并：两段代码之间插入空行
            last.content += '\n\n' + part.content;
        } else {
            mergedParts.push({ ...part });
        }
    }

    for (const part of mergedParts) {
        if (part.type === 'code') {
            // 去除公共前缀缩进后直接高亮，保留原始缩进
            const trimmedCode = trimCommonIndent(part.content);
            html += `<div class="python-code-window" style="margin: 12px 0;">
                <div class="python-code-header">
                    <span class="python-code-title">Python</span>
                </div>
                <div class="python-code-body" style="white-space: pre; tab-size: 4;">${highlightPythonCode(smartFormatCode(trimmedCode))}</div>
            </div>`;
        } else if (part.content.trim()) {
            html += `<p style="margin: 8px 0; line-height: 1.8; white-space: pre-wrap;">${escapeHtml(part.content)}</p>`;
        }
    }
    
    // 如果没有检测到任何代码块，回退到纯文本
    if (!parts.some(p => p.type === 'code')) {
        return escapeHtml(text);
    }
    
    return html;
}

// ===== 多样化习题渲染 =====
function renderQuiz(module) {
    // 移除旧的习题容器
    const oldQuiz = document.querySelector('.quiz-container');
    if (oldQuiz) oldQuiz.remove();
    
    if (!module.quiz || module.quiz.length === 0) return;
    
    const quiz = module.quiz[currentQuizIndex];
    const container = document.createElement('div');
    container.className = 'quiz-container';
    
    let typeLabel = '';
    switch(quiz.type) {
        case 'choice': typeLabel = '单选题'; break;
        case 'fill': typeLabel = '填空题'; break;
        case 'judge': typeLabel = '判断题'; break;
        case 'code': typeLabel = '代码补全'; break;
        default: typeLabel = '习题';
    }
    
    let optionsHtml = '';
    if (quiz.type === 'choice') {
        optionsHtml = `<div class="options">${quiz.options.map((opt, i) => `
            <div class="option" data-index="${i}" onclick="selectOption(${i})">
                <div class="option-label">${String.fromCharCode(65 + i)}</div>
                <span>${escapeHtml(opt)}</span>
            </div>
        `).join('')}</div>`;
    } else if (quiz.type === 'fill') {
        optionsHtml = `
            <div style="margin: 15px 0;">
                <input type="text" id="fillAnswer" placeholder="请输入答案" 
                    style="width: 100%; padding: 10px; background: var(--bg-secondary); border: 1px solid var(--border-color); border-radius: 4px; color: var(--text-primary); font-size: 0.9rem;">
            </div>
        `;
    } else if (quiz.type === 'judge') {
        optionsHtml = `
            <div class="options">
                <div class="option" data-index="0" onclick="selectOption(0)">
                    <div class="option-label">A</div>
                    <span>正确</span>
                </div>
                <div class="option" data-index="1" onclick="selectOption(1)">
                    <div class="option-label">B</div>
                    <span>错误</span>
                </div>
            </div>
        `;
    } else if (quiz.type === 'code') {
        optionsHtml = `
            <div style="margin: 15px 0;">
                <div class="python-code-window" style="margin-bottom: 10px;">
                    <div class="python-code-header">
                        <span class="python-code-title">Python</span>
                    </div>
                    <div class="python-code-body" style="white-space: pre; tab-size: 4;">${highlightPythonCode(smartFormatCode(trimCommonIndent(quiz.question)))}</div>
                </div>
                <input type="text" id="codeAnswer" placeholder="多个答案用逗号分隔，如: answer1,answer2" 
                    style="width: 100%; padding: 10px; background: var(--bg-secondary); border: 1px solid var(--border-color); border-radius: 4px; color: var(--text-primary); font-size: 0.9rem;">
            </div>
        `;
    }
    
    const questionText = quiz.type === 'code' ? '请补全上述代码中的空缺部分：' : quiz.question;
    
    container.innerHTML = `
        <div class="quiz-header">
            <h4>章节练习 (${currentQuizIndex + 1}/${module.quiz.length})</h4>
            <span class="quiz-type">${typeLabel}</span>
        </div>
        <div class="question">${renderQuestionWithCode(questionText)}</div>
        ${optionsHtml}
        <div class="quiz-actions">
            <button class="btn btn-primary" id="submitQuizBtn" onclick="submitQuiz()">提交答案</button>
            <button class="btn" id="nextQuizBtn" onclick="nextQuiz()" style="display:none">下一题</button>
            <button class="btn ai-help-btn" onclick="askAIForHelp()">问AI这题</button>
        </div>
        <div id="quizResult"></div>
    `;
    
    const contentBody = document.getElementById('contentBody');
    const navButtons = contentBody.querySelector('.nav-buttons');
    if (navButtons) {
        contentBody.insertBefore(container, navButtons);
    } else {
        contentBody.appendChild(container);
    }
}

function selectOption(index) {
    if (quizSubmitted) return;
    
    document.querySelectorAll('.option').forEach(opt => opt.classList.remove('selected'));
    document.querySelector(`.option[data-index="${index}"]`).classList.add('selected');
    quizAnswers[currentQuizIndex] = index;
}

function submitQuiz() {
    if (quizSubmitted) return;
    
    const quiz = learningModules[currentModuleIndex].quiz[currentQuizIndex];
    let userAnswer = quizAnswers[currentQuizIndex];
    let isCorrect = false;
    
    if (quiz.type === 'choice' || quiz.type === 'judge') {
        if (userAnswer === undefined) {
            alert('请先选择答案');
            return;
        }
        isCorrect = userAnswer === quiz.answer;
    } else if (quiz.type === 'fill') {
        const input = document.getElementById('fillAnswer');
        userAnswer = input.value.trim();
        if (!userAnswer) {
            alert('请输入答案');
            return;
        }
        isCorrect = userAnswer.toLowerCase() === quiz.answer.toLowerCase();
    } else if (quiz.type === 'code') {
        const input = document.getElementById('codeAnswer');
        userAnswer = input.value.trim();
        if (!userAnswer) {
            alert('请输入答案');
            return;
        }
        const answers = quiz.answer.split(',').map(a => a.trim().toLowerCase());
        const userAnswers = userAnswer.split(',').map(a => a.trim().toLowerCase());
        isCorrect = answers.every((a, i) => userAnswers[i] === a);
    }
    
    quizSubmitted = true;
    
    // 显示结果
    const resultDiv = document.getElementById('quizResult');
    resultDiv.className = `result-display ${isCorrect ? 'correct' : 'wrong'}`;
    resultDiv.innerHTML = `
        <div class="result-title">${isCorrect ? '回答正确' : '回答错误'}</div>
        <div class="explanation">
            <strong>正确答案：</strong>${formatAnswer(quiz)}<br><br>
            <strong>解析：</strong>${quiz.explanation}
        </div>
    `;
    
    // 高亮选项
    if (quiz.type === 'choice' || quiz.type === 'judge') {
        document.querySelectorAll('.option').forEach((opt, i) => {
            if (i === quiz.answer) opt.classList.add('correct');
            else if (i === userAnswer && !isCorrect) opt.classList.add('wrong');
        });
    }
    
    document.getElementById('submitQuizBtn').style.display = 'none';
    document.getElementById('nextQuizBtn').style.display = 'inline-block';
}

function formatAnswer(quiz) {
    if (quiz.type === 'choice') {
        return `${String.fromCharCode(65 + quiz.answer)}. ${quiz.options[quiz.answer]}`;
    } else if (quiz.type === 'judge') {
        return quiz.answer ? '正确' : '错误';
    } else {
        return quiz.answer;
    }
}

function nextQuiz() {
    const module = learningModules[currentModuleIndex];
    if (currentQuizIndex < module.quiz.length - 1) {
        currentQuizIndex++;
        quizAnswers = {};
        quizSubmitted = false;
        renderQuiz(module);
    } else {
        alert('恭喜完成本章节所有练习！');
    }
}

function askAIForHelp() {
    const quiz = learningModules[currentModuleIndex].quiz[currentQuizIndex];
    const question = quiz.type === 'code' ? '请补全代码中的空缺部分' : quiz.question;
    
    // 构建完整题目信息，包含所有选项
    let optionsText = '';
    if (quiz.type === 'choice' && quiz.options && quiz.options.length > 0) {
        optionsText = '\n\n选项：\n' + quiz.options.map((opt, i) => `${String.fromCharCode(65 + i)}. ${opt}`).join('\n');
    } else if (quiz.type === 'judge') {
        optionsText = '\n\n选项：\nA. 正确\nB. 错误';
    }
    
    const prompt = `请详细讲解这道${quiz.type === 'choice' ? '选择题' : quiz.type === 'fill' ? '填空题' : quiz.type === 'judge' ? '判断题' : '代码题'}：\n\n题目：${question}${optionsText}\n\n正确答案：${formatAnswer(quiz)}\n\n请给出详细的解题思路和知识点讲解。`;
    
    sendMessage(prompt);
    // 打开AI聊天面板
    const chatPanel = document.getElementById('ai-chat-panel');
    if (chatPanel && chatPanel.classList.contains('collapsed')) {
        toggleChat();
    }
}

// ===== 真题栏目 =====
function showExamPage() {
    // 更新导航
    document.querySelectorAll('.module-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelector('.module-btn.exam-nav').classList.add('active');
    
    // 隐藏其他页面
    document.getElementById('startScreen').style.display = 'none';
    document.getElementById('learningContent').style.display = 'none';
    document.getElementById('mockExamContainer').classList.remove('active');
    document.getElementById('examResultPanel').classList.remove('active');
    document.getElementById('examPage').style.display = 'block';
    document.body.classList.remove('exam-active');
    
    renderExamList();
    updateAIContext('正在浏览历年真题');
}

function renderExamList() {
    const container = document.getElementById('examFullpage');
    
    let html = `
        <div class="exam-fullpage-header">
            <h2>[真题] 历年真题</h2>
            <div class="exam-stats">
                <div class="exam-stat-item">试卷数: <span class="exam-stat-value">${examPapers.length}</span></div>
                <div class="exam-stat-item">总题数: <span class="exam-stat-value">${examPapers.reduce((sum, p) => sum + p.totalQuestions, 0)}</span></div>
            </div>
        </div>
        <p style="color: var(--text-secondary); margin-bottom: 20px; font-size: 0.9rem;">
            选择一套真题进行练习，或点击"模拟考试"进行全真模拟（限时90分钟）。
        </p>
    `;
    
    examPapers.forEach(paper => {
        html += `
            <div class="exam-paper-card" onclick="showExamPaper('${paper.id}')">
                <div class="exam-paper-title">
                    ${paper.title}
                    <span class="exam-paper-badge">${paper.totalQuestions}题</span>
                </div>
                <div class="exam-paper-info">
                    <span>时间: ${paper.duration}分钟</span>
                    <span>日期: ${paper.date}</span>
                </div>
                <div class="exam-paper-actions">
                    <button class="btn btn-primary" onclick="event.stopPropagation(); startMockExam('${paper.id}')">模拟考试</button>
                    <button class="btn" onclick="event.stopPropagation(); showExamPaper('${paper.id}')">查看题目</button>
                </div>
            </div>
        `;
    });
    
    container.innerHTML = html;
}

function showExamPaper(paperId) {
    const paper = examPapers.find(p => p.id === paperId);
    if (!paper) return;
    
    currentExamPaper = paper;
    currentExamQuestionIndex = 0;
    mockExamAnswers = {};
    mockExamSubmitted = false;
    currentExamAllQuestions = [
        ...(paper.questions || []),
        ...(paper.judgeQuestions || []),
        ...(paper.programmingQuestions || [])
    ];
    
    const container = document.getElementById('examFullpage');
    
    let html = `
        <div class="exam-fullpage-header">
            <h2>${paper.title}</h2>
            <button class="btn" onclick="showExamPage()">返回列表</button>
        </div>
        <div class="exam-year-tabs">
            <button class="exam-year-tab active" onclick="filterExamQuestions('all')">全部</button>
            <button class="exam-year-tab" onclick="filterExamQuestions('choice')">选择题</button>
            <button class="exam-year-tab" onclick="filterExamQuestions('judge')">判断题</button>
            <button class="exam-year-tab" onclick="filterExamQuestions('programming')">编程题</button>
        </div>
    `;
    
    currentExamAllQuestions.forEach((q, i) => {
        html += renderExamQuestion(q, i, false);
    });
    
    container.innerHTML = html;
    updateAIContext(`正在查看：${paper.title}`);
}

function renderExamQuestion(q, index, isMock) {
    const typeLabels = { choice: '选择题', judge: '判断题', programming: '编程题' };
    const typeLabel = typeLabels[q.type] || '其他';
    
    let optionsHtml = '';
    if (q.type === 'choice' && q.options) {
        optionsHtml = `<div class="exam-options-list">${q.options.map((opt, i) => `
            <div class="exam-option-item" data-q="${index}" data-opt="${i}" onclick="selectExamOption(${index}, ${i})">
                <span class="exam-opt-label">${String.fromCharCode(65 + i)}</span>
                <span>${escapeHtml(opt)}</span>
            </div>
        `).join('')}</div>`;
    } else if (q.type === 'judge') {
        optionsHtml = `<div class="exam-options-list">
            <div class="exam-option-item" data-q="${index}" data-opt="0" onclick="selectExamOption(${index}, 0)">
                <span class="exam-opt-label">A</span>
                <span>正确</span>
            </div>
            <div class="exam-option-item" data-q="${index}" data-opt="1" onclick="selectExamOption(${index}, 1)">
                <span class="exam-opt-label">B</span>
                <span>错误</span>
            </div>
        </div>`;
    } else if (q.type === 'programming') {
        optionsHtml = `<div class="programming-area">
            <div class="python-code-window" style="margin-bottom: 10px;">
                <div class="python-code-header"><span class="python-code-title">Python（题目代码）</span></div>
                <div class="python-code-body" style="white-space: pre; tab-size: 4;">${highlightPythonCode(smartFormatCode(trimCommonIndent(q.code || '')))}</div>
            </div>
            <div class="programming-hint">在下方输入框中编写你的代码，然后点击提交给AI评分</div>
            <textarea class="programming-editor" id="prog-editor-${index}" placeholder="在这里输入你的代码..."></textarea>
            <button class="programming-submit-btn" id="prog-submit-${index}" onclick="submitProgrammingAnswer(${index}, 'exam')">提交给AI评分</button>
            <div class="programming-result" id="prog-result-${index}" style="display:none"></div>
        </div>`;
    }
    
    let answerContent = '';
    if (q.type === 'choice') {
        answerContent = String.fromCharCode(65 + q.answer) + '. ' + q.options[q.answer];
    } else if (q.type === 'judge') {
        answerContent = q.answer === true ? '正确' : '错误';
    } else if (q.type === 'programming') {
        answerContent = `<div class="python-code-window" style="margin: 8px 0;">
            <div class="python-code-header"><span class="python-code-title">参考答案</span></div>
            <div class="python-code-body" style="white-space: pre; tab-size: 4;">${highlightPythonCode(smartFormatCode(trimCommonIndent(q.answer || '')))}</div>
        </div>`;
    } else {
        answerContent = q.answer;
    }
    
    return `
        <div class="exam-question" data-index="${index}" data-type="${q.type}">
            <div class="exam-question-header">
                <span class="exam-question-num">第${index + 1}题</span>
                <span class="exam-question-type">${typeLabel}</span>
            </div>
            <div class="exam-question-text">${q.type === 'programming' ? escapeHtml(q.question).replace(/\n/g, '<br>') : renderQuestionWithCode(q.question)}</div>
            ${optionsHtml}
            <button class="exam-answer-toggle" onclick="toggleExamAnswer(${index})">查看答案</button>
            <div class="exam-answer" id="exam-answer-${index}">
                <div class="exam-answer-label">正确答案</div>
                <div class="exam-answer-content">
                    ${answerContent}
                    <br><br>
                    <strong>解析：</strong>${q.explanation || '无'}
                </div>
            </div>
        </div>
    `;
}

function selectExamOption(qIndex, optIndex) {
    if (mockExamSubmitted) return;
    
    document.querySelectorAll(`.exam-option-item[data-q="${qIndex}"]`).forEach(opt => opt.classList.remove('selected'));
    document.querySelector(`.exam-option-item[data-q="${qIndex}"][data-opt="${optIndex}"]`).classList.add('selected');
    mockExamAnswers[qIndex] = optIndex;
}

function toggleExamAnswer(index) {
    const answer = document.getElementById(`exam-answer-${index}`);
    answer.classList.toggle('show');
}

function filterExamQuestions(type) {
    document.querySelectorAll('.exam-year-tab').forEach(tab => tab.classList.remove('active'));
    event.target.classList.add('active');
    
    document.querySelectorAll('.exam-question').forEach(q => {
        if (type === 'all' || q.dataset.type === type) {
            q.style.display = 'block';
        } else {
            q.style.display = 'none';
        }
    });
}

// ===== 模拟考试 =====
function startMockExam(paperId) {
    const paper = examPapers.find(p => p.id === paperId);
    if (!paper) return;
    
    if (!confirm(`即将开始${paper.title}模拟考试\n\n考试时间：${paper.duration}分钟\n题目数量：${paper.totalQuestions}题\n\n准备好了吗？`)) {
        return;
    }
    
    currentExamPaper = paper;
    mockExamAnswers = {};
    mockExamSubmitted = false;
    programmingScores = {};
    examTimeRemaining = paper.duration * 60;
    currentExamAllQuestions = [
        ...(paper.questions || []),
        ...(paper.judgeQuestions || []),
        ...(paper.programmingQuestions || [])
    ];
    
    // 隐藏其他页面
    document.getElementById('startScreen').style.display = 'none';
    document.getElementById('learningContent').style.display = 'none';
    document.getElementById('examPage').style.display = 'none';
    document.getElementById('examResultPanel').classList.remove('active');
    document.getElementById('mockExamContainer').classList.add('active');
    document.body.classList.add('exam-active');
    
    // 渲染题目
    const container = document.getElementById('mockExamQuestions');
    container.innerHTML = currentExamAllQuestions.map((q, i) => renderMockQuestion(q, i)).join('');
    
    // 开始计时
    startExamTimer();
    updateAIContext(`正在进行模拟考试：${paper.title}`);
}

function renderMockQuestion(q, index) {
    const typeLabels = { choice: '选择题', judge: '判断题', programming: '编程题' };
    const typeLabel = typeLabels[q.type] || '其他';
    
    let optionsHtml = '';
    if (q.type === 'choice' && q.options) {
        optionsHtml = `<div class="mock-options">${q.options.map((opt, i) => `
            <div class="mock-option" data-q="${index}" data-opt="${i}" onclick="selectMockOption(${index}, ${i})">
                <div class="mock-opt-label">${String.fromCharCode(65 + i)}</div>
                <span>${escapeHtml(opt)}</span>
            </div>
        `).join('')}</div>`;
    } else if (q.type === 'judge') {
        optionsHtml = `<div class="mock-options">
            <div class="mock-option" data-q="${index}" data-opt="0" onclick="selectMockOption(${index}, 0)">
                <div class="mock-opt-label">A</div>
                <span>正确</span>
            </div>
            <div class="mock-option" data-q="${index}" data-opt="1" onclick="selectMockOption(${index}, 1)">
                <div class="mock-opt-label">B</div>
                <span>错误</span>
            </div>
        </div>`;
    } else if (q.type === 'programming') {
        optionsHtml = `<div class="programming-area">
            <div class="python-code-window" style="margin-bottom: 10px;">
                <div class="python-code-header"><span class="python-code-title">Python（题目代码）</span></div>
                <div class="python-code-body" style="white-space: pre; tab-size: 4;">${highlightPythonCode(smartFormatCode(trimCommonIndent(q.code || '')))}</div>
            </div>
            <div class="programming-hint">在下方输入框中编写你的代码，然后点击提交给AI评分</div>
            <textarea class="programming-editor" id="mock-prog-editor-${index}" placeholder="在这里输入你的代码..."></textarea>
            <button class="programming-submit-btn" id="mock-prog-submit-${index}" onclick="submitProgrammingAnswer(${index}, 'mock')">提交给AI评分</button>
            <div class="programming-result" id="mock-prog-result-${index}" style="display:none"></div>
        </div>`;
    }
    
    return `
        <div class="mock-question-item" id="mock-q-${index}">
            <div class="mock-question-header">
                <span class="mock-question-num">第 ${index + 1} 题</span>
                <span class="mock-question-type">${typeLabel}</span>
            </div>
            <div class="mock-question-text">${q.type === 'programming' ? escapeHtml(q.question).replace(/\n/g, '<br>') : renderQuestionWithCode(q.question)}</div>
            ${optionsHtml}
        </div>
    `;
}

function selectMockOption(qIndex, optIndex) {
    if (mockExamSubmitted) return;
    
    document.querySelectorAll(`.mock-option[data-q="${qIndex}"]`).forEach(opt => opt.classList.remove('selected'));
    document.querySelector(`.mock-option[data-q="${qIndex}"][data-opt="${optIndex}"]`).classList.add('selected');
    mockExamAnswers[qIndex] = optIndex;
    
    // 更新进度
    updateMockExamProgress();
}

function updateMockExamProgress() {
    const answered = Object.keys(mockExamAnswers).length;
    const total = currentExamAllQuestions.length;
    document.getElementById('mockExamProgress').textContent = `第 ${Math.max(1, currentExamQuestionIndex + 1)}/${total} 题 | 已答 ${answered}/${total}`;
}

function startExamTimer() {
    const timerEl = document.getElementById('examTimer');
    const timerText = document.getElementById('examTimerText');
    timerEl.classList.add('show');
    
    updateTimerDisplay();
    
    examTimerInterval = setInterval(() => {
        examTimeRemaining--;
        updateTimerDisplay();
        
        if (examTimeRemaining <= 0) {
            clearInterval(examTimerInterval);
            submitMockExam();
        }
    }, 1000);
}

function updateTimerDisplay() {
    const timerEl = document.getElementById('examTimer');
    const timerText = document.getElementById('examTimerText');
    
    const minutes = Math.floor(examTimeRemaining / 60);
    const seconds = examTimeRemaining % 60;
    timerText.textContent = `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
    
    // 警告颜色
    timerEl.classList.remove('warning', 'danger');
    if (examTimeRemaining <= 300) { // 5分钟
        timerEl.classList.add('danger');
    } else if (examTimeRemaining <= 600) { // 10分钟
        timerEl.classList.add('warning');
    }
}

function submitMockExam() {
    if (mockExamSubmitted) return;
    
    clearInterval(examTimerInterval);
    mockExamSubmitted = true;
    
    // 计算分数
    let correct = 0;
    const total = currentExamAllQuestions.length;
    
    currentExamAllQuestions.forEach((q, i) => {
        let expectedAnswer = q.answer;
        // 判断题：answer是true/false，对应选项0/1
        if (q.type === 'judge') {
            expectedAnswer = q.answer === true ? 0 : 1;
        } else if (q.type === 'programming') {
            // 编程题：根据AI评分判断，>=60分算正确
            expectedAnswer = 0;
            const progScore = programmingScores[i];
            if (progScore && progScore.score >= 60) {
                correct++;
            }
            return; // 跳过下面的判断，因为编程题不走mockExamAnswers
        }
        if (mockExamAnswers[i] === expectedAnswer) {
            correct++;
        }
    });
    
    const score = Math.round((correct / total) * 100);
    
    // 显示结果
    document.getElementById('mockExamContainer').classList.remove('active');
    document.body.classList.remove('exam-active');
    document.getElementById('examResultPanel').classList.add('active');
    document.getElementById('examTimer').classList.remove('show');
    
    const scoreEl = document.getElementById('examResultScore');
    scoreEl.textContent = score;
    scoreEl.className = `exam-result-score ${score >= 60 ? 'pass' : 'fail'}`;
    
    document.getElementById('resultTotal').textContent = total;
    document.getElementById('resultCorrect').textContent = correct;
    document.getElementById('resultWrong').textContent = total - correct;
    
    updateAIContext(`模拟考试完成：${currentExamPaper.title}，得分 ${score}分`);
}

function backToExamList() {
    document.getElementById('examResultPanel').classList.remove('active');
    showExamPage();
}

function reviewMockExam() {
    // 显示试卷和答案对比
    const container = document.getElementById('examFullpage');
    
    let html = `
        <div class="exam-fullpage-header">
            <h2>${currentExamPaper.title} - 答案解析</h2>
            <button class="btn" onclick="showExamPage()">返回列表</button>
        </div>
    `;
    
    currentExamAllQuestions.forEach((q, i) => {
        const userAnswer = mockExamAnswers[i];
        let expectedAnswer = q.answer;
        let answerLabel = '';
        let userAnswerLabel = '';
        
        if (q.type === 'judge') {
            expectedAnswer = q.answer === true ? 0 : 1;
            answerLabel = expectedAnswer === 0 ? '正确' : '错误';
            userAnswerLabel = userAnswer !== undefined ? (userAnswer === 0 ? '正确' : '错误') : '未作答';
        } else if (q.type === 'programming') {
            expectedAnswer = 0;
            answerLabel = '见解析';
            const progScore = programmingScores[i];
            userAnswerLabel = progScore ? `AI评分：${progScore.score}分` : '未作答';
        } else {
            answerLabel = String.fromCharCode(65 + expectedAnswer);
            userAnswerLabel = userAnswer !== undefined ? String.fromCharCode(65 + userAnswer) : '未作答';
        }
        
        let isCorrect = false;
        if (q.type === 'programming') {
            const progScore = programmingScores[i];
            isCorrect = progScore && progScore.score >= 60;
        } else {
            isCorrect = userAnswer === expectedAnswer;
        }
        
        html += `
            <div class="exam-question" style="border-color: ${isCorrect ? 'var(--success)' : 'var(--error)'};">
                <div class="exam-question-header">
                    <span class="exam-question-num">第${i + 1}题 ${isCorrect ? '(正确)' : '(错误)'}</span>
                </div>
                <div class="exam-question-text">${renderQuestionWithCode(q.question)}</div>
                <div class="exam-answer" style="display: block;">
                    <div class="exam-answer-label">正确答案</div>
                    <div class="exam-answer-content">
                        你的答案：${userAnswerLabel}<br>
                        正确答案：${answerLabel}<br><br>
                        <strong>解析：</strong>${q.explanation || '无'}
                    </div>
                </div>
            </div>
        `;
    });
    
    container.innerHTML = html;
    document.getElementById('examResultPanel').classList.remove('active');
    document.getElementById('examPage').style.display = 'block';
}

// ===== 导航控制 =====
function startLearning() {
    loadModule(0);
}

function previousModule() {
    if (currentModuleIndex > 0) {
        loadModule(currentModuleIndex - 1);
    }
}

function nextModule() {
    if (currentModuleIndex < learningModules.length - 1) {
        loadModule(currentModuleIndex + 1);
    } else {
        alert('恭喜完成所有学习模块！');
    }
}

function updateProgress() {
    const current = currentModuleIndex + 1;
    const total = learningModules.length;
    document.getElementById('progressText').textContent = `${current}/${total}`;
    document.getElementById('progressFill').style.width = `${(current / total) * 100}%`;
}

function toggleSidebar() {
    const layout = document.querySelector('.main-layout');
    isSidebarCollapsed = !isSidebarCollapsed;
    layout.classList.toggle('sidebar-collapsed', isSidebarCollapsed);
}

function scrollToTop() {
    const contentArea = document.querySelector('.content-area');
    if (contentArea) {
        contentArea.scrollTo({ top: 0, behavior: 'smooth' });
    } else {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
}

function scrollToBottom() {
    const contentArea = document.querySelector('.content-area');
    if (contentArea) {
        contentArea.scrollTo({ top: contentArea.scrollHeight, behavior: 'smooth' });
    } else {
        window.scrollTo({ top: document.documentElement.scrollHeight, behavior: 'smooth' });
    }
}

function scrollAIMessagesToBottom() {
    const aiMessages = document.getElementById('aiMessages');
    if (aiMessages) {
        aiMessages.scrollTo({ top: aiMessages.scrollHeight, behavior: 'smooth' });
    }
}

// ===== AI功能 =====
function initChat() {
    if (!currentSessionId || !chatSessions.find(s => s.id === currentSessionId)) {
        createNewSession();
    }
    renderMessages();
}

function createNewSession() {
    const session = {
        id: Date.now().toString(),
        title: '新对话',
        preview: '',
        timestamp: Date.now(),
        messages: []
    };
    chatSessions.unshift(session);
    currentSessionId = session.id;
    currentMessages = [];
    saveSessions();
    renderChatHistory();
    renderMessages();
    return session;
}

function loadSession(sessionId) {
    const session = chatSessions.find(s => s.id === sessionId);
    if (session) {
        currentSessionId = sessionId;
        currentMessages = session.messages || [];
        localStorage.setItem('currentSessionId', sessionId);
    } else {
        createNewSession();
    }
}

function saveSessions() {
    localStorage.setItem('chatSessions', JSON.stringify(chatSessions));
    localStorage.setItem('currentSessionId', currentSessionId);
}

function switchAIMode(mode) {
    aiMode = mode;
    document.querySelectorAll('.ai-mode-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.mode === mode);
    });
    
    if (mode === 'standalone') {
        document.body.classList.add('ai-standalone');
        updateAIContext('独立问答模式');
        document.getElementById('askContentBtn').style.display = 'none';
    } else {
        document.body.classList.remove('ai-standalone');
        updateAIContext(currentContext || '准备就绪');
        document.getElementById('askContentBtn').style.display = 'inline-block';
    }
}

function updateAIContext(context) {
    currentContext = context;
    if (aiMode === 'companion') {
        document.getElementById('aiContext').textContent = context;
    }
}

function toggleAIFullscreen() {
    const panel = document.getElementById('aiPanel');
    panel.classList.toggle('fullscreen');
}

function exitAIFullscreen() {
    const panel = document.getElementById('aiPanel');
    panel.classList.remove('fullscreen');
}

function askCurrentContent() {
    const module = learningModules[currentModuleIndex];
    const question = `我正在学习"${module.title}"，请帮我总结一下这个模块的核心知识点，并给出一些学习建议。`;
    sendMessage(question);
}

function handleSendClick() {
    const input = document.getElementById('aiInput');
    const message = input.value.trim();
    if (!message || isWaitingForAI) return;
    
    input.value = '';
    sendMessage(message);
}

async function sendMessage(message) {
    if (!message.trim()) return;
    
    // 添加用户消息
    addMessage('user', message);
    
    // 更新会话预览
    const session = chatSessions.find(s => s.id === currentSessionId);
    if (session) {
        session.preview = message.substring(0, 50);
        session.timestamp = Date.now();
        if (session.title === '新对话') {
            session.title = message.substring(0, 20);
        }
        saveSessions();
        renderChatHistory();
    }
    
    // 显示加载状态
    isWaitingForAI = true;
    document.getElementById('aiSendBtn').disabled = true;
    showLoadingSpinner();
    
    try {
        const response = await callAI(message);
        hideLoadingSpinner();
        
        // 使用打字机效果显示AI回复
        typeMessage(response);
    } catch (error) {
        hideLoadingSpinner();
        addMessage('error', `请求失败：${error.message}`);
        isWaitingForAI = false;
        document.getElementById('aiSendBtn').disabled = false;
    }
}

async function callAI(message) {
    const apiUrl = window.location.origin + '/proxy/llm';
    
    const systemPrompt = `你是Python四级考试学习助手。当前学习场景：${currentContext || '一般学习'}。

你的职责：
1. 解答Python编程问题，特别是与Python四级考试相关的内容
2. 解释算法概念（枚举、递归、分治、模拟、排序等）
3. 帮助理解题目，给出解题思路
4. 提供代码示例和调试建议

请用中文回答，回答要清晰、有条理。对于代码问题，请提供完整的代码示例。`;

    const messages = [
        { role: 'system', content: systemPrompt },
        ...currentMessages.slice(-10).map(m => ({
            role: m.role === 'user' ? 'user' : 'assistant',
            content: m.content
        })),
        { role: 'user', content: message }
    ];
    
    const response = await fetch(apiUrl, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            model: 'qwen-turbo',
            messages: messages,
            max_tokens: 1500,
            temperature: 0.7
        })
    });
    
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.message || 'API请求失败');
    }
    
    const data = await response.json();
    // 兼容不同API响应格式
    if (data.choices && data.choices[0] && data.choices[0].message) {
        return data.choices[0].message.content;
    }
    if (data.output && data.output.choices && data.output.choices[0]) {
        return data.output.choices[0].message.content;
    }
    return JSON.stringify(data);
}

// ===== 编程题AI评分 =====
async function submitProgrammingAnswer(qIndex, source) {
    const editorId = source === 'mock' ? `mock-prog-editor-${qIndex}` : `prog-editor-${qIndex}`;
    const resultId = source === 'mock' ? `mock-prog-result-${qIndex}` : `prog-result-${qIndex}`;
    const submitId = source === 'mock' ? `mock-prog-submit-${qIndex}` : `prog-submit-${qIndex}`;
    const editor = document.getElementById(editorId);
    const resultDiv = document.getElementById(resultId);
    const submitBtn = document.getElementById(submitId);
    
    if (!editor || !editor.value.trim()) {
        alert('请先输入代码再提交');
        return;
    }
    
    const userCode = editor.value.trim();
    const q = source === 'mock' ? currentExamAllQuestions[qIndex] : currentExamAllQuestions[qIndex];
    
    submitBtn.disabled = true;
    submitBtn.textContent = 'AI评分中...';
    resultDiv.style.display = 'block';
    resultDiv.innerHTML = '<div style="color: var(--text-muted)">正在请AI审批评分，请稍候...</div>';
    
    try {
        const gradingResult = await callAIGrading(q, userCode);
        
        // 存储评分结果
        programmingScores[qIndex] = gradingResult;
        
        // 如果是模拟考试，更新进度
        if (source === 'mock') {
            mockExamAnswers[qIndex] = 0; // 标记为已作答
            updateMockExamProgress();
        }
        
        // 显示结果
        const scoreClass = gradingResult.score >= 80 ? 'score-good' : (gradingResult.score >= 60 ? 'score-mid' : 'score-bad');
        resultDiv.innerHTML = `
            <div class="score-badge ${scoreClass}">${gradingResult.score}分</div>
            <div class="grading-comment">${escapeHtml(gradingResult.comment)}</div>
        `;
        
        submitBtn.textContent = '重新提交';
    } catch (err) {
        resultDiv.innerHTML = `<div style="color: var(--error)">评分失败：${escapeHtml(err.message)}</div>`;
        submitBtn.textContent = '重新提交';
    } finally {
        submitBtn.disabled = false;
    }
}

async function callAIGrading(question, userCode) {
    const apiUrl = window.location.origin + '/proxy/llm';
    
    const systemPrompt = `你是Python四级考试的编程题阅卷老师。请严格、公正地评判学生提交的代码。

评分规则：
1. 满分100分
2. 代码是否能正确运行并解决问题（40分）
3. 代码逻辑是否正确（30分）
4. 代码风格和规范性（15分）
5. 是否有优化空间（15分）

你必须以JSON格式返回结果，不要包含任何其他文字：
{"score": 分数(0-100的整数), "comment": "详细的评语，指出优点和不足"}`;

    const prompt = `题目：${question.question}\n\n题目给出的代码框架：\n${question.code || '无'}\n\n参考答案：\n${question.answer || '无'}\n\n学生提交的代码：\n${userCode}\n\n请评分并返回JSON格式结果。`;
    
    const response = await fetch(apiUrl, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            model: 'qwen-turbo',
            messages: [
                { role: 'system', content: systemPrompt },
                { role: 'user', content: prompt }
            ],
            max_tokens: 1000,
            temperature: 0.3
        })
    });
    
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.message || 'API请求失败');
    }
    
    const data = await response.json();
    let content = '';
    if (data.choices && data.choices[0] && data.choices[0].message) {
        content = data.choices[0].message.content;
    } else if (data.output && data.output.choices && data.output.choices[0]) {
        content = data.output.choices[0].message.content;
    } else {
        content = JSON.stringify(data);
    }
    
    // 尝试解析JSON
    try {
        // 去除可能的markdown代码块标记
        const jsonStr = content.replace(/```json\n?/g, '').replace(/```\n?/g, '').trim();
        const result = JSON.parse(jsonStr);
        return {
            score: Math.max(0, Math.min(100, parseInt(result.score) || 0)),
            comment: result.comment || '无评语'
        };
    } catch (e) {
        // 如果解析失败，尝试从文本中提取分数
        const scoreMatch = content.match(/(\d+)/);
        const score = scoreMatch ? Math.max(0, Math.min(100, parseInt(scoreMatch[1]))) : 50;
        return {
            score: score,
            comment: content.substring(0, 500) || '无法解析评分结果'
        };
    }
}

// ===== Markdown渲染 =====
function renderMarkdown(text) {
    if (!text) return '';
    
    // 先提取代码块，避免内部内容被转义
    const codeBlocks = [];
    let processed = text.replace(/```(\w+)?\n([\s\S]*?)```/g, (match, lang, code) => {
        const id = `__CODE_BLOCK_${codeBlocks.length}__`;
        const highlighted = highlightPythonCode(code.trim());
        codeBlocks.push(`<pre class="code-block"><code>${highlighted}</code></pre>`);
        return id;
    });
    
    // 提取行内代码
    const inlineCodes = [];
    processed = processed.replace(/`([^`]+)`/g, (match, code) => {
        const id = `__INLINE_CODE_${inlineCodes.length}__`;
        inlineCodes.push(`<code>${escapeHtml(code)}</code>`);
        return id;
    });
    
    // HTML转义
    let html = escapeHtml(processed);
    
    // 标题（按层级降序处理，避免###被##覆盖）
    html = html.replace(/^#### (.*$)/gim, '<h4>$1</h4>');
    html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
    html = html.replace(/^## (.*$)/gim, '<h2>$1</h2>');
    html = html.replace(/^# (.*$)/gim, '<h1>$1</h1>');
    
    // 粗体
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // 斜体
    html = html.replace(/\*(.*?)\*/g, '<em>$1</em>');
    
    // 无序列表
    html = html.replace(/^\s*[-*+] (.*$)/gim, '<li>$1</li>');
    html = html.replace(/(<li>.*<\/li>\n?)+/g, '<ul>$&</ul>');
    html = html.replace(/<\/ul>\s*<ul>/g, '');
    
    // 有序列表
    html = html.replace(/^\s*\d+\.\s+(.*$)/gim, '<li>$1</li>');
    
    // 引用（转义后的>）
    html = html.replace(/^&gt; (.*$)/gim, '<blockquote>$1</blockquote>');
    
    // 分隔线
    html = html.replace(/^---$/gim, '<hr>');
    
    // 表格
    html = html.replace(/((?:^\|.*\|[\r\n]+)+)/gm, (match) => {
        const rows = match.trim().split(/\n/);
        if (rows.length < 2) return match;
        let tableHtml = '<table><thead><tr>';
        // 表头
        const headers = rows[0].split('|').map(h => h.trim()).filter(h => h !== '');
        headers.forEach(h => {
            tableHtml += `<th>${h}</th>`;
        });
        tableHtml += '</tr></thead><tbody>';
        // 数据行（跳过分隔行 |---|---|）
        for (let i = 2; i < rows.length; i++) {
            const cells = rows[i].split('|').map(c => c.trim()).filter(c => c !== '');
            if (cells.length === 0) continue;
            tableHtml += '<tr>';
            cells.forEach(c => {
                tableHtml += `<td>${c}</td>`;
            });
            tableHtml += '</tr>';
        }
        tableHtml += '</tbody></table>';
        return tableHtml;
    });
    
    // 段落
    html = html.replace(/\n\n/g, '</p><p>');
    html = '<p>' + html + '</p>';
    
    // 清理空段落
    html = html.replace(/<p><\/p>/g, '');
    html = html.replace(/<p>(<(?:h[1-6]|ul|ol|pre|blockquote|hr)[^>]*>)/g, '$1');
    html = html.replace(/(<\/(?:h[1-6]|ul|ol|pre|blockquote|hr)>)<\/p>/g, '$1');
    
    // 还原代码块
    codeBlocks.forEach((block, i) => {
        html = html.replace(`__CODE_BLOCK_${i}__`, block);
    });
    
    // 还原行内代码
    inlineCodes.forEach((code, i) => {
        html = html.replace(`__INLINE_CODE_${i}__`, code);
    });
    
    return html;
}

// 打字机效果专用的简化渲染（不处理标题等需要完整上下文的元素）
function renderMarkdownTyping(text) {
    if (!text) return '';
    
    // 提取代码块
    const codeBlocks = [];
    let processed = text.replace(/```(\w+)?\n([\s\S]*?)```/g, (match, lang, code) => {
        const id = `__CODE_BLOCK_${codeBlocks.length}__`;
        const highlighted = highlightPythonCode(code.trim());
        codeBlocks.push(`<pre class="code-block"><code>${highlighted}</code></pre>`);
        return id;
    });
    
    // 提取行内代码
    const inlineCodes = [];
    processed = processed.replace(/`([^`]+)`/g, (match, code) => {
        const id = `__INLINE_CODE_${inlineCodes.length}__`;
        inlineCodes.push(`<code>${escapeHtml(code)}</code>`);
        return id;
    });
    
    let html = escapeHtml(processed);
    
    // 打字机效果中只处理安全的格式（不处理标题，避免###显示问题）
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/\*(.*?)\*/g, '<em>$1</em>');
    html = html.replace(/^&gt; (.*$)/gim, '<blockquote>$1</blockquote>');
    html = html.replace(/^---$/gim, '<hr>');
    
    // 段落
    html = html.replace(/\n\n/g, '</p><p>');
    html = '<p>' + html + '</p>';
    html = html.replace(/<p><\/p>/g, '');
    
    // 还原代码块和行内代码
    codeBlocks.forEach((block, i) => {
        html = html.replace(`__CODE_BLOCK_${i}__`, block);
    });
    inlineCodes.forEach((code, i) => {
        html = html.replace(`__INLINE_CODE_${i}__`, code);
    });
    
    return html;
}

// ===== 打字机效果 =====
function typeMessage(content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message ai';
    
    const mdContent = document.createElement('div');
    mdContent.className = 'md-content';
    messageDiv.appendChild(mdContent);
    
    document.getElementById('aiMessages').appendChild(messageDiv);
    scrollAIMessagesToBottom();
    
    // 保存完整内容
    const fullContent = content;
    let currentIndex = 0;
    
    // 使用requestAnimationFrame实现平滑打字效果
    function typeNextChar() {
        if (currentIndex < fullContent.length) {
            // 每次渲染一小段，提高性能
            const chunk = fullContent.slice(0, currentIndex + 3);
            mdContent.innerHTML = renderMarkdownTyping(chunk);
            currentIndex += 3;
            scrollAIMessagesToBottom();
            requestAnimationFrame(typeNextChar);
        } else {
            // 打字完成，渲染完整内容
            mdContent.innerHTML = renderMarkdown(fullContent);
            scrollAIMessagesToBottom();
            
            // 保存消息
            addMessageToSession('ai', fullContent);
            isWaitingForAI = false;
            document.getElementById('aiSendBtn').disabled = false;
        }
    }
    
    requestAnimationFrame(typeNextChar);
}

function addMessage(role, content) {
    const message = { role, content, timestamp: Date.now() };
    currentMessages.push(message);
    
    const session = chatSessions.find(s => s.id === currentSessionId);
    if (session) {
        session.messages = currentMessages;
        saveSessions();
    }
    
    if (role !== 'ai') {
        renderMessages();
    }
}

function addMessageToSession(role, content) {
    const message = { role, content, timestamp: Date.now() };
    currentMessages.push(message);
    
    const session = chatSessions.find(s => s.id === currentSessionId);
    if (session) {
        session.messages = currentMessages;
        saveSessions();
    }
}

function renderMessages() {
    const container = document.getElementById('aiMessages');
    container.innerHTML = '';
    
    if (currentMessages.length === 0) {
        container.innerHTML = '<div class="message system">AI助手已就绪，随时为你解答问题<br><br>提示：点击右上角设置按钮配置API Key</div>';
        return;
    }
    
    let lastDate = null;
    
    currentMessages.forEach(msg => {
        const date = new Date(msg.timestamp).toLocaleDateString();
        if (date !== lastDate) {
            const timeDiv = document.createElement('div');
            timeDiv.className = 'chat-timestamp';
            timeDiv.textContent = date;
            container.appendChild(timeDiv);
            lastDate = date;
        }
        
        const div = document.createElement('div');
        div.className = `message ${msg.role}`;
        
        if (msg.role === 'ai') {
            const mdContent = document.createElement('div');
            mdContent.className = 'md-content';
            mdContent.innerHTML = renderMarkdown(msg.content);
            div.appendChild(mdContent);
        } else {
            div.textContent = msg.content;
        }
        
        container.appendChild(div);
    });

    scrollAIMessagesToBottom();
}

function showLoadingSpinner() {
    const container = document.getElementById('aiMessages');
    const spinner = document.createElement('div');
    spinner.className = 'ai-loading-spinner';
    spinner.id = 'aiLoadingSpinner';
    spinner.innerHTML = '<div class="spinner"></div>';
    container.appendChild(spinner);
    scrollAIMessagesToBottom();
}

function hideLoadingSpinner() {
    const spinner = document.getElementById('aiLoadingSpinner');
    if (spinner) spinner.remove();
}

function newChat() {
    createNewSession();
    updateAIContext('准备就绪');
}

// ===== 对话历史管理 =====
function toggleChatHistory() {
    const overlay = document.getElementById('chatHistoryOverlay');
    const panel = document.getElementById('chatHistoryPanel');
    
    const isShowing = panel.classList.contains('show');
    if (isShowing) {
        overlay.classList.remove('show');
        panel.classList.remove('show');
    } else {
        renderChatHistory();
        overlay.classList.add('show');
        panel.classList.add('show');
    }
}

function renderChatHistory() {
    const list = document.getElementById('chatHistoryList');
    list.innerHTML = '';
    
    if (chatSessions.length === 0) {
        list.innerHTML = '<div style="text-align:center;color:var(--text-muted);padding:20px;">暂无对话记录</div>';
        return;
    }
    
    chatSessions.forEach(session => {
        const item = document.createElement('div');
        item.className = `chat-history-item ${session.id === currentSessionId ? 'active' : ''}`;
        item.onclick = () => selectSession(session.id);
        
        const time = new Date(session.timestamp).toLocaleString('zh-CN', {
            month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit'
        });
        
        item.innerHTML = `
            <button class="chat-history-rename" onclick="event.stopPropagation(); renameSession('${session.id}')" title="重命名">✏️</button>
            <button class="chat-history-delete" onclick="event.stopPropagation(); deleteChatSession('${session.id}')" title="删除">X</button>
            <div class="chat-history-item-title">${escapeHtml(session.title)}</div>
            <div class="chat-history-item-preview">${escapeHtml(session.preview || '无消息')}</div>
            <div class="chat-history-item-time">${time}</div>
        `;
        
        list.appendChild(item);
    });
}

function selectSession(sessionId) {
    loadSession(sessionId);
    renderMessages();
    renderChatHistory();
    toggleChatHistory();
}

function deleteChatSession(sessionId) {
    const btn = event.target;
    
    if (!btn.classList.contains('confirming')) {
        btn.classList.add('confirming');
        btn.textContent = '确认?';
        btn.title = '再次点击确认删除';
        
        setTimeout(() => {
            btn.classList.remove('confirming');
            btn.textContent = 'X';
            btn.title = '删除';
        }, 3000);
        return;
    }
    
    // 执行删除
    chatSessions = chatSessions.filter(s => s.id !== sessionId);
    
    if (currentSessionId === sessionId) {
        if (chatSessions.length > 0) {
            loadSession(chatSessions[0].id);
        } else {
            createNewSession();
        }
    }
    
    saveSessions();
    renderChatHistory();
    renderMessages();
}

function renameSession(sessionId) {
    const session = chatSessions.find(s => s.id === sessionId);
    if (!session) return;
    
    const titleEl = event.target.closest('.chat-history-item').querySelector('.chat-history-item-title');
    titleEl.contentEditable = true;
    titleEl.focus();
    
    // 选中全部文本
    const range = document.createRange();
    range.selectNodeContents(titleEl);
    const sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
    
    function saveRename() {
        titleEl.contentEditable = false;
        const newTitle = titleEl.textContent.trim();
        if (newTitle && newTitle !== session.title) {
            session.title = newTitle;
            saveSessions();
            renderChatHistory();
        }
    }
    
    titleEl.addEventListener('blur', saveRename, { once: true });
    titleEl.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            e.preventDefault();
            titleEl.blur();
        }
    });
}

function clearAllChatSessions() {
    if (!confirm('确定要删除所有对话记录吗？此操作不可恢复。')) {
        return;
    }
    
    chatSessions = [];
    currentSessionId = null;
    currentMessages = [];
    saveSessions();
    createNewSession();
    renderChatHistory();
    renderMessages();
}

// ===== API Key配置 =====
function toggleApiKeyPopover() {
    document.getElementById('apiKeyPopover').classList.toggle('show');
}

function saveApiKey() {
    const key = document.getElementById('apiKeyInput').value.trim();
    if (key) {
        apiKey = key;
        localStorage.setItem('dashscope_api_key', key);
        document.getElementById('apiKeyPopover').classList.remove('show');
        alert('API Key已保存');
    }
}

// 页面加载时检查API Key
function checkApiKey() {
    const savedKey = localStorage.getItem('dashscope_api_key');
    if (savedKey) {
        apiKey = savedKey;
        const input = document.getElementById('apiKeyInput');
        if (input) input.value = savedKey;
    }
}
