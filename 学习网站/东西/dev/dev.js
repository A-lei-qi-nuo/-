// ===== 开发者管理工具 - 主逻辑 =====

// 工作数据（从主项目data.js加载后深拷贝）
let devLearningModules = [];
let devExamPapers = [];
let devAIConfig = {};
let hasUnsavedChanges = false;

// 当前编辑状态
let editingModuleIndex = -1;
let editingExamIndex = -1;
let editingQuestionPaperIndex = -1;
let editingQuestionIndex = -1;

// 版本管理
const VERSIONS_DIR = 'versions';
const PRESETS_DIR = 'presets';

// ===== 初始化 =====
document.addEventListener('DOMContentLoaded', () => {
    loadDataFromSource();
    initAIConfigDefaults();
    renderModulesList();
    renderExamsList();
    loadAIConfig();
    loadVersions();
});

// ===== 数据加载 =====
function loadDataFromSource() {
    // data.js 已经通过 script 标签加载，包含 learningModules 和 examPapers
    devLearningModules = deepClone(learningModules || []);
    devExamPapers = deepClone(examPapers || []);
}

function initAIConfigDefaults() {
    const defaultSystemPrompt = `你是Python四级考试学习助手。当前学习场景：\${currentContext || '一般学习'}。

你的职责：
1. 解答Python编程问题，特别是与Python四级考试相关的内容
2. 解释算法概念（枚举、递归、分治、模拟、排序等）
3. 帮助理解题目，给出解题思路
4. 提供代码示例和调试建议

请用中文回答，回答要清晰、有条理。对于代码问题，请提供完整的代码示例。`;

    const defaultGradingPrompt = `你是Python四级考试的编程题阅卷老师。请严格、公正地评判学生提交的代码。

评分规则：
1. 满分100分
2. 代码是否能正确运行并解决问题（40分）
3. 代码逻辑是否正确（30分）
4. 代码风格和规范性（15分）
5. 是否有优化空间（15分）

你必须以JSON格式返回结果，不要包含任何其他文字：
{"score": 分数(0-100的整数), "comment": "详细的评语，指出优点和不足"}`;

    devAIConfig = {
        systemPrompt: defaultSystemPrompt,
        gradingPrompt: defaultGradingPrompt,
        model: 'qwen-turbo',
        temperature: 0.7,
        maxTokens: 1500,
        gradingMaxTokens: 1000
    };
}

// ===== 工具函数 =====
function deepClone(obj) {
    return JSON.parse(JSON.stringify(obj));
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function toggleDevSidebar() {
    const sidebar = document.getElementById('devSidebar');
    const btn = document.getElementById('sidebarToggleBtn');
    sidebar.classList.toggle('collapsed');
    const isCollapsed = sidebar.classList.contains('collapsed');
    btn.innerHTML = isCollapsed ? '→' : '←';
    btn.title = isCollapsed ? '展开目录' : '收起目录';
    localStorage.setItem('dev_sidebar_collapsed', isCollapsed ? 'true' : 'false');
}

// 恢复目录状态
document.addEventListener('DOMContentLoaded', () => {
    const saved = localStorage.getItem('dev_sidebar_collapsed');
    if (saved === 'true') {
        const sidebar = document.getElementById('devSidebar');
        const btn = document.getElementById('sidebarToggleBtn');
        if (sidebar && btn) {
            sidebar.classList.add('collapsed');
            btn.innerHTML = '→';
            btn.title = '展开目录';
        }
    }
});

function generateId() {
    return Date.now().toString(36) + Math.random().toString(36).substr(2, 5);
}

function formatDate(date = new Date()) {
    const pad = (n) => String(n).padStart(2, '0');
    return `${date.getFullYear()}-${pad(date.getMonth()+1)}-${pad(date.getDate())}_${pad(date.getHours())}-${pad(date.getMinutes())}-${pad(date.getSeconds())}`;
}

function markUnsaved() {
    hasUnsavedChanges = true;
    document.getElementById('unsavedIndicator').style.display = 'inline';
}

function clearUnsaved() {
    hasUnsavedChanges = false;
    document.getElementById('unsavedIndicator').style.display = 'none';
}

// ===== Toast =====
function showToast(message, type = 'success') {
    const container = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    container.appendChild(toast);
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(100%)';
        setTimeout(() => toast.remove(), 300);
    }, 2500);
}

// ===== 面板切换 =====
function switchPanel(panelName) {
    document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
    
    const panel = document.getElementById(`panel-${panelName}`);
    const nav = document.querySelector(`.nav-item[data-panel="${panelName}"]`);
    if (panel) panel.classList.add('active');
    if (nav) nav.classList.add('active');
}

// ===== 模态框 =====
function openModal(title, contentHtml, confirmCallback) {
    document.getElementById('modalTitle').textContent = title;
    document.getElementById('modalBody').innerHTML = contentHtml;
    document.getElementById('modalConfirmBtn').onclick = confirmCallback;
    document.getElementById('editorModal').classList.add('show');
}

function closeModal() {
    document.getElementById('editorModal').classList.remove('show');
}

