function escapeHtml(value) {
    return String(value ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
}

async function apiFetch(url, options = {}) {
    const res = await fetch(url, {
        ...options,
        headers: {
            ...(options.body ? { 'Content-Type': 'application/json' } : {}),
            ...(options.headers || {})
        }
    });
    let data = null;
    const contentType = res.headers.get('content-type') || '';
    if (contentType.includes('application/json')) {
        data = await res.json();
    } else {
        data = await res.text();
    }
    if (!res.ok) {
        const detail = Array.isArray(data?.details)
            ? data.details.map(item => item.msg || item.message || JSON.stringify(item)).join(', ')
            : Array.isArray(data?.detail)
                ? data.detail.map(item => item.msg).join(', ')
                : (data?.error || data?.detail || `HTTP ${res.status}`);
        throw new Error(detail);
    }
    return data;
}
