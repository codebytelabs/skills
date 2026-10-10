// 基础 URL（同源）
const API_ROOT = window.location.origin;
const HEADERS = { 'Content-Type': 'application/json' };

// 存储/读取 API Key
function getApiKey() { return localStorage.getItem('apiKey'); }
function setApiKey(key) { localStorage.setItem('apiKey', key); }
function clearApiKey() { localStorage.removeItem('apiKey'); }

// 首次加载：检查是否有 API Key
document.addEventListener('DOMContentLoaded', () => {
  const key = getApiKey();
  if (key) {
    enableTabs(['predict', 'keys']);
    loadKeys();
  }
});

// 注册
document.getElementById('register-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const email = document.getElementById('reg-email').value.trim();
  const name = document.getElementById('reg-name').value.trim();
  const plan = document.getElementById('reg-plan').value;

  try {
    const res = await fetch(`${API_ROOT}/auth/register`, {
      method: 'POST',
      headers: HEADERS,
      body: JSON.stringify({ email, name, plan })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(JSON.stringify(data));
    // 保存 key
    setApiKey(data.api_key);
    enableTabs(['predict', 'keys']);
    showResult('注册成功！已保存 API Key。', 'reg-result');
    loadKeys();
  } catch (err) {
    showResult(`注册失败: ${err.message}`, 'reg-result');
  }
});

// 创建新 API Key
document.getElementById('create-key-btn').addEventListener('click', async () => {
  const key = getApiKey();
  if (!key) return enableTabs(['register']);
  try {
    const res = await fetch(`${API_ROOT}/auth/apikeys`, {
      method: 'POST',
      headers: { ...HEADERS, 'X-API-Key': key },
      body: '{}'
    });
    const data = await res.json();
    if (!res.ok) throw new Error(JSON.stringify(data));
    setApiKey(data.api_key); // 保持最新主 key
    loadKeys();
  } catch (err) {
    alert(`新建失败: ${err.message}`);
  }
});

// 撤销 API Key
function revokeKey(keyToRevoke) {
  if (!confirm('撤销后将无法使用该 Key，确定吗？')) return;
  const key = getApiKey();
  fetch(`${API_ROOT}/auth/apikeys/${encodeURIComponent(keyToRevoke)}`, {
    method: 'DELETE',
    headers: { 'X-API-Key': key }
  })
    .then(res => res.ok ? loadKeys() : res.json().then(d => Promise.reject(d)))
    .then(() => alert('已撤销'))
    .catch(err => alert(`撤销失败: ${err.message}`));
}

// 加载 Keys 列表
async function loadKeys() {
  const key = getApiKey();
  if (!key) return;
  try {
    const res = await fetch(`${API_ROOT}/auth/apikeys`, {
      headers: { 'X-API-Key': key }
    });
    const data = await res.json();
    if (!res.ok) throw new Error(JSON.stringify(data));
    const tbody = document.querySelector('#keys-table tbody');
    tbody.innerHTML = '';
    data.forEach(k => {
      const row = document.createElement('tr');
      row.innerHTML = `
        <td title="${k.api_key}" class="key-cell">${mask(k.api_key)}</td>
        <td>${k.plan}</td>
        <td>${new Date(k.created_at).toLocaleString()}</td>
        <td><button onclick="revokeKey('${k.api_key}')">撤销</button></td>
      `;
      tbody.appendChild(row);
    });
  } catch (err) {
    alert(`加载 Keys 失败: ${err.message}`);
  }
}

// 预测
document.getElementById('predict-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const symbol = document.getElementById('pred-asset').value;
  const horizon = parseInt(document.getElementById('pred-horizon').value, 10);
  const key = getApiKey();
  try {
    const res = await fetch(`${API_ROOT}/api/v1/predict`, {
      method: 'POST',
      headers: { 'X-API-Key': key, 'Content-Type': 'application/json' },
      body: JSON.stringify({ symbol, horizon })
    });
    const data = await res.json();
    if (!res.ok) {
      if (res.status === 403) throw new Error('配额不足或 API Key 无效');
      throw new Error(JSON.stringify(data));
    }
    renderPrediction(data);
  } catch (err) {
    alert(`预测失败: ${err.message}`);
  }
});

// 渲染预测结果 + 图表
function renderPrediction(data) {
  const container = document.getElementById('pred-output');
  container.innerHTML = `
    <div class="summary">
      <span class="badge">${data.signal}</span>
      <span>置信度: ${(data.confidence*100).toFixed(1)}%</span>
      <span>当前价格: $${data.current_price.toFixed(2)}</span>
    </div>
    <p>预测点: ${data.forecast.map(d => `$${d.toFixed(2)}`).join(', ')}</p>
  `;
  // 绘制图表（历史+预测）
  plotForecast(data);
}

function plotForecast(data) {
  const hist = data.historical || [];
  const dates = [...hist.map(d => d.date), ...data.future_dates];
  const prices = [...hist.map(d => d.price), ...data.forecast];
  const trace = {
    x: dates,
    y: prices,
    type: 'scatter',
    mode: 'lines',
    name: 'Price'
  };
  const layout = {
    title: `${data.symbol} 预测`,
    xaxis: { title: 'Date' },
    yaxis: { title: 'Price (USD)' }
  };
  Plotly.newPlot('chart-container', [trace], layout, {responsive: true});
}

// 辅助
function enableTabs(ids) {
  ids.forEach(id => document.getElementById(id).classList.remove('hidden'));
  ids.forEach(id => document.querySelector(`button[data-tab="${id}"]`).disabled = false);
}
function showResult(msg, el) { document.getElementById(el).textContent = msg; }
function mask(key) { return key.slice(0, 8) + '...' + key.slice(-4); }

// 切换标签页
document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const id = btn.dataset.tab;
    document.querySelectorAll('.card').forEach(c => c.classList.add('hidden'));
    document.getElementById(id).classList.remove('hidden');
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  });
});