// ===== 知识点模块管理 =====
function renderModulesList() {
    const container = document.getElementById('modulesList');
    if (!devLearningModules.length) {
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">📭</div>
                <div>暂无知识点模块</div>
                <div class="text-small text-muted mt-2">点击右上角"新建模块"按钮创建</div>
            </div>
        `;
        return;
    }
    
    container.innerHTML = devLearningModules.map((module, index) => `
        <div class="list-item" onclick="openModuleEditor(${index})">
            <div class="list-item-info">
                <span class="list-item-title">${index + 1}. ${escapeHtml(module.title)}</span>
                <span class="list-item-desc">${escapeHtml(module.description || '')} · ${module.content?.length || 0} 个内容块 · ${module.quiz?.length || 0} 道习题</span>
            </div>
            <div class="list-item-actions">
                <button class="btn btn-sm" onclick="event.stopPropagation(); openModuleEditor(${index})">编辑</button>
                <button class="btn btn-sm btn-danger" onclick="event.stopPropagation(); deleteModule(${index})">删除</button>
            </div>
        </div>
    `).join('');
}

function openModuleEditor(index = -1) {
    editingModuleIndex = index;
    const isNew = index === -1;
    const module = isNew ? {
        id: Date.now(),
        title: '',
        description: '',
        content: [],
        quiz: []
    } : deepClone(devLearningModules[index]);
    
    const contentBlocksHtml = module.content.map((block, bIndex) => `
        <div class="content-block" data-index="${bIndex}">
            <div class="content-block-header">
                <span class="content-block-type">${block.type === 'text' ? '📝 文字' : '💻 代码'}</span>
                <div class="content-block-actions">
                    <button class="btn btn-sm" onclick="moveContentBlock(${bIndex}, -1)">↑</button>
                    <button class="btn btn-sm" onclick="moveContentBlock(${bIndex}, 1)">↓</button>
                    <button class="btn btn-sm btn-danger" onclick="removeContentBlock(${bIndex})">删除</button>
                </div>
            </div>
            ${block.type === 'text' 
                ? `<textarea class="form-textarea" id="block-text-${bIndex}" rows="4">${escapeHtml(block.text || '')}</textarea>`
                : `<input type="text" class="form-input mb-2" id="block-title-${bIndex}" placeholder="代码标题" value="${escapeHtml(block.title || '')}">
                   <textarea class="form-textarea code-editor" id="block-code-${bIndex}" rows="6">${escapeHtml(block.code || '')}</textarea>`
            }
        </div>
    `).join('');
    
    const quizHtml = module.quiz.map((q, qIndex) => {
        const typeLabel = { choice: '单选', fill: '填空', judge: '判断', code: '代码补全' }[q.type] || q.type;
        return `
        <div class="question-editor" data-index="${qIndex}">
            <div class="flex justify-between items-center mb-2">
                <span class="badge badge-blue">${typeLabel}</span>
                <div class="flex gap-2">
                    <button class="btn btn-sm" onclick="editModuleQuiz(${qIndex})">编辑</button>
                    <button class="btn btn-sm btn-danger" onclick="removeModuleQuiz(${qIndex})">删除</button>
                </div>
            </div>
            <div class="text-muted text-small">${escapeHtml(q.question?.substring(0, 60) || '')}${(q.question?.length > 60) ? '...' : ''}</div>
        </div>
        `;
    }).join('');
    
    const html = `
        <div class="form-group">
            <label class="form-label">模块标题</label>
            <input type="text" class="form-input" id="editModuleTitle" value="${escapeHtml(module.title)}">
        </div>
        <div class="form-group">
            <label class="form-label">模块描述</label>
            <input type="text" class="form-input" id="editModuleDesc" value="${escapeHtml(module.description || '')}">
        </div>
        
        <div class="divider"></div>
        
        <div class="card-header mb-3">
            <span class="card-title">内容块 (${module.content.length})</span>
            <div class="flex gap-2">
                <button class="btn btn-sm" onclick="addContentBlock('text')">+ 文字</button>
                <button class="btn btn-sm" onclick="addContentBlock('code')">+ 代码</button>
            </div>
        </div>
        <div class="content-blocks" id="moduleContentBlocks">
            ${contentBlocksHtml || '<div class="text-muted text-small" style="padding:10px 0;">暂无内容块</div>'}
        </div>
        
        <div class="divider"></div>
        
        <div class="card-header mb-3">
            <span class="card-title">章节练习 (${module.quiz.length})</span>
            <button class="btn btn-sm" onclick="openModuleQuizEditor()">+ 添加习题</button>
        </div>
        <div id="moduleQuizList">
            ${quizHtml || '<div class="text-muted text-small" style="padding:10px 0;">暂无习题</div>'}
        </div>
    `;
    
    openModal(isNew ? '新建模块' : `编辑模块：${module.title}`, html, () => saveModule(module));
}

function addContentBlock(type) {
    const container = document.getElementById('moduleContentBlocks');
    const emptyMsg = container.querySelector('.text-muted');
    if (emptyMsg) emptyMsg.remove();
    
    const bIndex = container.children.length;
    const blockHtml = `
        <div class="content-block" data-index="${bIndex}">
            <div class="content-block-header">
                <span class="content-block-type">${type === 'text' ? '📝 文字' : '💻 代码'}</span>
                <div class="content-block-actions">
                    <button class="btn btn-sm" onclick="moveContentBlock(${bIndex}, -1)">↑</button>
                    <button class="btn btn-sm" onclick="moveContentBlock(${bIndex}, 1)">↓</button>
                    <button class="btn btn-sm btn-danger" onclick="removeContentBlock(${bIndex})">删除</button>
                </div>
            </div>
            ${type === 'text' 
                ? `<textarea class="form-textarea" id="block-text-${bIndex}" rows="4" placeholder="输入知识点文字内容..."></textarea>`
                : `<input type="text" class="form-input mb-2" id="block-title-${bIndex}" placeholder="代码标题">
                   <textarea class="form-textarea code-editor" id="block-code-${bIndex}" rows="6" placeholder="输入Python代码..."></textarea>`
            }
        </div>
    `;
    container.insertAdjacentHTML('beforeend', blockHtml);
}

function removeContentBlock(index) {
    const container = document.getElementById('moduleContentBlocks');
    const block = container.querySelector(`[data-index="${index}"]`);
    if (block) block.remove();
    // 重新索引
    Array.from(container.children).forEach((child, i) => {
        child.dataset.index = i;
        const header = child.querySelector('.content-block-header');
        if (header) {
            header.querySelectorAll('button').forEach(btn => {
                if (btn.textContent === '↑') btn.setAttribute('onclick', `moveContentBlock(${i}, -1)`);
                if (btn.textContent === '↓') btn.setAttribute('onclick', `moveContentBlock(${i}, 1)`);
                if (btn.textContent === '删除') btn.setAttribute('onclick', `removeContentBlock(${i})`);
            });
        }
        const textArea = child.querySelector('[id^="block-text-"]');
        const titleInput = child.querySelector('[id^="block-title-"]');
        const codeArea = child.querySelector('[id^="block-code-"]');
        if (textArea) textArea.id = `block-text-${i}`;
        if (titleInput) titleInput.id = `block-title-${i}`;
        if (codeArea) codeArea.id = `block-code-${i}`;
    });
}

function moveContentBlock(index, direction) {
    const container = document.getElementById('moduleContentBlocks');
    const blocks = Array.from(container.children);
    const currentIndex = blocks.findIndex(b => parseInt(b.dataset.index) === index);
    const newIndex = currentIndex + direction;
    if (newIndex < 0 || newIndex >= blocks.length) return;
    
    const block = blocks[currentIndex];
    const target = blocks[newIndex];
    if (direction === -1) {
        container.insertBefore(block, target);
    } else {
        container.insertBefore(block, target.nextSibling);
    }
    
    // 重新索引所有块
    Array.from(container.children).forEach((child, i) => {
        child.dataset.index = i;
        const header = child.querySelector('.content-block-header');
        if (header) {
            header.querySelectorAll('button').forEach(btn => {
                if (btn.textContent === '↑') btn.setAttribute('onclick', `moveContentBlock(${i}, -1)`);
                if (btn.textContent === '↓') btn.setAttribute('onclick', `moveContentBlock(${i}, 1)`);
                if (btn.textContent === '删除') btn.setAttribute('onclick', `removeContentBlock(${i})`);
            });
        }
        const textArea = child.querySelector('[id^="block-text-"]');
        const titleInput = child.querySelector('[id^="block-title-"]');
        const codeArea = child.querySelector('[id^="block-code-"]');
        if (textArea) textArea.id = `block-text-${i}`;
        if (titleInput) titleInput.id = `block-title-${i}`;
        if (codeArea) codeArea.id = `block-code-${i}`;
    });
}

function saveModule(tempModule) {
    // 收集标题和描述
    const title = document.getElementById('editModuleTitle').value.trim();
    const desc = document.getElementById('editModuleDesc').value.trim();
    if (!title) {
        showToast('模块标题不能为空', 'error');
        return;
    }
    
    tempModule.title = title;
    tempModule.description = desc;
    
    // 收集内容块
    const container = document.getElementById('moduleContentBlocks');
    const blocks = [];
    Array.from(container.children).forEach(child => {
        const typeEl = child.querySelector('.content-block-type');
        if (!typeEl) return;
        const isText = typeEl.textContent.includes('文字');
        const index = child.dataset.index;
        if (isText) {
            const text = document.getElementById(`block-text-${index}`)?.value.trim();
            if (text) blocks.push({ type: 'text', text });
        } else {
            const title = document.getElementById(`block-title-${index}`)?.value.trim();
            const code = document.getElementById(`block-code-${index}`)?.value;
            if (code !== undefined) blocks.push({ type: 'code', title: title || '代码示例', code });
        }
    });
    tempModule.content = blocks;
    
    // 习题已在外部操作中维护
    
    if (editingModuleIndex === -1) {
        devLearningModules.push(tempModule);
    } else {
        devLearningModules[editingModuleIndex] = tempModule;
    }
    
    markUnsaved();
    renderModulesList();
    closeModal();
    showToast(editingModuleIndex === -1 ? '模块创建成功' : '模块保存成功');
}

function deleteModule(index) {
    if (!confirm(`确定要删除模块「${devLearningModules[index].title}」吗？此操作不可恢复。`)) return;
    devLearningModules.splice(index, 1);
    markUnsaved();
    renderModulesList();
    showToast('模块已删除');
}

// ===== 模块习题管理 =====
let tempModuleQuiz = [];

function openModuleQuizEditor(qIndex = -1) {
    const isNew = qIndex === -1;
    const quiz = isNew ? { id: Date.now(), type: 'choice', question: '', options: ['', '', '', ''], answer: 0, explanation: '' } 
                       : deepClone(tempModuleQuiz[qIndex] || devLearningModules[editingModuleIndex].quiz[qIndex]);
    
    const typeOptions = [
        { value: 'choice', label: '单选题' },
        { value: 'fill', label: '填空题' },
        { value: 'judge', label: '判断题' },
        { value: 'code', label: '代码补全' }
    ];
    
    const html = `
        <div class="form-group">
            <label class="form-label">题型</label>
            <select class="form-select" id="quizType" onchange="onQuizTypeChange()">
                ${typeOptions.map(o => `<option value="${o.value}" ${quiz.type === o.value ? 'selected' : ''}>${o.label}</option>`).join('')}
            </select>
        </div>
        <div class="form-group">
            <label class="form-label">题目内容</label>
            <textarea class="form-textarea" id="quizQuestion" rows="3">${escapeHtml(quiz.question || '')}</textarea>
        </div>
        <div id="quizOptionsArea">
            ${renderQuizOptionsByType(quiz)}
        </div>
        <div class="form-group">
            <label class="form-label">解析</label>
            <textarea class="form-textarea" id="quizExplanation" rows="3">${escapeHtml(quiz.explanation || '')}</textarea>
        </div>
    `;
    
    openModal(isNew ? '添加习题' : '编辑习题', html, () => saveModuleQuiz(qIndex, quiz));
}

function renderQuizOptionsByType(quiz) {
    if (quiz.type === 'choice') {
        return `
            <div class="form-group">
                <label class="form-label">选项</label>
                <div class="options-list">
                    ${(quiz.options || ['', '', '', '']).map((opt, i) => `
                        <div class="option-row">
                            <span class="option-label">${String.fromCharCode(65 + i)}</span>
                            <input type="text" class="form-input" id="opt-${i}" value="${escapeHtml(opt)}">
                            <input type="radio" name="quizAnswer" value="${i}" ${quiz.answer === i ? 'checked' : ''}>
                        </div>
                    `).join('')}
                </div>
            </div>
            <div class="form-group">
                <label class="form-label">正确答案</label>
                <select class="form-select" id="quizAnswerSelect">
                    ${(quiz.options || ['', '', '', '']).map((_, i) => `<option value="${i}" ${quiz.answer === i ? 'selected' : ''}>${String.fromCharCode(65 + i)}</option>`).join('')}
                </select>
            </div>
        `;
    } else if (quiz.type === 'judge') {
        return `
            <div class="form-group">
                <label class="form-label">正确答案</label>
                <select class="form-select" id="quizAnswerSelect">
                    <option value="true" ${quiz.answer === true ? 'selected' : ''}>正确</option>
                    <option value="false" ${quiz.answer === false ? 'selected' : ''}>错误</option>
                </select>
            </div>
        `;
    } else if (quiz.type === 'fill') {
        return `
            <div class="form-group">
                <label class="form-label">正确答案</label>
                <input type="text" class="form-input" id="quizAnswerInput" value="${escapeHtml(quiz.answer || '')}">
            </div>
        `;
    } else if (quiz.type === 'code') {
        return `
            <div class="form-group">
                <label class="form-label">代码框架</label>
                <textarea class="form-textarea code-editor" id="quizCodeFrame" rows="4">${escapeHtml(quiz.code || '')}</textarea>
            </div>
            <div class="form-group">
                <label class="form-label">正确答案</label>
                <textarea class="form-textarea code-editor" id="quizAnswerInput" rows="4">${escapeHtml(quiz.answer || '')}</textarea>
            </div>
        `;
    }
    return '';
}

function onQuizTypeChange() {
    const type = document.getElementById('quizType').value;
    const quiz = { type, question: '', options: ['', '', '', ''], answer: type === 'judge' ? true : 0, explanation: '' };
    document.getElementById('quizOptionsArea').innerHTML = renderQuizOptionsByType(quiz);
}

function saveModuleQuiz(qIndex, quiz) {
    const type = document.getElementById('quizType').value;
    const question = document.getElementById('quizQuestion').value.trim();
    if (!question) {
        showToast('题目内容不能为空', 'error');
        return;
    }
    
    quiz.type = type;
    quiz.question = question;
    quiz.explanation = document.getElementById('quizExplanation').value.trim();
    
    if (type === 'choice') {
        quiz.options = [0, 1, 2, 3].map(i => document.getElementById(`opt-${i}`)?.value.trim() || '');
        quiz.answer = parseInt(document.getElementById('quizAnswerSelect').value);
    } else if (type === 'judge') {
        quiz.answer = document.getElementById('quizAnswerSelect').value === 'true';
    } else if (type === 'fill') {
        quiz.answer = document.getElementById('quizAnswerInput').value.trim();
    } else if (type === 'code') {
        quiz.code = document.getElementById('quizCodeFrame')?.value || '';
        quiz.answer = document.getElementById('quizAnswerInput')?.value.trim() || '';
    }
    
    if (!devLearningModules[editingModuleIndex].quiz) {
        devLearningModules[editingModuleIndex].quiz = [];
    }
    
    if (qIndex === -1) {
        devLearningModules[editingModuleIndex].quiz.push(quiz);
    } else {
        devLearningModules[editingModuleIndex].quiz[qIndex] = quiz;
    }
    
    markUnsaved();
    // 刷新模态框中的习题列表
    const quizHtml = devLearningModules[editingModuleIndex].quiz.map((q, qi) => {
        const typeLabel = { choice: '单选', fill: '填空', judge: '判断', code: '代码补全' }[q.type] || q.type;
        return `
        <div class="question-editor" data-index="${qi}">
            <div class="flex justify-between items-center mb-2">
                <span class="badge badge-blue">${typeLabel}</span>
                <div class="flex gap-2">
                    <button class="btn btn-sm" onclick="editModuleQuiz(${qi})">编辑</button>
                    <button class="btn btn-sm btn-danger" onclick="removeModuleQuiz(${qi})">删除</button>
                </div>
            </div>
            <div class="text-muted text-small">${escapeHtml(q.question?.substring(0, 60) || '')}${(q.question?.length > 60) ? '...' : ''}</div>
        </div>
        `;
    }).join('');
    document.getElementById('moduleQuizList').innerHTML = quizHtml || '<div class="text-muted text-small" style="padding:10px 0;">暂无习题</div>';
    
    closeModal();
    showToast(qIndex === -1 ? '习题添加成功' : '习题保存成功');
}

function editModuleQuiz(qIndex) {
    openModuleQuizEditor(qIndex);
}

function removeModuleQuiz(qIndex) {
    if (!confirm('确定删除这道习题吗？')) return;
    devLearningModules[editingModuleIndex].quiz.splice(qIndex, 1);
    markUnsaved();
    // 刷新显示
    const quizHtml = devLearningModules[editingModuleIndex].quiz.map((q, qi) => {
        const typeLabel = { choice: '单选', fill: '填空', judge: '判断', code: '代码补全' }[q.type] || q.type;
        return `
        <div class="question-editor" data-index="${qi}">
            <div class="flex justify-between items-center mb-2">
                <span class="badge badge-blue">${typeLabel}</span>
                <div class="flex gap-2">
                    <button class="btn btn-sm" onclick="editModuleQuiz(${qi})">编辑</button>
                    <button class="btn btn-sm btn-danger" onclick="removeModuleQuiz(${qi})">删除</button>
                </div>
            </div>
            <div class="text-muted text-small">${escapeHtml(q.question?.substring(0, 60) || '')}${(q.question?.length > 60) ? '...' : ''}</div>
        </div>
        `;
    }).join('');
    document.getElementById('moduleQuizList').innerHTML = quizHtml || '<div class="text-muted text-small" style="padding:10px 0;">暂无习题</div>';
    showToast('习题已删除');
}

// ===== 真题管理 =====
function renderExamsList() {
    const container = document.getElementById('examsList');
    if (!devExamPapers.length) {
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">📭</div>
                <div>暂无真题试卷</div>
                <div class="text-small text-muted mt-2">点击右上角"新建试卷"按钮创建</div>
            </div>
        `;
        return;
    }
    
    container.innerHTML = devExamPapers.map((paper, index) => `
        <div class="list-item" onclick="openExamEditor(${index})">
            <div class="list-item-info">
                <span class="list-item-title">${escapeHtml(paper.title)}</span>
                <span class="list-item-desc">${paper.year}年 · 选择题 ${paper.questions?.length || 0} 道 · 判断题 ${paper.judgeQuestions?.length || 0} 道 · 编程题 ${paper.programmingQuestions?.length || 0} 道</span>
            </div>
            <div class="list-item-actions">
                <button class="btn btn-sm" onclick="event.stopPropagation(); openExamEditor(${index})">编辑</button>
                <button class="btn btn-sm btn-danger" onclick="event.stopPropagation(); deleteExam(${index})">删除</button>
            </div>
        </div>
    `).join('');
}

