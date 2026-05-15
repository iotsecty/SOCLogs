
        // Lucide 风格内联图标库
        const ICONS = {
            dashboard: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/></svg>',
            templates: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><line x1="10" y1="9" x2="8" y2="9"/></svg>',
            gen: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
            config: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></svg>',
            send: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>',
            test: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 14 4-4 4 4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/></svg>',
            history: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l4 2"/></svg>',
            scheduler: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
            user: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>',
            plus: '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>',
            edit: '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>',
            delete: '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><line x1="10" y1="11" x2="10" y2="17"/><line x1="14" y1="11" x2="14" y2="17"/></svg>',
            close: '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
            check: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
            error: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>',
            info: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>',
            warning: '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>',
            menu: '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/></svg>'
        };
        let templates = [];
        let transports = [];
        let schedules = [];
        let selectedTemplateId = null;
        let sendSelectedTemplateIds = [];
        let testSelectedTemplateIds = [];
        let editingTemplateId = null;
        let editingTransportId = null;
        let editingScheduleId = null;
        let historyCurrentPage = 1;
        let historyTotalPages = 1;
        let moduleTree = [];
        let selectedModuleCode = null;
        let selectedCategory = null;
        let moduleTemplatesData = {};
        let loadingModules = new Set();

        // 获取图标 SVG
        function getIcon(name, size = 20) {
            let icon = ICONS[name] || '';
            if (size !== 20) {
                icon = icon.replace('width="20" height="20"', `width="${size}" height="${size}"`);
                icon = icon.replace('width="24" height="24"', `width="${size}" height="${size}"`);
                icon = icon.replace('width="18" height="18"', `width="${size}" height="${size}"`);
            }
            return icon;
        }

        function showToast(message, type = 'info') {
            const container = document.getElementById('toast-container');
            const toast = document.createElement('div');
            toast.className = `toast toast-${type}`;
            const iconName = type === 'success' ? 'check' : type === 'error' ? 'error' : type === 'warning' ? 'warning' : 'info';
            toast.innerHTML = `<span class="toast-icon">${getIcon(iconName)}</span><span>${message}</span>`;
            container.appendChild(toast);
            setTimeout(() => {
                toast.style.animation = 'toastSlideIn 0.3s ease-out reverse';
                setTimeout(() => toast.remove(), 300);
            }, 3500);
        }

        function showConfirm(message) {
            return new Promise((resolve) => {
                const overlay = document.getElementById('confirm-overlay');
                const messageEl = document.querySelector('.confirm-message');
                const cancelBtn = document.getElementById('confirm-cancel');
                const okBtn = document.getElementById('confirm-ok');
                
                messageEl.textContent = message;
                overlay.classList.add('active');
                
                const handleCancel = () => {
                    overlay.classList.remove('active');
                    cancelBtn.removeEventListener('click', handleCancel);
                    okBtn.removeEventListener('click', handleOk);
                    resolve(false);
                };
                
                const handleOk = () => {
                    overlay.classList.remove('active');
                    cancelBtn.removeEventListener('click', handleCancel);
                    okBtn.removeEventListener('click', handleOk);
                    resolve(true);
                };
                
                cancelBtn.addEventListener('click', handleCancel);
                okBtn.addEventListener('click', handleOk);
            });
        }

        function setButtonLoading(btn, loading, status = null) {
            if (loading) {
                btn.disabled = true;
                if (!btn.dataset.originalText) {
                    btn.dataset.originalText = btn.innerHTML;
                }
                btn.classList.add('btn-loading');
                btn.innerHTML = '<span class="loading-spinner"></span> 处理中...';
            } else if (status === 'success') {
                btn.classList.remove('btn-loading');
                btn.disabled = true;
                btn.classList.add('btn-success-state');
                btn.innerHTML = '<span class="btn-icon-check">✓</span> 完成';
                setTimeout(() => {
                    btn.disabled = false;
                    btn.classList.remove('btn-success-state');
                    btn.innerHTML = btn.dataset.originalText || btn.innerHTML;
                }, 2000);
            } else if (status === 'error') {
                btn.classList.remove('btn-loading');
                btn.disabled = true;
                btn.classList.add('btn-error-state');
                btn.innerHTML = '<span class="btn-icon-error">✗</span> 失败';
                setTimeout(() => {
                    btn.disabled = false;
                    btn.classList.remove('btn-error-state');
                    btn.innerHTML = btn.dataset.originalText || btn.innerHTML;
                }, 2000);
            } else {
                btn.disabled = false;
                btn.classList.remove('btn-loading', 'btn-success-state', 'btn-error-state');
                btn.innerHTML = btn.dataset.originalText || btn.innerHTML;
            }
        }

        function switchView(viewId, navOverride = null) {
            const navViewMap = {
                sendtest: 'generate',
                test: 'generate'
            };
            const navViewId = navOverride || navViewMap[viewId] || viewId;
            const targetPanel = document.getElementById(viewId);
            if (!targetPanel) {
                console.error(`视图不存在: ${viewId}`);
                showToast(`页面不存在: ${viewId}`, 'error');
                return;
            }

            document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            const navItem = document.querySelector(`.nav-item[data-view="${navViewId}"]`);
            if (navItem) navItem.classList.add('active');
            targetPanel.classList.add('active');
            document.body.classList.toggle('dashboard-view', viewId === 'dashboard');

            const titles = {
                dashboard: '运行总览',
                templates: '模板管理',
                generate: '日志发送',
                config: '系统配置',
                test: '性能测试',
                history: '结果中心',
                scheduler: '任务中心',
                sendtest: '原始日志发送'
            };
            document.getElementById('page-title').textContent = titles[viewId] || '日志测试系统';

            const moduleSidebar = document.getElementById('module-sidebar-section');
            if (moduleSidebar) {
                moduleSidebar.style.display = (viewId === 'generate' || viewId === 'templates') ? 'block' : 'none';
            }

            if (viewId === 'generate') {
                renderSendTemplates();
                loadScenarioProfiles();
            } else if (viewId === 'test') {
                renderTestFiltered();
            } else if (viewId === 'history') {
                loadHistory();
            } else if (viewId === 'sendtest') {
                loadSendTest();
            } else if (viewId === 'scheduler') {
                loadTaskOverview();
                loadSchedules();
            } else if (viewId === 'config') {
                loadPlaceholders();
                loadGovernance();
                loadAuditLogs();
            } else if (viewId === 'dashboard') {
                loadObservability();
            }
        }

        function initModeTabs() {
            document.querySelectorAll('.mode-tab[data-gen-mode]').forEach(tab => {
                tab.addEventListener('click', () => {
                    const mode = tab.dataset.genMode;
                    const targetMode = document.getElementById(`gen-${mode}-mode`);
                    if (!targetMode) {
                        console.error(`模式面板不存在: ${mode}`);
                        return;
                    }
                    document.querySelectorAll('.mode-tab').forEach(t => t.classList.remove('active'));
                    tab.classList.add('active');
                    document.querySelectorAll('.gen-mode').forEach(m => m.classList.remove('active'));
                    targetMode.classList.add('active');
                    if (mode === 'template') {
                        renderSendTemplates();
                    }
                });
            });
        }

        function initCustomSelects() {
            const wrappers = document.querySelectorAll('.form-select-wrapper');
            wrappers.forEach(wrapper => {
                const select = wrapper.querySelector('select');
                const arrow = wrapper.querySelector('.form-select-arrow');
                if (!select || !arrow) return;
                
                const customOptions = document.createElement('div');
                customOptions.className = 'custom-select-options';
                wrapper.appendChild(customOptions);
                
                function updateCustomOptions() {
                    customOptions.innerHTML = '';
                    const options = select.querySelectorAll('option');
                    options.forEach(option => {
                        const optionEl = document.createElement('div');
                        optionEl.className = 'custom-select-option';
                        optionEl.textContent = option.textContent;
                        optionEl.dataset.value = option.value;
                        if (option.selected) {
                            optionEl.classList.add('selected');
                        }
                        optionEl.addEventListener('click', () => {
                            select.value = option.value;
                            select.dispatchEvent(new Event('change'));
                            customOptions.classList.remove('active');
                            wrapper.classList.remove('active');
                            updateCustomOptions();
                        });
                        customOptions.appendChild(optionEl);
                    });
                }
                
                updateCustomOptions();
                
                select.addEventListener('change', updateCustomOptions);
                
                select.addEventListener('mousedown', (e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    if (!wrapper.classList.contains('active')) {
                        document.querySelectorAll('.custom-select-options.active').forEach(el => el.classList.remove('active'));
                        document.querySelectorAll('.form-select-wrapper.active').forEach(el => el.classList.remove('active'));
                        customOptions.classList.add('active');
                        wrapper.classList.add('active');
                    } else {
                        customOptions.classList.remove('active');
                        wrapper.classList.remove('active');
                    }
                });
                
                arrow.addEventListener('mousedown', (e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    if (!wrapper.classList.contains('active')) {
                        document.querySelectorAll('.custom-select-options.active').forEach(el => el.classList.remove('active'));
                        document.querySelectorAll('.form-select-wrapper.active').forEach(el => el.classList.remove('active'));
                        customOptions.classList.add('active');
                        wrapper.classList.add('active');
                    } else {
                        customOptions.classList.remove('active');
                        wrapper.classList.remove('active');
                    }
                });
                
                customOptions.addEventListener('mousedown', (e) => {
                    e.stopPropagation();
                });
                
                customOptions.addEventListener('click', (e) => {
                    e.stopPropagation();
                });
            });
            
            document.addEventListener('click', (e) => {
                const target = e.target;
                if (!target.closest('.form-select-wrapper')) {
                    document.querySelectorAll('.custom-select-options.active').forEach(el => el.classList.remove('active'));
                    document.querySelectorAll('.form-select-wrapper.active').forEach(el => el.classList.remove('active'));
                }
            });
        }

        async function init() {
            await loadTemplates();
            await loadTransports();
            await loadModuleTree();
            await loadStats();
            await loadObservability();
            await loadPlaceholders();
            await loadGovernance();
            await loadScenarioProfiles();
            await loadAuditLogs();
            await loadTestResults();
            initCustomSelects();
            initModeTabs();
            startStatsPolling();
        }

        let statsPollInterval = null;
        function startStatsPolling() {
            if (statsPollInterval) return;
            statsPollInterval = setInterval(() => {
                if (document.querySelector('#dashboard.tab-content.active')) {
                    loadStats();
                }
            }, 15000);
        }

        function stopStatsPolling() {
            if (statsPollInterval) {
                clearInterval(statsPollInterval);
                statsPollInterval = null;
            }
        }

        function animateValue(id, end, duration = 800) {
            const obj = document.getElementById(id);
            if (!obj) return;
            const start = parseInt(obj.textContent) || 0;
            if (start === end) return;
            const range = end - start;
            let startTime = null;

            function step(timestamp) {
                if (!startTime) startTime = timestamp;
                const progress = Math.min((timestamp - startTime) / duration, 1);
                obj.textContent = Math.floor(progress * range + start);
                if (progress < 1) {
                    window.requestAnimationFrame(step);
                }
            }
            window.requestAnimationFrame(step);
        }

        async function loadStats() {
            try {
                const data = await apiFetch('/api/logs/stats');
                animateValue('stat-templates', data.templates || 0);
                animateValue('stat-transports', data.transports || 0);
                animateValue('stat-sent', data.sent_logs || 0);
                animateValue('stat-tasks', data.scheduled_tasks || 0);
            } catch (e) {
                console.error('加载统计数据失败:', e);
            }
        }

        async function loadObservability() {
            const container = document.getElementById('observability-summary');
            if (!container) return;
            container.innerHTML = '<div class="loading">正在加载观测数据...</div>';
            try {
                const data = await apiFetch('/api/logs/observability');
                const recentErrors = data.recent_errors || [];
                container.innerHTML = `
                    <div class="ops-card">
                        <div class="ops-label">发送速率</div>
                        <div class="ops-value">${data.logs_per_second || 0}/s</div>
                    </div>
                    <div class="ops-card">
                        <div class="ops-label">失败率</div>
                        <div class="ops-value ${data.failure_rate > 0 ? 'danger-text' : ''}">${data.failure_rate || 0}%</div>
                    </div>
                    <div class="ops-card">
                        <div class="ops-label">运行任务</div>
                        <div class="ops-value">${data.task_status?.running || 0}</div>
                    </div>
                    <div class="ops-card">
                        <div class="ops-label">输出目标</div>
                        <div class="ops-value">${data.transport_status?.filter(t => t.enabled).length || 0}</div>
                    </div>
                    <div class="ops-card ops-card-wide">
                        <div class="ops-label">最近错误</div>
                        ${recentErrors.length ? recentErrors.map(item => `
                            <div class="ops-line">
                                <span>${escapeHtml(item.status)}</span>
                                <code>${escapeHtml((item.content || '').slice(0, 120))}</code>
                            </div>
                        `).join('') : '<div class="ops-muted">暂无近期失败记录</div>'}
                    </div>
                `;
            } catch (e) {
                container.innerHTML = `<div class="empty-state">加载观测数据失败: ${escapeHtml(e.message)}</div>`;
            }
        }

        async function loadPlaceholders() {
            const container = document.getElementById('placeholder-dictionary');
            if (!container) return;
            try {
                const data = await apiFetch('/api/logs/placeholders');
                container.innerHTML = Object.entries(data.categories || {}).map(([category, items]) => `
                    <div class="ops-card">
                        <div class="ops-label">${escapeHtml(category)}</div>
                        <div class="placeholder-tags">
                            ${items.slice(0, 10).map(item => `<code>{${escapeHtml(item.name)}}</code>`).join('')}
                        </div>
                    </div>
                `).join('');
            } catch (e) {
                container.innerHTML = `<div class="empty-state">加载占位符失败: ${escapeHtml(e.message)}</div>`;
            }
        }

        async function loadGovernance() {
            const container = document.getElementById('governance-status');
            if (!container) return;
            try {
                const data = await apiFetch('/api/config/governance');
                container.innerHTML = `
                    <div class="ops-card">
                        <div class="ops-label">日志保留</div>
                        <div class="ops-value">${data.retention.log_retention_days} 天</div>
                    </div>
                    <div class="ops-card">
                        <div class="ops-label">测试保留</div>
                        <div class="ops-value">${data.retention.test_result_retention_days} 天</div>
                    </div>
                    <div class="ops-card">
                        <div class="ops-label">自动清理</div>
                        <div class="ops-value">${data.retention.auto_cleanup_enabled ? '开启' : '关闭'}</div>
                    </div>
                    <div class="ops-card">
                        <div class="ops-label">备份数量</div>
                        <div class="ops-value">${data.backup.backup_count}</div>
                    </div>
                    <div class="ops-card ops-card-wide">
                        <div class="ops-label">模板版本</div>
                        <div class="ops-muted">${data.template_versioning.enabled ? '已启用' : '规划中'}，当前继续使用覆盖式保存。</div>
                    </div>
                `;
            } catch (e) {
                container.innerHTML = `<div class="empty-state">加载治理信息失败: ${escapeHtml(e.message)}</div>`;
            }
        }

        async function loadTaskOverview() {
            const container = document.getElementById('task-overview');
            if (!container) return;
            try {
                const data = await apiFetch('/api/scheduler/tasks/overview');
                container.innerHTML = `
                    <div class="ops-grid" style="margin-bottom: var(--spacing-lg);">
                        <div class="ops-card"><div class="ops-label">任务总数</div><div class="ops-value">${data.total}</div></div>
                        <div class="ops-card"><div class="ops-label">运行中</div><div class="ops-value">${data.running}</div></div>
                        <div class="ops-card"><div class="ops-label">存在失败</div><div class="ops-value ${data.failed ? 'danger-text' : ''}">${data.failed}</div></div>
                    </div>
                    <div class="task-list-compact">
                        ${(data.tasks || []).slice(0, 8).map(task => `
                            <div class="task-row">
                                <span class="badge badge-info">${escapeHtml(task.type_label)}</span>
                                <strong>${escapeHtml(task.name)}</strong>
                                <span>${escapeHtml(task.status)}</span>
                                <span>${task.progress === null || task.progress === undefined ? '-' : task.progress + '%'}</span>
                                <span class="${task.failed_count ? 'danger-text' : ''}">
                                    ${task.last_error ? escapeHtml(task.last_error) : '正常'}
                                    <button class="btn btn-sm btn-outline" type="button" onclick="runTaskAction('${task.type}', '${task.id}', 'retry')">重试</button>
                                    <button class="btn btn-sm btn-outline" type="button" onclick="runTaskAction('${task.type}', '${task.id}', 'stop')">停止</button>
                                </span>
                            </div>
                        `).join('') || '<div class="empty-state">暂无任务</div>'}
                    </div>
                `;
            } catch (e) {
                container.innerHTML = `<div class="empty-state">加载任务总览失败: ${escapeHtml(e.message)}</div>`;
            }
        }

        async function loadScenarioProfiles() {
            const container = document.getElementById('scenario-profiles');
            if (!container) return;
            try {
                const data = await apiFetch('/api/logs/scenario/profiles');
                container.innerHTML = (data.profiles || []).map(profile => `
                    <div class="ops-card">
                        <div class="ops-label">${escapeHtml(profile.name)}</div>
                        <div class="ops-muted">${escapeHtml(profile.description)}</div>
                        <div class="placeholder-tags" style="margin-top: 10px;">
                            ${(profile.scenario_types || []).map(item => `<code>${escapeHtml(item)}</code>`).join('')}
                        </div>
                    </div>
                `).join('');
            } catch (e) {
                container.innerHTML = `<div class="empty-state">加载场景配置失败: ${escapeHtml(e.message)}</div>`;
            }
        }

        async function loadAuditLogs() {
            const container = document.getElementById('audit-logs');
            if (!container) return;
            try {
                const data = await apiFetch('/api/config/audit?limit=30');
                container.innerHTML = `
                    <div class="task-list-compact">
                        ${(data.data || []).map(item => `
                            <div class="task-row">
                                <span class="badge badge-info">${escapeHtml(item.action)}</span>
                                <strong>${escapeHtml(item.resource_type)}</strong>
                                <span>${escapeHtml(item.actor)}</span>
                                <span>${escapeHtml((item.created_at || '').replace('T', ' ').slice(0, 19))}</span>
                                <span>${escapeHtml(item.summary || '-')}</span>
                            </div>
                        `).join('') || '<div class="empty-state">暂无审计记录</div>'}
                    </div>
                `;
            } catch (e) {
                container.innerHTML = `<div class="empty-state">加载审计记录失败: ${escapeHtml(e.message)}</div>`;
            }
        }

        async function loadTemplateVersions() {
            const container = document.getElementById('template-versions');
            if (!container) return;
            if (!selectedTemplateId) {
                showToast('请先选择一个模板', 'warning');
                return;
            }
            try {
                const data = await apiFetch(`/api/logs/templates/${selectedTemplateId}/versions`);
                container.innerHTML = `
                    <div class="task-list-compact">
                        ${(data.versions || []).map(item => `
                            <div class="task-row">
                                <span class="badge badge-info">v${item.version_number}</span>
                                <strong>${escapeHtml(item.name)}</strong>
                                <span>${escapeHtml(item.change_note || '-')}</span>
                                <span>${escapeHtml((item.created_at || '').replace('T', ' ').slice(0, 19))}</span>
                                <button class="btn btn-sm btn-outline" type="button" onclick="restoreTemplateVersion('${item.id}')">回滚</button>
                            </div>
                        `).join('') || '<div class="empty-state">暂无版本记录</div>'}
                    </div>
                `;
            } catch (e) {
                container.innerHTML = `<div class="empty-state">加载模板版本失败: ${escapeHtml(e.message)}</div>`;
            }
        }

        async function restoreTemplateVersion(versionId) {
            if (!(await showConfirm('确定回滚到该模板版本?'))) return;
            try {
                await apiFetch(`/api/logs/templates/versions/${versionId}/restore`, { method: 'POST' });
                await loadTemplates();
                await loadTemplateVersions();
                showToast('模板版本已回滚', 'success');
            } catch (e) {
                showToast('回滚失败: ' + e.message, 'error');
            }
        }

        async function runTaskAction(taskType, taskId, action) {
            try {
                await apiFetch(`/api/scheduler/tasks/actions/${taskType}/${taskId}/${action}`, { method: 'POST' });
                await loadTaskOverview();
                await loadSchedules();
                showToast('任务操作成功', 'success');
            } catch (e) {
                showToast('任务操作失败: ' + e.message, 'error');
            }
        }

        async function loadTemplates() {
            try {
                const res = await fetch('/api/logs/templates');
                templates = await res.json();
                renderAllTemplates();
                renderRecentTemplates();
                updateTemplateSelects();
                updateScheduleTemplateSelect();
                renderSendTemplates();
                renderTestFiltered();
                updateSelectedCount('send');
                updateSelectedCount('test');
                await loadStats();
            } catch (e) {
                showToast('加载模板失败: ' + e.message, 'error');
            }
        }

        async function loadTransports() {
            try {
                const res = await fetch('/api/config/transports');
                transports = await res.json();
                renderTransports();
                updateTransportSelects();
                updateScheduleTransportSelect();
                await loadStats();
            } catch (e) {
                showToast('加载配置失败: ' + e.message, 'error');
            }
        }

        async function loadModuleTree() {
            try {
                const res = await fetch('/api/modules/tree');
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                const data = await res.json();
                moduleTree = data.modules || [];
                renderModuleTree();
                updateModuleSelect();
            } catch (e) {
                console.error('加载模块树失败:', e);
            }
        }

        async function loadModuleDetail(moduleCode) {
            if (loadingModules.has(moduleCode)) {
                return;
            }

            loadingModules.add(moduleCode);

            try {
                const res = await fetch(`/api/modules/${moduleCode}/detail`);
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                const data = await res.json();
                moduleTemplatesData[moduleCode] = data;
                renderModuleDetail(data);
            } catch (e) {
                console.error('加载模块详情失败:', e);
                showToast('加载模块详情失败: ' + e.message, 'error');
            } finally {
                loadingModules.delete(moduleCode);
            }
        }

        function renderModuleTree() {
            const container = document.getElementById('module-tree');
            if (!container) return;

            const renderItem = (item, level = 0) => {
                const hasChildren = item.children && item.children.length > 0;
                const icon = item.icon || getIcon('templates');
                const count = moduleTemplatesData[item.code]?.total_templates || '';

                return `
                    <div class="module-item ${selectedModuleCode === item.code ? 'active' : ''}"
                         data-code="${item.code}"
                         style="padding-left: ${level * 12 + 8}px;">
                        ${hasChildren ? '<span class="module-toggle">▶</span>' : '<span style="width: 12px;"></span>'}
                        <span class="module-item-icon">${icon}</span>
                        <span class="module-item-name">${item.name}</span>
                        ${count ? `<span class="module-item-count">${count}</span>` : ''}
                    </div>
                    ${hasChildren ? `<div class="module-children">${item.children.map(c => renderItem(c, level + 1)).join('')}</div>` : ''}
                `;
            };

            container.innerHTML = moduleTree.map(item => renderItem(item)).join('');

            container.querySelectorAll('.module-item').forEach(item => {
                item.addEventListener('click', async (e) => {
                    const code = item.dataset.code;
                    const toggle = item.querySelector('.module-toggle');

                    if (toggle && e.target === toggle) {
                        item.classList.toggle('expanded');
                        toggle.textContent = item.classList.contains('expanded') ? '▼' : '▶';
                        return;
                    }

                    selectedModuleCode = code;
                    renderModuleTree();

                    document.getElementById('module-select').value = code;

                    if (!moduleTemplatesData[code]) {
                        await loadModuleDetail(code);
                    } else {
                        renderModuleDetail(moduleTemplatesData[code]);
                    }
                });
            });
        }

        function updateModuleSelect() {
            const select = document.getElementById('module-select');
            if (!select) return;

            const flattenModules = (modules, result = []) => {
                modules.forEach(m => {
                    result.push({ code: m.code, name: m.name, level: m.level });
                    if (m.children) flattenModules(m.children, result);
                });
                return result;
            };

            const allModules = flattenModules(moduleTree);
            select.innerHTML = '<option value="">请选择模块</option>' +
                allModules.map(m => `<option value="${m.code}">${'　'.repeat(m.level - 1)}${m.name}</option>`).join('');
        }

        function renderModuleDetail(data) {
            const panel = document.getElementById('module-detail-panel');
            const container = document.getElementById('module-templates-list');
            if (!panel || !container) return;

            panel.style.display = 'block';

            const categories = data.templates_by_category || {};
            const templatesByCategory = Object.entries(categories);

            if (templatesByCategory.length === 0) {
                container.innerHTML = '<div class="empty-state"><div class="empty-state-title">该模块暂无模板</div></div>';
                return;
            }

            container.innerHTML = templatesByCategory.map(([category, templates]) => {
                const catClass = getCategoryClass(category);
                return `
                    <div style="margin-bottom: 16px;">
                        <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
                            <span class="category-badge ${catClass}">${category}</span>
                            <span style="color: var(--text-secondary); font-size: 0.8rem;">${templates.length} 个模板</span>
                        </div>
                        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 8px;">
                            ${templates.map(t => `
                                <div class="template-item" data-template-id="${t.template_id}" style="padding: 10px;">
                                    <div class="template-info">
                                        <div class="template-name" style="font-size: 0.85rem;">${t.template_name}</div>
                                        <div class="template-meta" style="font-size: 0.75rem;">
                                            <span class="badge badge-${t.log_type}">${t.log_type.toUpperCase()}</span>
                                            <span>权重: ${t.weight}</span>
                                        </div>
                                    </div>
                                </div>
                            `).join('')}
                        </div>
                    </div>
                `;
            }).join('');

            updateCategorySelect(Object.keys(categories));
        }

        function updateCategorySelect(categories) {
            const select = document.getElementById('category-select');
            if (!select) return;

            select.innerHTML = '<option value="">全部类别</option>' +
                categories.map(c => `<option value="${c}">${c}</option>`).join('');
        }

        function getCategoryClass(category) {
            const map = {
                '系统日志': 'category-system',
                '安全日志': 'category-security',
                '审计日志': 'category-audit',
                '应用日志': 'category-application',
                '网络日志': 'category-network',
                '数据库日志': 'category-database',
                '安全告警': 'category-alert',
                '流量日志': 'category-traffic',
                '访问日志': 'category-access',
                '错误日志': 'category-error',
            };
            return map[category] || 'category-default';
        }

        // Removed renderModuleGroups logic

        async function generateByModule() {
            if (!selectedModuleCode) {
                showToast('请先选择模块', 'warning');
                return;
            }

            const count = parseInt(document.getElementById('module-gen-count').value) || 10;
            const mode = document.getElementById('module-gen-mode').value;
            const category = document.getElementById('category-select').value || null;

            const resultDiv = document.getElementById('module-gen-result');
            const btn = document.getElementById('btn-module-gen');
            let success = false;

            setButtonLoading(btn, true);
            resultDiv.innerHTML = '<div class="loading">正在生成日志...</div>';

            try {
                var requestBody = {
                    count: count,
                    count_per_template: Math.max(1, Math.ceil(count / 10)),
                    random: mode === 'random',
                    random_count: mode === 'random' ? count : 0
                };

                if (category) {
                    requestBody.category = category;
                }

                const res = await fetch(`/api/modules/${selectedModuleCode}/generate`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(requestBody)
                });

                if (!res.ok) throw new Error(`HTTP ${res.status}`);

                const data = await res.json();

                resultDiv.innerHTML = `
                    <div class="preview-box" style="margin-top: 16px;">
                        <div style="margin-bottom: 12px; color: var(--success);">✓ 生成成功！共 ${data.total_generated} 条日志</div>
                        <div style="max-height: 400px; overflow-y: auto;">
                            ${data.logs.slice(0, 20).map(log => `
                                <div style="padding: 8px; border-bottom: 1px solid rgba(255,255,255,0.05); font-family: monospace; font-size: 0.8rem; word-break: break-all;">
                                    <span style="color: var(--text-muted);">[${log.timestamp}]</span>
                                    <span style="color: ${getLevelColor(log.level)};">[${log.level}]</span>
                                    ${log.content}
                                </div>
                            `).join('')}
                            ${data.logs.length > 20 ? `<div style="padding: 8px; color: var(--text-muted);">... 还有 ${data.logs.length - 20} 条</div>` : ''}
                        </div>
                    </div>
                `;
                success = true;
            } catch (e) {
                resultDiv.innerHTML = `<div class="toast toast-error" style="margin-top: 16px;">生成失败: ${e.message}</div>`;
            } finally {
                setButtonLoading(btn, false, success ? 'success' : 'error');
            }
        }

        async function generateAndSendByModule() {
            if (!selectedModuleCode) {
                showToast('请先选择模块', 'warning');
                return;
            }

            const transportId = document.getElementById('module-gen-transport').value;
            if (!transportId) {
                showToast('请选择输出配置', 'warning');
                return;
            }

            const count = parseInt(document.getElementById('module-gen-count').value) || 10;
            const mode = document.getElementById('module-gen-mode').value;
            const category = document.getElementById('category-select').value || null;

            const btn = document.getElementById('btn-module-gen-send');
            const resultDiv = document.getElementById('module-gen-result');
            let success = false;

            setButtonLoading(btn, true);
            resultDiv.innerHTML = '<div class="loading">正在生成并发送日志...</div>';

            try {
                var requestBody = {
                    count: count,
                    count_per_template: Math.max(1, Math.ceil(count / 10)),
                    random: mode === 'random',
                    random_count: mode === 'random' ? count : 0,
                    transport_id: transportId,
                    concurrent: 10
                };

                if (category) {
                    requestBody.category = category;
                }

                const res = await fetch(`/api/modules/${selectedModuleCode}/generate-and-send`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(requestBody)
                });

                if (!res.ok) throw new Error(`HTTP ${res.status}`);

                const data = await res.json();

                resultDiv.innerHTML = `
                    <div class="result-box result-success" style="margin-top: 16px;">
                        <div style="margin-bottom: 8px;">
                            <span class="result-icon">✓</span>
                            <span class="result-text" style="font-size: 1rem;">发送成功！</span>
                        </div>
                        <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--spacing-lg); margin-top: 12px;">
                            <div style="text-align: center;">
                                <div style="font-size: 1.5rem; font-weight: 600; color: var(--primary-light);">${data.total_generated}</div>
                                <div style="font-size: 0.8rem; color: var(--text-secondary);">生成数量</div>
                            </div>
                            <div style="text-align: center;">
                                <div style="font-size: 1.5rem; font-weight: 600; color: var(--success);">${data.total_sent}</div>
                                <div style="font-size: 0.8rem; color: var(--text-secondary);">发送成功</div>
                            </div>
                            <div style="text-align: center;">
                                <div style="font-size: 1.5rem; font-weight: 600; color: var(--error);">${data.failed}</div>
                                <div style="font-size: 0.8rem; color: var(--text-secondary);">发送失败</div>
                            </div>
                        </div>
                        <div style="margin-top: 12px; font-size: 0.85rem; color: var(--text-secondary);">
                            输出配置: ${data.transport} | 模块: ${data.module_code}
                        </div>
                    </div>
                `;
                success = true;
            } catch (e) {
                resultDiv.innerHTML = `<div class="toast toast-error" style="margin-top: 16px;">发送失败: ${e.message}</div>`;
            } finally {
                setButtonLoading(btn, false, success ? 'success' : 'error');
            }
        }

        function getLevelColor(level) {
            const colors = {
                'DEBUG': '#94a3b8',
                'INFO': '#3b82f6',
                'WARNING': '#f97316',
                'ERROR': '#ef4444',
                'CRITICAL': '#dc2626'
            };
            return colors[level] || '#94a3b8';
        }

        function renderTemplateItem(t, isList = false) {
            return `
                <div class="template-item ${selectedTemplateId === t.id ? 'selected' : ''}" data-id="${t.id}">
                    <div class="template-info">
                        <div class="template-name">${escapeHtml(t.name)}</div>
                        <div class="template-meta">
                            <span class="badge badge-${escapeHtml(t.log_type)}">${escapeHtml(t.log_type.toUpperCase())}</span>
                            <span>${escapeHtml(t.device_type)}</span>
                            <span>${escapeHtml(t.level)}</span>
                        </div>
                    </div>
                    ${isList ? `
                        <div class="template-actions">
                            <button class="btn btn-sm btn-outline" data-action="edit">编辑</button>
                            <button class="btn btn-sm btn-danger" data-action="delete">删除</button>
                        </div>
                    ` : ''}
                </div>
            `;
        }

        function renderRecentTemplates() {
            const container = document.getElementById('recent-templates');
            const recent = templates.slice(0, 5);
            if (recent.length === 0) {
                container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('templates', 48)}</div><div class="empty-state-title">暂无模板</div><div class="empty-state-desc">点击"日志模板"创建第一个模板</div></div>`;
                return;
            }
            container.innerHTML = recent.map(t => renderTemplateItem(t)).join('');
            attachTemplateListeners(container);
        }

        function renderAllTemplates() {
            const container = document.getElementById('all-templates');
            if (templates.length === 0) {
                container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('templates', 48)}</div><div class="empty-state-title">暂无模板</div><div class="empty-state-desc">点击"新建模板"创建第一个模板</div></div>`;
                return;
            }
            container.innerHTML = templates.map(t => renderTemplateItem(t, true)).join('');
            attachTemplateListeners(container);
        }

        let sendTypeFilter = 'all';
        let sendDeviceFilter = 'all';
        let sendCurrentPage = 1;
        let testCurrentPage = 1;
        function getAdaptivePageSize(containerId) {
            const container = document.getElementById(containerId);
            if (!container) return 15;
            const width = container.clientWidth > 0 ? container.clientWidth : (document.querySelector('.content-area').clientWidth - 40);
            const columns = Math.max(1, Math.floor(width / 276));
            // 减小偏移量，更充分利用空间
            const availableHeight = Math.max(400, window.innerHeight - 320);
            const rows = Math.max(2, Math.floor(availableHeight / 110)); // 模板项高度约 110px
            return Math.max(15, Math.min(columns * rows, 100));
        }

        function updateSelectedCount(type) {
            if (type === 'send') {
                const label = document.getElementById('label-send-templates');
                if (label) label.textContent = `选择日志模板 (已选 ${sendSelectedTemplateIds.length} 个)`;
            } else if (type === 'test') {
                const label = document.getElementById('label-test-templates');
                if (label) label.textContent = `选择模板 (已选 ${testSelectedTemplateIds.length} 个)`;
            }
        }

        function highlightSearch(text, query) {
            if (!query || !text) return text;
            const regex = new RegExp(`(${query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi');
            return text.replace(regex, '<mark class="search-highlight">$1</mark>');
        }

        function renderSendTemplates() {
            const container = document.getElementById('send-templates-list');
            if (!container) return;

            const sortBy = document.getElementById('send-sort')?.value || 'name';

            let filteredTemplates = templates;
            const typeFilterUpper = sendTypeFilter.toUpperCase();
            if (sendTypeFilter !== 'all') {
                filteredTemplates = filteredTemplates.filter(t => t.log_type.toUpperCase() === typeFilterUpper);
            }
            if (sendDeviceFilter !== 'all') {
                filteredTemplates = filteredTemplates.filter(t => t.device_type.toUpperCase() === sendDeviceFilter.toUpperCase());
            }
            if (searchQuery) {
                filteredTemplates = filteredTemplates.filter(t =>
                    t.name.toLowerCase().includes(searchQuery) ||
                    (t.description && t.description.toLowerCase().includes(searchQuery))
                );
            }

            filteredTemplates = sortTemplates(filteredTemplates, sortBy);

            if (filteredTemplates.length === 0) {
                container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('templates', 48)}</div><div class="empty-state-title">暂无匹配模板</div><div class="empty-state-desc">尝试切换筛选条件</div></div>`;
                document.getElementById('send-pagination').innerHTML = '';
                return;
            }

            const pageSize = getAdaptivePageSize('send-templates-list');
            const totalPages = Math.ceil(filteredTemplates.length / pageSize);
            if (sendCurrentPage > totalPages) sendCurrentPage = Math.max(1, totalPages);
            const startIdx = (sendCurrentPage - 1) * pageSize;
            const pageItems = filteredTemplates.slice(startIdx, startIdx + pageSize);

            container.innerHTML = pageItems.map(t => `
                <div class="template-item ${sendSelectedTemplateIds.includes(t.id) ? 'selected' : ''}" data-id="${t.id}">
                    <div class="template-info">
                        <div class="template-name">${highlightSearch(t.name, searchQuery)}</div>
                        <div class="template-meta">
                            <span class="badge badge-${t.log_type}">${t.log_type.toUpperCase()}</span>
                            <span>${t.device_type}</span>
                            <span class="badge" style="background:${getLevelColor(t.level)};color:#fff;font-size:0.65rem;">${t.level}</span>
                        </div>
                    </div>
                </div>
            `).join('');

            container.querySelectorAll('.template-item').forEach(item => {
                item.onclick = () => {
                    const id = item.dataset.id;
                    if (sendSelectedTemplateIds.includes(id)) {
                        sendSelectedTemplateIds = sendSelectedTemplateIds.filter(i => i !== id);
                        item.classList.remove('selected');
                    } else {
                        sendSelectedTemplateIds.push(id);
                        item.classList.add('selected');
                    }
                    updateSelectedCount('send');
                };
            });

            renderPagination('send-pagination', filteredTemplates.length, sendCurrentPage, pageSize,
                (page) => { sendCurrentPage = page; renderSendTemplates(); }
            );
            
            updateSelectedCount('send');
        }

        function renderPagination(containerId, totalItems, currentPage, pageSize, onPageChange) {
            let container = document.getElementById(containerId);
            if (!container) return;

            const totalPages = Math.ceil(totalItems / pageSize);
            if (totalPages <= 1) {
                container.innerHTML = '';
                return;
            }

            let html = `<div class="pagination-wrapper" style="display: flex; justify-content: space-between; align-items: center; margin-top: var(--spacing-lg);">`;
            html += `<div class="pagination-info" style="margin: 0; flex: 1; text-align: left;">第 ${currentPage}/${totalPages} 页，共 ${totalItems} 个模板</div>`;
            html += `<div class="pagination" style="flex: none;">`;
            html += `<button ${currentPage <= 1 ? 'disabled' : ''} onclick="void(0)">«</button>`;

            const maxButtons = 7;
            let startPage = Math.max(1, currentPage - Math.floor(maxButtons / 2));
            let endPage = Math.min(totalPages, startPage + maxButtons - 1);
            if (endPage - startPage + 1 < maxButtons) {
                startPage = Math.max(1, endPage - maxButtons + 1);
            }

            for (let i = startPage; i <= endPage; i++) {
                html += `<button class="${i === currentPage ? 'active' : ''}" onclick="void(0)">${i}</button>`;
            }

            html += `<button ${currentPage >= totalPages ? 'disabled' : ''} onclick="void(0)">»</button>`;
            html += `</div></div>`;

            container.innerHTML = html;

            const buttons = container.querySelectorAll('.pagination button');
            buttons.forEach(btn => {
                btn.addEventListener('click', () => {
                    const text = btn.textContent.trim();
                    if (text === '«' && currentPage > 1) {
                        onPageChange(currentPage - 1);
                    } else if (text === '»' && currentPage < totalPages) {
                        onPageChange(currentPage + 1);
                    } else if (!isNaN(parseInt(text))) {
                        onPageChange(parseInt(text));
                    }
                });
            });
        }

        function getLevelColor(level) {
            const map = { 'INFO': '#3b82f6', 'WARNING': '#f97316', 'ERROR': '#ef4444', 'CRITICAL': '#dc2626' };
            return map[level] || '#64748b';
        }

        function sortTemplates(templatesArray, sortBy) {
            const sorted = [...templatesArray];
            const levelOrder = { 'CRITICAL': 0, 'ERROR': 1, 'WARNING': 2, 'INFO': 3, 'DEBUG': 4 };
            switch (sortBy) {
                case 'name':
                    sorted.sort((a, b) => a.name.localeCompare(b.name));
                    break;
                case 'type':
                    sorted.sort((a, b) => (a.log_type || '').localeCompare(b.log_type || ''));
                    break;
                case 'device':
                    sorted.sort((a, b) => (a.device_type || '').localeCompare(b.device_type || ''));
                    break;
                case 'level':
                    sorted.sort((a, b) => (levelOrder[a.level] || 9) - (levelOrder[b.level] || 9));
                    break;
            }
            return sorted;
        }
        function renderTestTemplates(containerId) {
            const container = document.getElementById(containerId);
            if (!container) return;

            const typeFilter = document.getElementById('test-type-filter')?.value || 'all';
            const deviceFilter = document.getElementById('test-device-filter')?.value || 'all';
            const levelFilter = document.getElementById('test-level-filter')?.value || 'all';

            const sortBy = document.getElementById('test-sort')?.value || 'name';

            let filteredTemplates = templates;
            if (typeFilter !== 'all') {
                filteredTemplates = filteredTemplates.filter(t => t.log_type === typeFilter);
            }
            if (deviceFilter !== 'all') {
                filteredTemplates = filteredTemplates.filter(t => t.device_type === deviceFilter);
            }
            if (levelFilter !== 'all') {
                filteredTemplates = filteredTemplates.filter(t => t.level === levelFilter);
            }
            if (searchQuery) {
                filteredTemplates = filteredTemplates.filter(t =>
                    t.name.toLowerCase().includes(searchQuery) ||
                    (t.description && t.description.toLowerCase().includes(searchQuery))
                );
            }

            filteredTemplates = sortTemplates(filteredTemplates, sortBy);

            if (filteredTemplates.length === 0) {
                container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('templates', 48)}</div><div class="empty-state-title">暂无匹配模板</div><div class="empty-state-desc">尝试切换筛选条件</div></div>`;
                document.getElementById('test-pagination').innerHTML = '';
                return;
            }

            const pageSize = getAdaptivePageSize('test-templates-list');
            const totalPages = Math.ceil(filteredTemplates.length / pageSize);
            if (testCurrentPage > totalPages) testCurrentPage = Math.max(1, totalPages);
            const startIdx = (testCurrentPage - 1) * pageSize;
            const pageItems = filteredTemplates.slice(startIdx, startIdx + pageSize);

            container.innerHTML = pageItems.map(t => `
                <div class="template-item ${testSelectedTemplateIds.includes(t.id) ? 'selected' : ''}" data-id="${t.id}">
                    <div class="template-info">
                        <div class="template-name">${t.name}</div>
                        <div class="template-meta">
                            <span class="badge badge-${t.log_type}">${t.log_type.toUpperCase()}</span>
                            <span>${t.device_type}</span>
                            <span class="badge" style="background:${getLevelColor(t.level)};color:#fff;font-size:0.65rem;">${t.level}</span>
                        </div>
                    </div>
                </div>
            `).join('');

            container.querySelectorAll('.template-item').forEach(item => {
                item.onclick = () => {
                    const id = item.dataset.id;
                    if (testSelectedTemplateIds.includes(id)) {
                        testSelectedTemplateIds = testSelectedTemplateIds.filter(i => i !== id);
                        item.classList.remove('selected');
                    } else {
                        testSelectedTemplateIds.push(id);
                        item.classList.add('selected');
                    }
                    updateSelectedCount('test');
                };
            });

            renderPagination('test-pagination', filteredTemplates.length, testCurrentPage, pageSize,
                (page) => { testCurrentPage = page; renderTestFiltered(); }
            );
            
            updateSelectedCount('test');
        }

        function renderTestFiltered() {
            renderTestTemplates('test-templates-list');
        }

        function toggleAllTemplates(containerId, isAll) {
            const container = document.getElementById(containerId);
            if (!container) return;

            const visibleIds = Array.from(container.querySelectorAll('.template-item')).map(item => item.dataset.id);

            if (containerId === 'test-templates-list') {
                if (isAll) {
                    visibleIds.forEach(id => { if (!testSelectedTemplateIds.includes(id)) testSelectedTemplateIds.push(id); });
                    container.querySelectorAll('.template-item').forEach(item => item.classList.add('selected'));
                } else {
                    testSelectedTemplateIds = testSelectedTemplateIds.filter(id => !visibleIds.includes(id));
                    container.querySelectorAll('.template-item').forEach(item => item.classList.remove('selected'));
                }
                updateSelectedCount('test');
            } else if (containerId === 'send-templates-list') {
                if (isAll) {
                    visibleIds.forEach(id => { if (!sendSelectedTemplateIds.includes(id)) sendSelectedTemplateIds.push(id); });
                    container.querySelectorAll('.template-item').forEach(item => item.classList.add('selected'));
                } else {
                    sendSelectedTemplateIds = sendSelectedTemplateIds.filter(id => !visibleIds.includes(id));
                    container.querySelectorAll('.template-item').forEach(item => item.classList.remove('selected'));
                }
                updateSelectedCount('send');
            }
        }

        function attachTemplateListeners(container) {
            container.querySelectorAll('.template-item').forEach(item => {
                item.addEventListener('click', (e) => {
                    if (e.target.dataset.action) return;
                    selectedTemplateId = item.dataset.id;
                    renderAllTemplates();
                    renderRecentTemplates();
                });
            });

            container.querySelectorAll('[data-action="edit"]').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    e.stopPropagation();
                    editTemplate(btn.closest('.template-item').dataset.id);
                });
            });

            container.querySelectorAll('[data-action="delete"]').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    e.stopPropagation();
                    deleteTemplate(btn.closest('.template-item').dataset.id);
                });
            });
        }

        function renderTransports() {
            const container = document.getElementById('transports-list');
            if (transports.length === 0) {
                container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('config', 48)}</div><div class="empty-state-title">暂无配置</div><div class="empty-state-desc">点击"新建配置"创建第一个输出配置</div></div>`;
                return;
            }
            container.innerHTML = transports.map(t => `
                <div class="template-item" data-id="${t.id}">
                    <div class="template-info">
                        <div class="template-name">${t.name}</div>
                        <div class="template-meta">
                            <span class="badge ${t.protocol === 'udp' ? 'badge-syslog' : 'badge-json'}">${t.protocol.toUpperCase()}</span>
                            <span>${t.host}:${t.port}</span>
                            <span>超时: ${t.timeout}s</span>
                        </div>
                    </div>
                    <div class="template-actions">
                        <button class="btn btn-sm btn-outline" data-action="edit">编辑</button>
                        <button class="btn btn-sm btn-danger" data-action="delete">删除</button>
                    </div>
                </div>
            `).join('');

            container.querySelectorAll('[data-action="edit"]').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    e.stopPropagation();
                    editTransport(btn.closest('.template-item').dataset.id);
                });
            });

            container.querySelectorAll('[data-action="delete"]').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    e.stopPropagation();
                    deleteTransport(btn.closest('.template-item').dataset.id);
                });
            });
        }

        function updateTemplateSelects() {
            renderTestTemplates('test-templates-list');
        }

        function updateTransportSelects() {
            ['send-transport-select', 'test-transport', 'module-gen-transport', 'sendtest-transport'].forEach(id => {
                const select = document.getElementById(id);
                if (select) {
                    select.innerHTML = '<option value="">请选择</option>' + transports.map(t =>
                        `<option value="${t.id}">${t.name} (${t.protocol.toUpperCase()} ${t.host}:${t.port})</option>`
                    ).join('');
                    select.dispatchEvent(new Event('change'));
                }
            });
        }

        function updateScheduleTemplateSelect() {
            const select = document.getElementById('schedule-template');
            if (select) {
                select.innerHTML = '<option value="">请选择</option>' + templates.map(t => `<option value="${t.id}">${t.name}</option>`).join('');
            }
        }

        function updateScheduleTransportSelect() {
            const select = document.getElementById('schedule-transport');
            if (select) {
                select.innerHTML = '<option value="">请选择</option>' + transports.map(t =>
                    `<option value="${t.id}">${t.name} (${t.protocol.toUpperCase()} ${t.host}:${t.port})</option>`
                ).join('');
            }
        }

        async function previewLogs() {
            if (!selectedTemplateId) {
                showToast('请先选择一个模板', 'warning');
                return;
            }
            const count = parseInt(document.getElementById('preview-count').value) || 3;
            const btn = document.getElementById('btn-preview');
            setButtonLoading(btn, true);

            try {
                const res = await fetch(`/api/logs/preview/${selectedTemplateId}?count=${count}`);
                const data = await res.json();
                document.getElementById('preview-result').innerHTML = `
                    <div class="preview-box">
                        ${data.logs.map((log, i) => {
                            let content = log.content;
                            try {
                                const parsed = JSON.parse(content);
                                content = '<pre class="structured-log">' + JSON.stringify(parsed, null, 2) + '</pre>';
                            } catch (_) {
                                content = content.replace(/</g, '&lt;').replace(/>/g, '&gt;');
                            }
                            return `<div class="preview-log"><strong>#${i+1}</strong> ${content}</div>`;
                        }).join('')}
                    </div>
                `;
                showToast('预览成功', 'success');
            } catch (e) {
                showToast('预览失败: ' + e.message, 'error');
            } finally {
                setButtonLoading(btn, false);
            }
        }

        async function sendLogs() {
            if (sendSelectedTemplateIds.length === 0) {
                showToast('请至少选择一个模板', 'warning');
                return;
            }
            const transportId = document.getElementById('send-transport-select').value;
            if (!transportId) {
                showToast('请选择输出配置', 'warning');
                return;
            }
            const count = parseInt(document.getElementById('send-count').value) || 100;
            const concurrent = parseInt(document.getElementById('send-concurrent').value) || 10;
            const btn = document.getElementById('btn-send');
            let success = false;
            setButtonLoading(btn, true);

            try {
                const res = await fetch('/api/logs/send', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        template_ids: sendSelectedTemplateIds,
                        transport_id: transportId,
                        count: count,
                        concurrent: concurrent
                    })
                });
                const data = await res.json();
                if (!res.ok) {
                    let msg = data.error || data.detail || `HTTP ${res.status}`;
                    if (res.status === 422 && Array.isArray(data.detail)) {
                        msg = data.detail.map(d => d.msg).join(', ');
                    }
                    throw new Error(msg);
                }
                document.getElementById('send-result').innerHTML = `
                    <div class="result-box result-success">
                        <span class="result-icon">✓</span>
                        <span class="result-text">发送完成！生成: ${data.total_generated} | 成功: ${data.total_sent} | 失败: ${data.failed}</span>
                    </div>
                `;
                showToast('日志发送完成', 'success');
                await loadStats();
                success = true;
            } catch (e) {
                showToast('发送失败: ' + e.message, 'error');
            } finally {
                setButtonLoading(btn, false, success ? 'success' : 'error');
            }
        }

        async function startTest() {
            const testName = document.getElementById('test-name').value;
            const transportId = document.getElementById('test-transport').value;
            const duration = parseInt(document.getElementById('test-duration').value);
            const rate = parseInt(document.getElementById('test-rate').value);
            const clients = parseInt(document.getElementById('test-clients').value);

            if (testSelectedTemplateIds.length === 0 || !transportId) {
                showToast('请选择模板和输出配置', 'warning');
                return;
            }

            if (isNaN(duration) || duration < 10) {
                showToast('持续时间至少为 10 秒', 'warning');
                return;
            }

            const btn = document.getElementById('btn-start-test');
            const resultDiv = document.getElementById('test-result');
            const originalText = btn.textContent;
            let success = false;
            
            setButtonLoading(btn, true);
            btn.innerHTML = '<span class="loading-spinner"></span> 测试中... 0%';

            const startTime = Date.now();
            const estimatedEnd = startTime + duration * 1000;

            const progressInterval = setInterval(() => {
                const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
                const pct = Math.min(Math.round((Date.now() - startTime) / (duration * 1000) * 100), 99);
                btn.innerHTML = `<span class="loading-spinner"></span> 测试中... ${pct}% (${elapsed}s/${duration}s)`;
            }, 500);

            try {
                const res = await fetch('/api/test/performance', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        test_name: testName,
                        template_ids: testSelectedTemplateIds,
                        transport_id: transportId,
                        duration: duration,
                        rate: rate,
                        concurrent_clients: clients
                    })
                });

                const data = await res.json();
                if (!res.ok) {
                    let msg = data.error || data.detail || `HTTP ${res.status}`;
                    if (res.status === 422 && Array.isArray(data.detail)) {
                        msg = data.detail.map(d => d.msg).join(', ');
                    }
                    throw new Error(msg);
                }
                document.getElementById('test-result').innerHTML = `
                    <div class="result-box result-success">
                        <span class="result-icon">✓</span>
                        <div>
                            <div class="result-text">测试完成！</div>
                            <div style="font-size: 0.85rem; color: var(--gray-400); margin-top: 4px;">
                                总: ${data.total_logs} | 成功: ${data.sent_logs} | 失败: ${data.failed_logs}<br>
                                吞吐量: ${Math.round(data.throughput)}/s | 平均延迟: ${data.avg_latency.toFixed(4)}s | 最大延迟: ${data.max_latency.toFixed(4)}s
                            </div>
                        </div>
                    </div>
                `;
                showToast('测试完成', 'success');
                await loadTestResults();
                await loadStats();
                success = true;
            } catch (e) {
                showToast('测试失败: ' + e.message, 'error');
            } finally {
                clearInterval(progressInterval);
                setButtonLoading(btn, false, success ? 'success' : 'error');
            }
        }

        async function loadTestResults() {
            try {
                const res = await fetch('/api/test/results');
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                const results = await res.json();
                const container = document.getElementById('test-results');
                if (results.length === 0) {
                    container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('dashboard', 48)}</div><div class="empty-state-title">暂无测试结果</div></div>`;
                    return;
                }
                container.innerHTML = results.map(r => `
                    <div class="form-row-single" style="padding: var(--spacing-lg); background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); margin-bottom: var(--spacing-md); align-items: center;">
                        <div style="flex: 1.5; min-width: 0;">
                            <div style="font-weight: 600; color: white; margin-bottom: 4px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${r.test_name}</div>
                            <div style="font-size: 0.75rem; color: var(--text-muted);">${new Date(r.start_time).toLocaleString('sv-SE')}</div>
                        </div>
                        <div style="flex: 1; text-align: center;">
                            <div style="font-size: 1.1rem; font-weight: 700; color: white;">${r.sent_logs}</div>
                            <div style="font-size: 0.7rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em;">成功发送</div>
                        </div>
                        <div style="flex: 1; text-align: center;">
                            <div style="font-size: 1.1rem; font-weight: 700; color: white;">${Math.round(r.throughput)}</div>
                            <div style="font-size: 0.7rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em;">吞吐量/s</div>
                        </div>
                        <div style="flex: 1; text-align: center;">
                            <div style="font-size: 1.1rem; font-weight: 700; color: white;">${r.avg_latency.toFixed(4)}s</div>
                            <div style="font-size: 0.7rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em;">平均延迟</div>
                        </div>
                        <div style="flex: 1; text-align: center;">
                            <div style="font-size: 1.1rem; font-weight: 700; color: white;">${r.max_latency.toFixed(4)}s</div>
                            <div style="font-size: 0.7rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em;">最大延迟</div>
                        </div>
                        <button class="btn btn-sm btn-outline" style="color: var(--text-muted);" onclick="deleteTestResult('${r.id}')">删除</button>
                    </div>
                `).join('');
            } catch (e) {
                console.error('加载测试结果失败:', e);
            }
        }

        async function deleteTestResult(id) {
            if (!(await showConfirm('确定删除此测试结果?'))) return;
            try {
                await fetch(`/api/test/results/${id}`, { method: 'DELETE' });
                await loadTestResults();
                showToast('删除成功', 'success');
            } catch (e) {
                showToast('删除失败: ' + e.message, 'error');
            }
        }

        async function loadHistory(page = 1) {
            const templateId = document.getElementById('history-template-id').value;
            const level = document.getElementById('history-level').value;
            const status = document.getElementById('history-status').value;
            const keyword = document.getElementById('history-keyword').value;

            try {
                let url = `/api/logs/history?page=${page}&limit=20`;
                if (templateId) url += `&template_id=${templateId}`;
                if (level) url += `&level=${level}`;
                if (status) url += `&status=${status}`;
                if (keyword) url += `&keyword=${encodeURIComponent(keyword)}`;

                const res = await fetch(url);
                const data = await res.json();
                const container = document.getElementById('history-results');

                if (data.total === 0) {
                    container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('history', 48)}</div><div class="empty-state-title">暂无日志记录</div></div>`;
                    document.getElementById('history-pagination').innerHTML = '';
                    return;
                }

                historyTotalPages = Math.ceil(data.total / 20);
                historyCurrentPage = page;

                const templateMap = new Map(templates.map(t => [t.id, t.name]));

                container.innerHTML = `
                    <div class="table-container">
                        <table class="data-table">
                            <thead>
                                <tr>
                                    <th style="width: 180px; white-space: nowrap;">时间</th>
                                    <th style="width: 200px; white-space: nowrap;">模板名称</th>
                                    <th style="width: 100px; white-space: nowrap;">级别</th>
                                    <th style="width: 80px; white-space: nowrap;">状态</th>
                                    <th>内容预览</th>
                                </tr>
                            </thead>
                            <tbody>
                                ${data.data.map(log => {
                                    const templateName = templateMap.get(log.template_id) || log.template_id;
                                    const formattedDate = new Date(log.sent_at).toLocaleString('sv-SE');
                                    return `
                                        <tr>
                                            <td style="font-family: monospace; color: var(--text-muted); white-space: nowrap; padding-right: 24px;">${formattedDate}</td>
                                            <td style="font-weight: 500; white-space: nowrap; padding-right: 24px;">${templateName}</td>
                                            <td style="white-space: nowrap; padding-right: 24px;"><span class="badge ${log.level === 'ERROR' ? 'badge-danger' : log.level === 'WARNING' ? 'badge-warning' : 'badge-info'}">${log.level}</span></td>
                                            <td style="white-space: nowrap; padding-right: 24px;">${log.status === 'success' ? '<span style="color: var(--success); font-weight: 500;">成功</span>' : log.status === 'partial' ? '<span style="color: var(--warning); font-weight: 500;">部分</span>' : '<span style="color: var(--danger); font-weight: 500;">失败</span>'}</td>
                                            <td style="width: 100%;"><div style="color: var(--text-secondary); white-space: pre-wrap; word-break: break-all;">${log.content}</div></td>
                                        </tr>
                                    `;
                                }).join('')}
                            </tbody>
                        </table>
                    </div>
                `;

                renderHistoryPagination();
            } catch (e) {
                showToast('加载日志历史失败: ' + e.message, 'error');
            }
        }

        function renderHistoryPagination() {
            const container = document.getElementById('history-pagination');
            if (historyTotalPages <= 1) {
                container.innerHTML = '';
                return;
            }

            let html = '';
            if (historyCurrentPage > 1) {
                html += `<button class="page-btn" onclick="loadHistory(${historyCurrentPage - 1})">上一页</button>`;
            }

            const delta = 2;
            const left = historyCurrentPage - delta;
            const right = historyCurrentPage + delta;
            const range = [];

            for (let i = 1; i <= historyTotalPages; i++) {
                if (i === 1 || i === historyTotalPages || (i >= left && i <= right)) {
                    range.push(i);
                }
            }

            let l;
            for (let i of range) {
                if (l) {
                    if (i - l === 2) {
                        const p = l + 1;
                        html += `<button class="page-btn" onclick="loadHistory(${p})">${p}</button>`;
                    } else if (i - l !== 1) {
                        html += `<span class="page-ellipsis">...</span>`;
                    }
                }
                
                if (i === historyCurrentPage) {
                    html += `<button class="page-btn active">${i}</button>`;
                } else {
                    html += `<button class="page-btn" onclick="loadHistory(${i})">${i}</button>`;
                }
                l = i;
            }

            // 下一页
            if (historyCurrentPage < historyTotalPages) {
                html += `<button class="page-btn" onclick="loadHistory(${historyCurrentPage + 1})">下一页</button>`;
            }

            container.innerHTML = html;
        }

        async function exportHistory() {
            const templateId = document.getElementById('history-template-id').value;
            const level = document.getElementById('history-level').value;
            const status = document.getElementById('history-status').value;
            const keyword = document.getElementById('history-keyword').value;

            try {
                let url = `/api/logs/history?page=1&limit=10000`;
                if (templateId) url += `&template_id=${templateId}`;
                if (level) url += `&level=${level}`;
                if (status) url += `&status=${status}`;
                if (keyword) url += `&keyword=${encodeURIComponent(keyword)}`;
                const res = await fetch(url);
                const data = await res.json();
                const templateMap = new Map(templates.map(t => [t.id, t.name]));
                let csv = '\uFEFF时间,模板名称,级别,状态,内容\n';
                data.data.forEach(log => {
                    const name = templateMap.get(log.template_id) || log.template_id;
                    const formattedDate = new Date(log.sent_at).toLocaleString('sv-SE');
                    const content = log.content.replace(/"/g, '""');
                    csv += `"${formattedDate}","${name}","${log.level}","${log.status}","${content}"\n`;
                });
                const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
                const link = document.createElement('a');
                link.href = URL.createObjectURL(blob);
                link.download = `log_history_${new Date().toISOString().slice(0,10)}.csv`;
                link.click();
                showToast(`已导出 ${data.data.length} 条记录`, 'success');
            } catch (e) {
                showToast('导出失败: ' + e.message, 'error');
            }
        }

        async function loadSchedules() {
            try {
                const res = await fetch('/api/scheduler/tasks');
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                schedules = await res.json();
                const container = document.getElementById('schedule-list');

                if (schedules.length === 0) {
                    container.innerHTML = `<div class="empty-state"><div class="empty-state-icon" style="opacity: 0.2;">${getIcon('scheduler', 48)}</div><div class="empty-state-title">暂无定时任务</div><div class="empty-state-desc">点击"新建任务"创建定时任务</div></div>`;
                    return;
                }

                container.innerHTML = schedules.map(s => `
                    <div class="template-item" data-id="${s.id}">
                        <div class="template-info">
                            <div class="template-name">${s.name}</div>
                            <div class="template-meta">
                                <span>间隔: ${s.interval_seconds || s.interval}s</span>
                                <span>数量: ${s.count_per_run || s.count}</span>
                                <span>${s.status === 'running' ? '<span style="color: var(--success);">运行中</span>' : '<span style="color: var(--warning);">已暂停</span>'}</span>
                            </div>
                        </div>
                        <button class="btn btn-sm ${s.status === 'running' ? 'btn-warning' : 'btn-success'}" data-action="${s.status === 'running' ? 'pause' : 'resume'}">
                            ${s.status === 'running' ? '暂停' : '启动'}
                        </button>
                        <button class="btn btn-sm btn-outline" data-action="edit">编辑</button>
                        <button class="btn btn-sm btn-danger" data-action="delete">删除</button>
                    </div>
                `).join('');

                container.querySelectorAll('[data-action="pause"]').forEach(btn => {
                    btn.addEventListener('click', async (e) => {
                        e.stopPropagation();
                        await toggleSchedule(btn.closest('.template-item').dataset.id, 'pause');
                    });
                });

                container.querySelectorAll('[data-action="resume"]').forEach(btn => {
                    btn.addEventListener('click', async (e) => {
                        e.stopPropagation();
                        await toggleSchedule(btn.closest('.template-item').dataset.id, 'resume');
                    });
                });

                container.querySelectorAll('[data-action="edit"]').forEach(btn => {
                    btn.addEventListener('click', (e) => {
                        e.stopPropagation();
                        editSchedule(btn.closest('.template-item').dataset.id);
                    });
                });

                container.querySelectorAll('[data-action="delete"]').forEach(btn => {
                    btn.addEventListener('click', async (e) => {
                        e.stopPropagation();
                        await deleteSchedule(btn.closest('.template-item').dataset.id);
                    });
                });
            } catch (e) {
                showToast('加载定时任务失败: ' + e.message, 'error');
            }
        }

        async function toggleSchedule(id, action) {
            try {
                const res = await fetch(`/api/scheduler/tasks/${id}/${action}`, { method: 'POST' });
                if (!res.ok) throw new Error('操作失败');
                await loadSchedules();
                await loadStats();
                showToast(action === 'pause' ? '任务已暂停' : '任务已启动', 'success');
            } catch (e) {
                showToast('操作失败: ' + e.message, 'error');
            }
        }

        async function deleteSchedule(id) {
            if (!(await showConfirm('确定删除此定时任务?'))) return;
            try {
                await fetch(`/api/scheduler/tasks/${id}`, { method: 'DELETE' });
                await loadSchedules();
                await loadStats();
                showToast('删除成功', 'success');
            } catch (e) {
                showToast('删除失败: ' + e.message, 'error');
            }
        }

        let sendtestAbortController = null;
        let sendtestHistory = [];

        async function loadSendTest() {
            const select = document.getElementById('sendtest-transport');
            try {
                const res = await fetch('/api/config/transports');
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                const transports = await res.json();
                select.innerHTML = '<option value="">请选择输出配置</option>' + transports.map(t =>
                    `<option value="${t.id}">${t.name} (${t.protocol}://${t.host}:${t.port})</option>`
                ).join('');
            } catch (e) {
                showToast('加载输出配置失败: ' + e.message, 'error');
            }
            renderSendtestHistory();
            updateSendtestLinecount();
        }

        function updateSendtestLinecount() {
            const text = document.getElementById('sendtest-logs').value;
            const lines = text.split('\n').filter(l => l.trim());
            document.getElementById('sendtest-linecount').textContent = `共 ${lines.length} 行`;
        }

        function setPresetLogs() {
            document.getElementById('sendtest-logs').value = [
                '192.168.1.100 - - [07/May/2026:10:30:15 +0800] "GET /index.html HTTP/1.1" 200 1234',
                '192.168.1.101 - - [07/May/2026:10:30:16 +0800] "POST /api/login HTTP/1.1" 401 256',
                '192.168.1.102 - - [07/May/2026:10:30:17 +0800] "GET /api/users HTTP/1.1" 200 567',
                'sshd[1234]: Failed password for root from 10.0.0.5 port 22 ssh2',
                'sshd[1234]: Accepted publickey for admin from 192.168.1.50 port 55678 ssh2',
                'kernel: [UFW BLOCK] IN=eth0 OUT= MAC=xx SRC=10.0.0.99 DST=192.168.1.100 PROTO=TCP SPT=443 DPT=8080',
                '<134>1 2026-05-07T10:30:20.000Z myhost app 1234 - [id@123] ERROR Application crashed: OutOfMemory',
            ].join('\n');
            updateSendtestLinecount();
            showToast('已加载预设日志', 'info');
        }

        async function testConnection() {
            const transportId = document.getElementById('sendtest-transport').value;
            if (!transportId) {
                showToast('请先选择输出配置', 'warning');
                return;
            }
            const statusEl = document.getElementById('sendtest-connection-status');
            statusEl.style.display = 'block';
            statusEl.innerHTML = '<span style="color: var(--text-muted);">测试中...</span>';

            try {
                const res = await fetch('/api/send-tasks/test-connection', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ transport_id: transportId })
                });
                const result = await res.json();
                if (result.success) {
                    statusEl.innerHTML = `<span style="color: var(--success);">✓ 连接成功 (${result.latency_ms}ms)</span>`;
                } else {
                    statusEl.innerHTML = `<span style="color: var(--danger);">✗ ${result.message}</span>`;
                }
            } catch (e) {
                statusEl.innerHTML = `<span style="color: var(--danger);">✗ 错误: ${e.message}</span>`;
            }
        }

        async function sendRawLogs() {
            const logsText = document.getElementById('sendtest-logs').value.trim();
            const transportId = document.getElementById('sendtest-transport').value;
            const frequency = parseInt(document.getElementById('sendtest-frequency').value) || 100;
            const repeat = parseInt(document.getElementById('sendtest-repeat').value) || 1;
            const repeatInterval = parseInt(document.getElementById('sendtest-repeat-interval').value) || 1;

            if (!logsText) {
                showToast('请输入要发送的原始日志', 'warning');
                document.getElementById('sendtest-logs').focus();
                return;
            }

            if (!transportId) {
                showToast('请选择输出配置', 'warning');
                return;
            }

            const logLines = logsText.split('\n').filter(l => l.trim());
            if (logLines.length === 0) {
                showToast('没有有效的日志内容', 'warning');
                return;
            }

            sendtestAbortController = new AbortController();
            const btnSend = document.getElementById('btn-send-raw');
            const btnCancel = document.getElementById('btn-cancel-send');
            const progressDiv = document.getElementById('sendtest-progress');
            const progressBar = document.getElementById('sendtest-progress-bar');
            const progressText = document.getElementById('sendtest-progress-text');
            const resultDiv = document.getElementById('sendtest-result');

            const originalText = btnSend.innerHTML;
            btnSend.disabled = true;
            btnSend.innerHTML = '⟳ 发送中...';
            btnCancel.style.display = 'inline-flex';
            resultDiv.style.display = 'none';
            progressDiv.style.display = 'block';
            progressBar.style.width = '0%';

            const totalExpected = logLines.length * repeat;

            try {
                const res = await fetch('/api/send-tasks/send-raw', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        logs: logLines,
                        transport_id: transportId,
                        frequency_per_second: frequency,
                        repeat_count: repeat,
                        repeat_interval: repeatInterval
                    }),
                    signal: sendtestAbortController.signal
                });

                if (!res.ok) {
                    const data = await res.json();
                    throw new Error(data.detail || `HTTP ${res.status}`);
                }

                const result = await res.json();

                progressBar.style.width = '100%';
                progressText.innerHTML = `<span>${result.sent}/${result.total}</span><span>100%</span>`;

                const resultContent = document.getElementById('sendtest-result-content');
                resultDiv.style.display = 'block';
                resultContent.innerHTML = `
                    <div style="display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 10px; margin-top: 8px;">
                        <div style="text-align: center; padding: 10px; background: var(--bg-secondary); border-radius: var(--radius);">
                            <div style="font-size: 1.3rem; font-weight: 700; color: var(--text-primary);">${result.total}</div>
                            <div style="font-size: 0.75rem; color: var(--text-muted);">总计</div>
                        </div>
                        <div style="text-align: center; padding: 10px; background: var(--bg-secondary); border-radius: var(--radius);">
                            <div style="font-size: 1.3rem; font-weight: 700; color: var(--success);">${result.sent}</div>
                            <div style="font-size: 0.75rem; color: var(--text-muted);">成功</div>
                        </div>
                        <div style="text-align: center; padding: 10px; background: var(--bg-secondary); border-radius: var(--radius);">
                            <div style="font-size: 1.3rem; font-weight: 700; color: var(--danger);">${result.failed}</div>
                            <div style="font-size: 0.75rem; color: var(--text-muted);">失败</div>
                        </div>
                        <div style="text-align: center; padding: 10px; background: var(--bg-secondary); border-radius: var(--radius);">
                            <div style="font-size: 1.3rem; font-weight: 700; color: var(--info);">${result.repeats || 1}</div>
                            <div style="font-size: 0.75rem; color: var(--text-muted);">重复</div>
                        </div>
                    </div>
                    <div style="margin-top: 8px; text-align: center; font-size: 0.8rem; color: var(--text-muted);">
                        输出配置: ${result.transport}
                    </div>
                `;

                addSendtestHistory({
                    time: new Date().toISOString(),
                    transport: result.transport,
                    total: result.total,
                    sent: result.sent,
                    failed: result.failed,
                    repeats: result.repeats || 1,
                });

                showToast(`发送完成: ${result.sent} 成功, ${result.failed} 失败`, result.failed > 0 ? 'warning' : 'success');
            } catch (e) {
                if (e.name === 'AbortError') {
                    showToast('发送已中止', 'warning');
                    progressText.innerHTML = `<span style="color: var(--warning);">已中止</span>`;
                } else {
                    showToast('发送失败: ' + e.message, 'error');
                    progressText.innerHTML = `<span style="color: var(--danger);">发送失败</span>`;
                }
            } finally {
                btnSend.disabled = false;
                btnSend.innerHTML = originalText;
                btnCancel.style.display = 'none';
                sendtestAbortController = null;
            }
        }

        function cancelSend() {
            if (sendtestAbortController) {
                sendtestAbortController.abort();
            }
        }

        function addSendtestHistory(record) {
            sendtestHistory.unshift({ ...record, id: Date.now() });
            if (sendtestHistory.length > 50) sendtestHistory.length = 50;
            renderSendtestHistory();
        }

        function renderSendtestHistory() {
            const container = document.getElementById('sendtest-history');
            if (sendtestHistory.length === 0) {
                container.innerHTML = '<div class="empty-state" style="padding: 24px; font-size: 0.85rem;">暂无发送记录</div>';
                return;
            }
            container.innerHTML = sendtestHistory.map(r => `
                <div style="display: flex; align-items: center; gap: 12px; padding: 8px 12px; border-bottom: 1px solid var(--border-color); font-size: 0.8rem;">
                    <span style="color: var(--text-muted); flex-shrink: 0;">${new Date(r.time).toLocaleTimeString()}</span>
                    <span style="color: var(--text-secondary); flex: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">${r.transport}</span>
                    <span style="color: var(--text-primary); font-weight: 500;">总:${r.total}</span>
                    <span style="color: var(--success);">✓${r.sent}</span>
                    ${r.failed > 0 ? `<span style="color: var(--danger);">✗${r.failed}</span>` : ''}
                    ${r.repeats > 1 ? `<span style="color: var(--info);">x${r.repeats}</span>` : ''}
                </div>
            `).join('');
        }

        function openTemplateModal(template = null) {
            editingTemplateId = template?.id || null;
            document.getElementById('template-modal-title').textContent = template ? '编辑模板' : '新建模板';
            document.getElementById('template-name').value = template?.name || '';
            document.getElementById('template-log-type').value = template?.log_type || 'syslog';
            document.getElementById('template-device-type').value = template?.device_type || 'firewall';
            document.getElementById('template-level').value = template?.level || 'INFO';
            document.getElementById('template-description').value = template?.description || '';
            document.getElementById('template-content').value = template?.template || '';
            document.getElementById('template-modal').classList.add('active');
        }

        function closeTemplateModal() {
            document.getElementById('template-modal').classList.remove('active');
            editingTemplateId = null;
        }

        function validatePlaceholders() {
            const content = document.getElementById('template-content').value;
            const validatorDiv = document.getElementById('placeholder-validation');
            if (!validatorDiv) return;

            const knownPlaceholders = [
                'timestamp', 'timestamp_syslog', 'timestamp_mysql', 'unix_timestamp',
                'hostname', 'ip', 'internal_ip', 'external_ip', 'attacker_ip',
                'mac', 'user', 'process', 'app', 'service', 'action', 'status',
                'level', 'error_message', 'device_action', 'attack_type',
                'random_num', 'random_str', 'random_float', 'random_int_1_100',
                'random_int_1_1000', 'random_int_1_10000', 'random_int_1_100000',
                'random_int_100_999', 'random_int_1000_65535', 'random_int_10000_99999',
                'random_int_100_99999', 'random_int_100_999999',
                'http_method', 'http_path', 'http_request', 'http_referer', 'http_status',
                'user_agent', 'realistic_http_status',
                'sql_query', 'sql_table', 'sql_column',
                'uuid', 'trace_id', 'session_id', 'span_id',
            ];

            const matches = content.match(/\{[\w_]+\}/g);
            if (!matches) {
                validatorDiv.style.display = 'none';
                return;
            }

            const found = matches.map(m => m.slice(1, -1));
            const known = [];
            const unknown = [];
            found.forEach(f => {
                if (knownPlaceholders.includes(f)) {
                    if (!known.includes(f)) known.push(f);
                } else {
                    if (!unknown.includes(f)) unknown.push(f);
                }
            });

            let html = '';
            if (known.length) {
                html += `<span>✅ 有效占位符 ${known.length} 个:</span>`;
                known.forEach(k => { html += `<span class="placeholder-tag known">{${k}}</span>`; });
            }
            if (unknown.length) {
                html += `<span style="margin-left:8px;">⚠️ 未识别占位符 ${unknown.length} 个:</span>`;
                unknown.forEach(k => { html += `<span class="placeholder-tag unknown">{${k}}</span>`; });
            }
            if (known.length && unknown.length) {
                html += `<span style="margin-left:auto;opacity:0.6;">${known.length + unknown.length} 个占位符</span>`;
            }

            validatorDiv.style.display = 'flex';
            validatorDiv.className = `placeholder-validator ${unknown.length ? (known.length ? 'warning' : 'invalid') : 'valid'}`;
            validatorDiv.innerHTML = html;
        }

        async function saveTemplate() {
            const data = {
                name: document.getElementById('template-name').value,
                log_type: document.getElementById('template-log-type').value,
                device_type: document.getElementById('template-device-type').value,
                level: document.getElementById('template-level').value,
                description: document.getElementById('template-description').value,
                template: document.getElementById('template-content').value,
                fields: {},
                enabled: true
            };
            if (!data.name || !data.template) {
                showToast('请填写名称和模板内容', 'warning');
                return;
            }
            try {
                const url = editingTemplateId ? `/api/logs/templates/${editingTemplateId}` : '/api/logs/templates';
                const method = editingTemplateId ? 'PUT' : 'POST';
                const res = await fetch(url, { method, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
                if (!res.ok) {
                    const error = await res.json();
                    throw new Error(error.detail || '保存失败');
                }
                await loadTemplates();
                closeTemplateModal();
                showToast('保存成功', 'success');
            } catch (e) {
                showToast('保存失败: ' + e.message, 'error');
            }
        }

        function editTemplate(id) {
            const t = templates.find(t => t.id === id);
            if (t) openTemplateModal(t);
        }

        async function deleteTemplate(id) {
            if (!(await showConfirm('确定删除此模板?'))) return;
            try {
                await fetch(`/api/logs/templates/${id}`, { method: 'DELETE' });
                await loadTemplates();
                showToast('删除成功', 'success');
            } catch (e) {
                showToast('删除失败: ' + e.message, 'error');
            }
        }

        function openTransportModal(transport = null) {
            editingTransportId = transport?.id || null;
            document.getElementById('transport-modal-title').textContent = transport ? '编辑配置' : '新建配置';
            document.getElementById('transport-name').value = transport?.name || '';
            document.getElementById('transport-protocol').value = transport?.protocol || 'udp';
            document.getElementById('transport-host').value = transport?.host || '127.0.0.1';
            document.getElementById('transport-port').value = transport?.port || 514;
            document.getElementById('transport-timeout').value = transport?.timeout || 10;
            document.getElementById('transport-buffer').value = transport?.buffer_size || 4096;
            document.getElementById('transport-modal').classList.add('active');
        }

        function closeTransportModal() {
            document.getElementById('transport-modal').classList.remove('active');
            editingTransportId = null;
        }

        async function saveTransport() {
            const data = {
                name: document.getElementById('transport-name').value,
                protocol: document.getElementById('transport-protocol').value,
                host: document.getElementById('transport-host').value,
                port: parseInt(document.getElementById('transport-port').value),
                timeout: parseInt(document.getElementById('transport-timeout').value),
                buffer_size: parseInt(document.getElementById('transport-buffer').value),
                enabled: true
            };
            if (!data.name || !data.host) {
                showToast('请填写名称和目标IP', 'warning');
                return;
            }
            try {
                const url = editingTransportId ? `/api/config/transports/${editingTransportId}` : '/api/config/transports';
                const method = editingTransportId ? 'PUT' : 'POST';
                const res = await fetch(url, { method, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
                if (!res.ok) {
                    const error = await res.json();
                    throw new Error(error.detail || `HTTP ${res.status}`);
                }
                await loadTransports();
                closeTransportModal();
                showToast('保存成功', 'success');
            } catch (e) {
                showToast('保存失败: ' + e.message, 'error');
            }
        }

        function editTransport(id) {
            const t = transports.find(t => t.id === id);
            if (t) openTransportModal(t);
        }

        async function deleteTransport(id) {
            if (!(await showConfirm('确定删除此配置?'))) return;
            try {
                await fetch(`/api/config/transports/${id}`, { method: 'DELETE' });
                await loadTransports();
                showToast('删除成功', 'success');
            } catch (e) {
                showToast('删除失败: ' + e.message, 'error');
            }
        }

        function openScheduleModal(schedule = null) {
            editingScheduleId = schedule?.id || null;
            document.getElementById('schedule-modal-title').textContent = schedule ? '编辑任务' : '新建定时任务';
            document.getElementById('schedule-name').value = schedule?.name || '';
            document.getElementById('schedule-template').value = schedule?.template_id || '';
            document.getElementById('schedule-transport').value = schedule?.transport_id || '';
            document.getElementById('schedule-count').value = schedule?.count_per_run || 100;
            document.getElementById('schedule-interval').value = schedule?.interval_seconds || 60;
            document.getElementById('schedule-modal').classList.add('active');
        }

        function closeScheduleModal() {
            document.getElementById('schedule-modal').classList.remove('active');
            editingScheduleId = null;
        }


        async function saveSchedule() {
            const data = {
                name: document.getElementById('schedule-name').value,
                template_id: document.getElementById('schedule-template').value,
                transport_id: document.getElementById('schedule-transport').value,
                count_per_run: parseInt(document.getElementById('schedule-count').value) || 1,
                interval_seconds: parseInt(document.getElementById('schedule-interval').value) || 60
            };
            if (!data.name || !data.template_id || !data.transport_id) {
                showToast('请填写任务名称、模板和输出配置', 'warning');
                return;
            }
            try {
                const url = editingScheduleId ? `/api/scheduler/tasks/${editingScheduleId}` : '/api/scheduler/tasks';
                const method = editingScheduleId ? 'PUT' : 'POST';
                const res = await fetch(url, { method, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
                if (!res.ok) {
                    const error = await res.json();
                    throw new Error(error.detail || '保存失败');
                }
                await loadSchedules();
                closeScheduleModal();
                showToast('保存成功', 'success');
                await loadStats();
            } catch (e) {
                showToast('保存失败: ' + e.message, 'error');
            }
        }

        function editSchedule(id) {
            const s = schedules.find(s => s.id === id);
            if (s) openScheduleModal(s);
        }

        function toggleSidebar() {
            const sidebar = document.getElementById('sidebar');
            sidebar.classList.toggle('collapsed');
        }

        document.getElementById('send-transport-select').addEventListener('change', (e) => {
            selectedTransportId = e.target.value;
        });

        document.getElementById('send-type-filter').addEventListener('change', (e) => {
            sendTypeFilter = e.target.value;
            sendCurrentPage = 1;
            sendSelectedTemplateIds = []; // clear selection on filter change
            renderSendTemplates();
        });

        document.getElementById('send-device-filter').addEventListener('change', (e) => {
            sendDeviceFilter = e.target.value;
            sendCurrentPage = 1;
            sendSelectedTemplateIds = []; // clear selection on filter change
            renderSendTemplates();
        });

        document.getElementById('send-sort').addEventListener('change', () => {
            sendCurrentPage = 1;
            renderSendTemplates();
        });

        // Add listeners for test filters to clear selections
        document.getElementById('test-type-filter')?.addEventListener('change', () => {
            testSelectedTemplateIds = [];
        });
        document.getElementById('test-device-filter')?.addEventListener('change', () => {
            testSelectedTemplateIds = [];
        });
        document.getElementById('test-level-filter')?.addEventListener('change', () => {
            testSelectedTemplateIds = [];
        });

        const globalSearch = document.getElementById('global-search');
        const searchClear = document.getElementById('search-clear');
        const searchResultsCount = document.getElementById('search-results-count');
        let searchQuery = '';
        let searchTimeout = null;

        function updateSearchResultsCount(count) {
            if (searchQuery && count !== undefined) {
                searchResultsCount.textContent = `${count} 结果`;
                searchResultsCount.style.display = 'block';
            } else {
                searchResultsCount.style.display = 'none';
            }
        }

        globalSearch.addEventListener('input', (e) => {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                searchQuery = e.target.value.trim().toLowerCase();
                searchClear.style.display = searchQuery ? 'flex' : 'none';
                const currentView = document.querySelector('.tab-content.active')?.id;
                if (currentView === 'generate' || currentView === 'test') {
                    if (currentView === 'generate') {
                        const filtered = templates.filter(t => 
                            t.name.toLowerCase().includes(searchQuery) || 
                            t.description?.toLowerCase().includes(searchQuery)
                        );
                        updateSearchResultsCount(filtered.length);
                        renderSendTemplates();
                    } else if (currentView === 'test') {
                        const filtered = templates.filter(t => 
                            t.name.toLowerCase().includes(searchQuery) || 
                            t.description?.toLowerCase().includes(searchQuery)
                        );
                        updateSearchResultsCount(filtered.length);
                        renderTestFiltered();
                    }
                } else {
                    switchView('generate');
                    setTimeout(() => {
                        const templateTab = document.querySelector('.mode-tab[data-gen-mode="template"]');
                        if (templateTab && !templateTab.classList.contains('active')) {
                            templateTab.click();
                        } else {
                            const filtered = templates.filter(t => 
                                t.name.toLowerCase().includes(searchQuery) || 
                                t.description?.toLowerCase().includes(searchQuery)
                            );
                            updateSearchResultsCount(filtered.length);
                            renderSendTemplates();
                        }
                    }, 100);
                }
            }, 300);
        });
        globalSearch.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                globalSearch.value = '';
                searchQuery = '';
                searchClear.style.display = 'none';
                updateSearchResultsCount(0);
                const currentView = document.querySelector('.tab-content.active')?.id;
                if (currentView === 'generate') renderSendTemplates();
                else if (currentView === 'test') renderTestFiltered();
            }
        });
        searchClear.addEventListener('click', () => {
            globalSearch.value = '';
            searchQuery = '';
            searchClear.style.display = 'none';
            updateSearchResultsCount(0);
            const currentView = document.querySelector('.tab-content.active')?.id;
            if (currentView === 'generate') renderSendTemplates();
            else if (currentView === 'test') renderTestFiltered();
            globalSearch.focus();
        });

        document.getElementById('menu-toggle').addEventListener('click', toggleSidebar);

        document.querySelectorAll('.nav-item').forEach(btn => {
            btn.addEventListener('click', () => switchView(btn.dataset.view));
        });

        document.getElementById('btn-new-template').addEventListener('click', () => openTemplateModal());
        document.getElementById('btn-close-template-modal').addEventListener('click', closeTemplateModal);
        document.getElementById('btn-cancel-template').addEventListener('click', closeTemplateModal);
        document.getElementById('btn-save-template').addEventListener('click', saveTemplate);

        document.getElementById('btn-new-transport').addEventListener('click', () => openTransportModal());
        document.getElementById('btn-close-transport-modal').addEventListener('click', closeTransportModal);
        document.getElementById('btn-cancel-transport').addEventListener('click', closeTransportModal);
        document.getElementById('btn-save-transport').addEventListener('click', saveTransport);

        document.getElementById('btn-new-schedule').addEventListener('click', () => openScheduleModal());
        document.getElementById('btn-close-schedule-modal').addEventListener('click', closeScheduleModal);
        document.getElementById('btn-cancel-schedule').addEventListener('click', closeScheduleModal);
        document.getElementById('btn-save-schedule').addEventListener('click', saveSchedule);

        document.getElementById('btn-send-raw').addEventListener('click', sendRawLogs);
        document.getElementById('btn-cancel-send').addEventListener('click', cancelSend);
        document.getElementById('btn-test-connection').addEventListener('click', testConnection);
        document.getElementById('btn-preset-logs').addEventListener('click', setPresetLogs);
        document.getElementById('btn-clear-logs').addEventListener('click', () => {
            document.getElementById('sendtest-logs').value = '';
            updateSendtestLinecount();
        });
        document.getElementById('btn-clear-history').addEventListener('click', () => {
            sendtestHistory = [];
            renderSendtestHistory();
        });
        document.getElementById('sendtest-logs').addEventListener('input', updateSendtestLinecount);

        document.getElementById('btn-preview').addEventListener('click', previewLogs);
        document.getElementById('btn-send').addEventListener('click', sendLogs);
        document.getElementById('btn-start-test').addEventListener('click', startTest);
        document.getElementById('btn-search-history').addEventListener('click', () => loadHistory(1));
        document.getElementById('btn-export-history').addEventListener('click', exportHistory);

        document.getElementById('btn-module-gen').addEventListener('click', generateByModule);
        document.getElementById('btn-module-gen-send').addEventListener('click', generateAndSendByModule);
        document.getElementById('module-select').addEventListener('change', async (e) => {
            if (e.target.value) {
                selectedModuleCode = e.target.value;
                if (!moduleTemplatesData[selectedModuleCode]) {
                    await loadModuleDetail(selectedModuleCode);
                } else {
                    renderModuleDetail(moduleTemplatesData[selectedModuleCode]);
                }
            }
        });
        document.getElementById('category-select').addEventListener('change', (e) => {
            selectedCategory = e.target.value || null;
        });

        // 全局 Ripple 效果
        document.addEventListener('click', function (e) {
            const target = e.target.closest('.btn, .nav-item, .stat-card, .page-btn');
            if (!target) return;

            const rect = target.getBoundingClientRect();
            const ripple = document.createElement('span');
            ripple.className = 'ripple';
            ripple.style.left = `${e.clientX - rect.left}px`;
            ripple.style.top = `${e.clientY - rect.top}px`;
            target.appendChild(ripple);

            setTimeout(() => ripple.remove(), 600);
        });

        (function initTheme() {
            const saved = localStorage.getItem('theme');
            if (saved === 'light') {
                document.documentElement.setAttribute('data-theme', 'light');
            }
            document.getElementById('theme-toggle').addEventListener('click', () => {
                const el = document.documentElement;
                if (el.hasAttribute('data-theme')) {
                    el.removeAttribute('data-theme');
                    localStorage.setItem('theme', 'dark');
                } else {
                    el.setAttribute('data-theme', 'light');
                    localStorage.setItem('theme', 'light');
                }
            });
        })();

        window.addEventListener('resize', () => {
            const currentView = document.querySelector('.tab-content.active')?.id;
            if (currentView === 'generate') renderSendTemplates();
            else if (currentView === 'test') renderTestFiltered();
        });

        init();
    