function openExamEditor(index = -1) {
    editingExamIndex = index;
    const isNew = index === -1;
    const paper = isNew ? {
        id: Date.now(),
        year: new Date().getFullYear(),
        title: '',
        duration: 90,
        totalQuestions: 0,
        questions: [],
        judgeQuestions: [],
        programmingQuestions: []
    } : deepClone(devExamPapers[index]);
    
    const html = `
        <div class="form-row">
            <div class="form-group">
                <label class="form-label">年份</label>
                <input type="number" class="form-input" id="examYear" value="${paper.year}">
            </div>
            <div class="form-group">
                <label class="form-label">考试时长（分钟）</label>
                <input type="number" class="form-input" id="examDuration" value="${paper.duration}">
            </div>
        </div>
        <div class="form-group">
            <label class="form-label">试卷标题</label>
            <input type="text" class="form-input" id="examTitle" value="${escapeHtml(paper.title)}">
        </div>
        
        <div class="divider"></div>
        
        <div class="card-header mb-3">
            <span class="card-title">选择题 (${paper.questions?.length || 0})</span>
            <button class="btn btn-sm" onclick="openExamQuestionEditor('choice')">+ 添加</button>
        </div>
        <div class="item-list" id="examChoiceList">
            ${(paper.questions || []).map((q, i) => renderExamQuestionPreview(q, i, 'choice')).join('') || '<div class="text-muted text-small">暂无选择题</div>'}
        </div>
        
        <div class="divider"></div>
        
        <div class="card-header mb-3">
            <span class="card-title">判断题 (${paper.judgeQuestions?.length || 0})</span>
            <button class="btn btn-sm" onclick="openExamQuestionEditor('judge')">+ 添加</button>
        </div>
        <div class="item-list" id="examJudgeList">
            ${(paper.judgeQuestions || []).map((q, i) => renderExamQuestionPreview(q, i, 'judge')).join('') || '<div class="text-muted text-small">暂无判断题</div>'}
        </div>
        
        <div class="divider"></div>
        
        <div class="card-header mb-3">
            <span class="card-title">编程题 (${paper.programmingQuestions?.length || 0})</span>
            <button class="btn btn-sm" onclick="openExamQuestionEditor('programming')">+ 添加</button>
        </div>
        <div class="item-list" id="examProgrammingList">
            ${(paper.programmingQuestions || []).map((q, i) => renderExamQuestionPreview(q, i, 'programming')).join('') || '<div class="text-muted text-small">暂无编程题</div>'}
        </div>
    `;
    
    openModal(isNew ? '新建试卷' : `编辑试卷：${paper.title}`, html, () => saveExam(paper));
}

function renderExamQuestionPreview(q, index, type) {
    const typeLabel = { choice: '单选', judge: '判断', programming: '编程' }[type];
    return `
        <div class="list-item">
            <div class="list-item-info">
                <span class="list-item-title">${index + 1}. ${escapeHtml(q.question?.substring(0, 40) || '')}${q.question?.length > 40 ? '...' : ''}</span>
                <span class="list-item-desc">${typeLabel} · ${escapeHtml(q.explanation?.substring(0, 30) || '无解析')}</span>
            </div>
            <div class="list-item-actions">
                <button class="btn btn-sm" onclick="editExamQuestion('${type}', ${index})">编辑</button>
                <button class="btn btn-sm btn-danger" onclick="deleteExamQuestion('${type}', ${index})">删除</button>
            </div>
        </div>
    `;
}

function openExamQuestionEditor(type, qIndex = -1) {
    const paper = editingExamIndex === -1 ? null : devExamPapers[editingExamIndex];
    let q = { id: Date.now(), question: '', explanation: '' };
    
    if (qIndex !== -1 && paper) {
        if (type === 'choice') q = deepClone(paper.questions[qIndex]);
        else if (type === 'judge') q = deepClone(paper.judgeQuestions[qIndex]);
        else if (type === 'programming') q = deepClone(paper.programmingQuestions[qIndex]);
    }
    
    if (type === 'choice') {
        q.options = q.options || ['', '', '', ''];
        q.answer = q.answer !== undefined ? q.answer : 0;
    } else if (type === 'judge') {
        q.answer = q.answer !== undefined ? q.answer : true;
    } else if (type === 'programming') {
        q.code = q.code || '';
        q.answer = q.answer || '';
    }
    
    const html = `
        <div class="form-group">
            <label class="form-label">题目内容</label>
            <textarea class="form-textarea" id="eqQuestion" rows="3">${escapeHtml(q.question)}</textarea>
        </div>
        ${type === 'choice' ? `
        <div class="form-group">
            <label class="form-label">选项</label>
            <div class="options-list">
                ${q.options.map((opt, i) => `
                    <div class="option-row">
                        <span class="option-label">${String.fromCharCode(65 + i)}</span>
                        <input type="text" class="form-input" id="eq-opt-${i}" value="${escapeHtml(opt)}">
                        <input type="radio" name="eqAnswer" value="${i}" ${q.answer === i ? 'checked' : ''}>
                    </div>
                `).join('')}
            </div>
        </div>
        ` : type === 'judge' ? `
        <div class="form-group">
            <label class="form-label">正确答案</label>
            <select class="form-select" id="eqAnswer">
                <option value="true" ${q.answer === true ? 'selected' : ''}>正确</option>
                <option value="false" ${q.answer === false ? 'selected' : ''}>错误</option>
            </select>
        </div>
        ` : `
        <div class="form-group">
            <label class="form-label">代码框架</label>
            <textarea class="form-textarea code-editor" id="eqCode" rows="4">${escapeHtml(q.code)}</textarea>
        </div>
        <div class="form-group">
            <label class="form-label">参考答案</label>
            <textarea class="form-textarea code-editor" id="eqAnswer" rows="4">${escapeHtml(q.answer)}</textarea>
        </div>
        `}
        <div class="form-group">
            <label class="form-label">解析</label>
            <textarea class="form-textarea" id="eqExplanation" rows="3">${escapeHtml(q.explanation || '')}</textarea>
        </div>
    `;
    
    openModal(qIndex === -1 ? '添加题目' : '编辑题目', html, () => saveExamQuestion(type, qIndex, q));
}

function saveExamQuestion(type, qIndex, q) {
    const question = document.getElementById('eqQuestion').value.trim();
    if (!question) {
        showToast('题目内容不能为空', 'error');
        return;
    }
    q.question = question;
    q.explanation = document.getElementById('eqExplanation').value.trim();
    
    if (type === 'choice') {
        q.options = [0, 1, 2, 3].map(i => document.getElementById(`eq-opt-${i}`)?.value.trim() || '');
        const ans = document.querySelector('input[name="eqAnswer"]:checked');
        q.answer = ans ? parseInt(ans.value) : 0;
    } else if (type === 'judge') {
        q.answer = document.getElementById('eqAnswer').value === 'true';
    } else if (type === 'programming') {
        q.code = document.getElementById('eqCode')?.value || '';
        q.answer = document.getElementById('eqAnswer')?.value || '';
    }
    
    const paper = devExamPapers[editingExamIndex];
    if (type === 'choice') {
        if (qIndex === -1) paper.questions.push(q); else paper.questions[qIndex] = q;
    } else if (type === 'judge') {
        if (qIndex === -1) paper.judgeQuestions.push(q); else paper.judgeQuestions[qIndex] = q;
    } else if (type === 'programming') {
        if (qIndex === -1) paper.programmingQuestions.push(q); else paper.programmingQuestions[qIndex] = q;
    }
    
    paper.totalQuestions = (paper.questions?.length || 0) + (paper.judgeQuestions?.length || 0) + (paper.programmingQuestions?.length || 0);
    
    markUnsaved();
    closeModal();
    // 重新打开试卷编辑器以刷新列表
    openExamEditor(editingExamIndex);
    showToast(qIndex === -1 ? '题目添加成功' : '题目保存成功');
}

function editExamQuestion(type, index) {
    openExamQuestionEditor(type, index);
}

function deleteExamQuestion(type, index) {
    if (!confirm('确定删除这道题吗？')) return;
    const paper = devExamPapers[editingExamIndex];
    if (type === 'choice') paper.questions.splice(index, 1);
    else if (type === 'judge') paper.judgeQuestions.splice(index, 1);
    else if (type === 'programming') paper.programmingQuestions.splice(index, 1);
    paper.totalQuestions = (paper.questions?.length || 0) + (paper.judgeQuestions?.length || 0) + (paper.programmingQuestions?.length || 0);
    markUnsaved();
    openExamEditor(editingExamIndex);
    showToast('题目已删除');
}

function saveExam(tempPaper) {
    const year = parseInt(document.getElementById('examYear').value) || new Date().getFullYear();
    const duration = parseInt(document.getElementById('examDuration').value) || 90;
    const title = document.getElementById('examTitle').value.trim();
    
    if (!title) {
        showToast('试卷标题不能为空', 'error');
        return;
    }
    
    tempPaper.year = year;
    tempPaper.duration = duration;
    tempPaper.title = title;
    tempPaper.totalQuestions = (tempPaper.questions?.length || 0) + (tempPaper.judgeQuestions?.length || 0) + (tempPaper.programmingQuestions?.length || 0);
    
    if (editingExamIndex === -1) {
        devExamPapers.push(tempPaper);
    } else {
        devExamPapers[editingExamIndex] = tempPaper;
    }
    
    markUnsaved();
    renderExamsList();
    closeModal();
    showToast(editingExamIndex === -1 ? '试卷创建成功' : '试卷保存成功');
}

function deleteExam(index) {
    if (!confirm(`确定要删除试卷「${devExamPapers[index].title}」吗？此操作不可恢复。`)) return;
    devExamPapers.splice(index, 1);
    markUnsaved();
    renderExamsList();
    showToast('试卷已删除');
}

// ===== AI配置 =====
function loadAIConfig() {
    const saved = localStorage.getItem('dev_ai_config');
    if (saved) {
        try {
            devAIConfig = JSON.parse(saved);
        } catch (e) {}
    }
    document.getElementById('aiSystemPrompt').value = devAIConfig.systemPrompt || '';
    document.getElementById('aiGradingPrompt').value = devAIConfig.gradingPrompt || '';
    document.getElementById('aiModelName').value = devAIConfig.model || 'qwen-turbo';
    document.getElementById('aiTemperature').value = devAIConfig.temperature ?? 0.7;
    document.getElementById('aiMaxTokens').value = devAIConfig.maxTokens ?? 1500;
    document.getElementById('aiGradingMaxTokens').value = devAIConfig.gradingMaxTokens ?? 1000;
}

function saveAIConfig() {
    devAIConfig.systemPrompt = document.getElementById('aiSystemPrompt').value.trim();
    devAIConfig.gradingPrompt = document.getElementById('aiGradingPrompt').value.trim();
    devAIConfig.model = document.getElementById('aiModelName').value.trim();
    devAIConfig.temperature = parseFloat(document.getElementById('aiTemperature').value) || 0.7;
    devAIConfig.maxTokens = parseInt(document.getElementById('aiMaxTokens').value) || 1500;
    devAIConfig.gradingMaxTokens = parseInt(document.getElementById('aiGradingMaxTokens').value) || 1000;
    
    localStorage.setItem('dev_ai_config', JSON.stringify(devAIConfig));
    markUnsaved();
    showToast('AI配置已保存（暂存）');
}

// ===== 版本管理 =====
function loadVersions() {
    // 版本信息存储在localStorage中
    const versions = JSON.parse(localStorage.getItem('dev_versions') || '[]');
    const container = document.getElementById('versionsList');
    
    if (!versions.length) {
        container.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">📂</div>
                <div>暂无保存的版本</div>
                <div class="text-small text-muted mt-2">点击上方"保存为新版本"按钮创建</div>
            </div>
        `;
        return;
    }
    
    container.innerHTML = versions.map((v, i) => `
        <div class="version-item">
            <div class="version-info">
                <span class="version-name">${escapeHtml(v.name)}</span>
                <span class="version-meta">${v.timestamp} · 模块 ${v.moduleCount} 个 · 试卷 ${v.examCount} 套</span>
            </div>
            <div class="version-actions">
                <button class="btn btn-sm" onclick="restoreVersion(${i})">恢复</button>
                <button class="btn btn-sm btn-success" onclick="exportVersion(${i})">导出到主项目</button>
                <button class="btn btn-sm btn-danger" onclick="deleteVersion(${i})">删除</button>
            </div>
        </div>
    `).join('');
}

function saveVersion() {
    const name = prompt('请输入版本名称（可选）：') || `版本 ${formatDate()}`;
    const versionData = {
        name: name,
        timestamp: formatDate(),
        moduleCount: devLearningModules.length,
        examCount: devExamPapers.length,
        learningModules: deepClone(devLearningModules),
        examPapers: deepClone(devExamPapers),
        aiConfig: deepClone(devAIConfig)
    };
    
    let versions = JSON.parse(localStorage.getItem('dev_versions') || '[]');
    versions.unshift(versionData);
    localStorage.setItem('dev_versions', JSON.stringify(versions));
    
    clearUnsaved();
    loadVersions();
    showToast(`版本「${name}」已保存`);
}

function restoreVersion(index) {
    const versions = JSON.parse(localStorage.getItem('dev_versions') || '[]');
    if (!versions[index]) return;
    if (!confirm(`确定要恢复到版本「${versions[index].name}」吗？当前未保存的更改将丢失。`)) return;
    
    const v = versions[index];
    devLearningModules = deepClone(v.learningModules || []);
    devExamPapers = deepClone(v.examPapers || []);
    if (v.aiConfig) devAIConfig = deepClone(v.aiConfig);
    
    markUnsaved();
    renderModulesList();
    renderExamsList();
    loadAIConfig();
    showToast(`已恢复到版本「${v.name}」`);
}

function deleteVersion(index) {
    const versions = JSON.parse(localStorage.getItem('dev_versions') || '[]');
    if (!versions[index]) return;
    if (!confirm(`确定要删除版本「${versions[index].name}」吗？`)) return;
    
    versions.splice(index, 1);
    localStorage.setItem('dev_versions', JSON.stringify(versions));
    loadVersions();
    showToast('版本已删除');
}

function exportVersion(index) {
    const versions = JSON.parse(localStorage.getItem('dev_versions') || '[]');
    if (!versions[index]) return;
    
    const v = versions[index];
    
    // 询问版本名称
    const defaultName = v.name || `版本 ${formatDate()}`;
    const versionName = prompt('请输入要导出的版本名称：', defaultName);
    if (!versionName || !versionName.trim()) {
        showToast('导出已取消', 'error');
        return;
    }
    const name = versionName.trim();
    
    // 保存到 content_versions
    const contentVersions = JSON.parse(localStorage.getItem('content_versions') || '{}');
    contentVersions[name] = {
        learningModules: deepClone(v.learningModules),
        examPapers: deepClone(v.examPapers),
        aiConfig: v.aiConfig ? deepClone(v.aiConfig) : null,
        timestamp: v.timestamp || formatDate()
    };
    localStorage.setItem('content_versions', JSON.stringify(contentVersions));
    
    // 也下载文件
    const dataJsContent = generateDataJS(v.learningModules, v.examPapers);
    downloadFile('data.js', dataJsContent, 'text/javascript');
    
    showToast(`版本「${name}」已导出到本地存储！\n主项目打开时可以选择此版本。`);
}

function exportToMain() {
    if (!confirm('确定要将当前工作区的数据导出到主项目吗？这会覆盖主项目的 data.js 和 app.js 中的相关内容。')) return;
    exportDataToMain(devLearningModules, devExamPapers, devAIConfig);
}

function exportDataToMain(modules, exams, aiConfig) {
    // 询问版本名称
    const versionName = prompt('请输入版本名称（如：强化版、精简版等）：', `版本 ${formatDate()}`);
    if (!versionName || !versionName.trim()) {
        showToast('导出已取消：未输入版本名称', 'error');
        return;
    }
    const name = versionName.trim();
    
    // 生成新的 data.js 内容
    const dataJsContent = generateDataJS(modules, exams);
    
    // 下载 data.js
    downloadFile('data.js', dataJsContent, 'text/javascript');
    
    // 如果有AI配置变更，也生成配置
    if (aiConfig) {
        const aiConfigContent = generateAIConfigJS(aiConfig);
        downloadFile('ai-config.js', aiConfigContent, 'text/javascript');
    }
    
    // 保存到 localStorage，供主项目读取
    const versions = JSON.parse(localStorage.getItem('content_versions') || '{}');
    versions[name] = {
        learningModules: deepClone(modules),
        examPapers: deepClone(exams),
        aiConfig: aiConfig ? deepClone(aiConfig) : null,
        timestamp: formatDate()
    };
    localStorage.setItem('content_versions', JSON.stringify(versions));
    
    showToast(`版本「${name}」已导出！\n1. 文件已下载，可手动覆盖主项目\n2. 主项目打开时可选择此版本`);
    
    // 同时尝试写入（如果在本地文件系统中有权限）
    tryWriteToMain(dataJsContent);
}

function generateDataJS(modules, exams) {
    // 将数据序列化为合法的JS代码
    const modulesStr = JSON.stringify(modules, null, 4)
        .replace(/"type":\s*"text"/g, '"type": "text"')
        .replace(/"type":\s*"code"/g, '"type": "code"')
        .replace(/"type":\s*"choice"/g, '"type": "choice"')
        .replace(/"type":\s*"judge"/g, '"type": "judge"')
        .replace(/"type":\s*"fill"/g, '"type": "fill"')
        .replace(/"type":\s*"programming"/g, '"type": "programming"');
    
    const examsStr = JSON.stringify(exams, null, 4);
    
    return `// Python四级考试学习系统 - 数据文件
// 包含：学习模块、知识点、章节习题、历年真题
// 最后更新：${formatDate()}

const learningModules = ${modulesStr};

const examPapers = ${examsStr};

// 导出数据
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { learningModules, examPapers };
}
`;
}

function generateAIConfigJS(config) {
    return `// AI配置 - 由开发者工具生成
const aiConfig = ${JSON.stringify(config, null, 4)};
`;
}

function downloadFile(filename, content, mimeType) {
    const blob = new Blob([content], { type: mimeType || 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// 尝试写入主项目文件（仅当通过特定运行时支持时）
function tryWriteToMain(dataJsContent) {
    // 在浏览器环境中无法直接写入文件系统
    // 但如果通过 electron 或类似环境运行，可以扩展此处
    console.log('[DevTool] 导出内容已准备，请手动复制到主项目文件夹');
}

// ===== 快捷键 =====
document.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 's') {
        e.preventDefault();
        saveVersion();
    }
});

// ===== AI助手 =====
let devAiMessages = [];
let isDevAiLoading = false;

function renderDevAiMessages() {
    const container = document.getElementById('devAiMessages');
    if (!container) return;
    
    let html = '';
    devAiMessages.forEach(msg => {
        if (msg.role === 'loading') {
            html += `<div class="dev-ai-loading"><span></span><span></span><span></span></div>`;
        } else {
            const content = renderDevAiMarkdown(msg.content);
            html += `<div class="dev-ai-msg ${msg.role}">${content}</div>`;
        }
    });
    container.innerHTML = html;
    container.scrollTop = container.scrollHeight;
}

function renderDevAiMarkdown(text) {
    if (!text) return '';
    let html = escapeHtml(text);
    // 代码块
    html = html.replace(/```([\s\S]*?)```/g, '<pre><code>$1</code></pre>');
    // 行内代码
    html = html.replace(/`([^`]+)`/g, '<code>$1</code>');
    // 粗体
    html = html.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    // 换行
    html = html.replace(/\n/g, '<br>');
    return html;
}

async function sendDevAiMessage() {
    const input = document.getElementById('devAiInput');
    const btn = document.getElementById('devAiSendBtn');
    const status = document.getElementById('devAiStatus');
    
    if (!input || !input.value.trim() || isDevAiLoading) return;
    
    const userMessage = input.value.trim();
    input.value = '';
    
    devAiMessages.push({ role: 'user', content: userMessage });
    devAiMessages.push({ role: 'loading' });
    isDevAiLoading = true;
    btn.disabled = true;
    if (status) status.style.background = 'var(--warning)';
    
    renderDevAiMessages();

    let response;
    let usedProxy = false;

    try {
        // 第1步：尝试走本地代理（server.py 启动时可用）
        response = await fetch('/proxy/llm', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                model: devAIConfig.model || 'qwen-turbo',
                messages: [
                    { role: 'system', content: devAIConfig.systemPrompt || '你是Python四级考试学习助手。' },
                    ...devAiMessages.filter(m => m.role !== 'loading').map(m => ({ role: m.role, content: m.content }))
                ],
                max_tokens: devAIConfig.maxTokens || 1500,
                temperature: devAIConfig.temperature || 0.7
            })
        });
        usedProxy = true;
    } catch (netErr) {
        // 代理不可用（如静态服务器），回退到直接调用阿里云API
        const apiKey = localStorage.getItem('dashscope_api_key') || '';
        if (!apiKey) {
            throw new Error('本地代理不可用，且未配置 API Key。请用 server.py 启动，或在主页面配置 API Key。');
        }
        response = await fetch('https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${apiKey}`
            },
            body: JSON.stringify({
                model: devAIConfig.model || 'qwen-turbo',
                messages: [
                    { role: 'system', content: devAIConfig.systemPrompt || '你是Python四级考试学习助手。' },
                    ...devAiMessages.filter(m => m.role !== 'loading').map(m => ({ role: m.role, content: m.content }))
                ],
                max_tokens: devAIConfig.maxTokens || 1500,
                temperature: devAIConfig.temperature || 0.7
            })
        });
    }

    try {
        if (!response.ok) {
            const err = await response.json().catch(() => ({}));
            throw new Error(err.message || `HTTP ${response.status}`);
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

        devAiMessages = devAiMessages.filter(m => m.role !== 'loading');
        devAiMessages.push({ role: 'ai', content: content });
        if (status) status.style.background = 'var(--success)';
    } catch (err) {
        devAiMessages = devAiMessages.filter(m => m.role !== 'loading');
        devAiMessages.push({ role: 'ai', content: `错误：${err.message}` });
        if (status) status.style.background = 'var(--error)';
    } finally {
        isDevAiLoading = false;
        btn.disabled = false;
        renderDevAiMessages();
    }
}

function clearDevAiMessages() {
    devAiMessages = [];
    renderDevAiMessages();
}

// AI输入框回车发送
document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('devAiInput');
    if (input) {
        input.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendDevAiMessage();
            }
        });
    }
});
