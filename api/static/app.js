// API Base URL
const API_BASE = 'http://localhost:8000/api/v1';

// Initialize Dashboard
async function initDashboard() {
    console.log('🚀 Initializing dashboard...');
    
    // Check API status
    await checkAPIStatus();
    
    // Load initial data
    await loadStats();
    await loadAttacks();
    await loadDevices();  // ✅ تحميل الأجهزة
    await updateDashboardCards();  // ✅ تحديث Dashboard cards
    
    // Auto-refresh every 5 seconds (للتحديث السريع)
    setInterval(async () => {
        await loadStats();
        await loadAttacks();
        await loadDevices();  // ✅ تحديث الأجهزة
        await updateDashboardCards();  // ✅ تحديث Dashboard cards
    }, 5000);
}

// Check API Status
async function checkAPIStatus() {
    try {
        const response = await fetch(`${API_BASE}/health`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        
        if (data.status === 'healthy') {
            // Update system health indicator
            const systemHealth = document.getElementById('systemHealth');
            if (systemHealth) {
                systemHealth.textContent = 'Optimal';
            }
            console.log('✅ API connected');
            return true;
        }
    } catch (error) {
        console.error('API connection failed:', error);
        const systemHealth = document.getElementById('systemHealth');
        if (systemHealth) {
            systemHealth.textContent = 'Offline';
        }
        return false;
    }
}

// Load Statistics
async function loadStats() {
    try {
        const response = await fetch(`${API_BASE}/stats`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        
        // Update threat counts (using new IDs from index.html)
        const byType = data.by_type || {};
        const totalDetections = data.total_detections || 0;
        
        // ✅ حفظ العناصر في متغيرات لتجنب استدعاء getElementById عدة مرات
        const criticalCountEl = document.getElementById('criticalCount');
        const mediumCountEl = document.getElementById('mediumCount');
        const lowCountEl = document.getElementById('lowCount');
        
        // Update threat counts in Active Threats card
        if (criticalCountEl) {
            criticalCountEl.textContent = byType.dos || 0;
        }
        if (mediumCountEl) {
            mediumCountEl.textContent = byType.probe || 0;
        }
        if (lowCountEl) {
            lowCountEl.textContent = byType.other || 0;
        }
        
        // Update threat chart if exists
        updateChart(data.by_type || {});
        
    } catch (error) {
        console.error('Failed to load stats:', error);
    }
}

// Update Attack Types Chart (for ECharts)
function updateChart(byType) {
    // Update ECharts threat chart if it exists
    const chartDom = document.getElementById('threatChart');
    if (!chartDom || !window.echarts) return;
    
    try {
        const chart = echarts.getInstanceByDom(chartDom);
        if (!chart) return;
        
        // Update chart data based on attacks detected
        const total = Object.values(byType).reduce((a, b) => a + b, 0);
        
        // Update chart option if needed
        // This will be handled by the existing chart initialization
    } catch (error) {
        console.error('Failed to update chart:', error);
    }
}

// Load Recent Attacks
async function loadAttacks() {
    try {
        const response = await fetch(`${API_BASE}/attacks?limit=10`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const attacks = await response.json();
        
        // Update alerts list (using new ID from index.html)
        const alertsList = document.getElementById('alertsList');
        if (!alertsList) {
            console.warn('alertsList element not found in DOM');
            return;
        }
        
        if (attacks.length === 0) {
            alertsList.innerHTML = '<div class="text-center text-gray-500 p-4">No alerts</div>';
            return;
        }
        
        // Use loadAlerts function for consistent formatting
        await loadAlerts();
        
    } catch (error) {
        console.error('Failed to load attacks:', error);
        const alertsList = document.getElementById('alertsList');
        if (alertsList) {
            alertsList.innerHTML = '<div class="text-center text-gray-500 p-4">Failed to load data</div>';
        }
    }
}

// Refresh Attacks
async function refreshAttacks() {
    const btn = event.target;
    btn.disabled = true;
    btn.textContent = '🔄 جاري التحديث...';
    
    await loadAttacks();
    await loadStats();
    
    btn.disabled = false;
    btn.textContent = '🔄 تحديث';
}

// Run Test
async function runTest() {
    const testType = document.getElementById('testType').value;
    const sampleCount = parseInt(document.getElementById('sampleCount').value);
    
    const btn = event.target;
    btn.disabled = true;
    btn.textContent = '⏳ جاري الاختبار...';
    
    const resultsDiv = document.getElementById('testResults');
    resultsDiv.innerHTML = '<div class="loading">جاري معالجة البيانات...</div>';
    resultsDiv.classList.add('show');
    
    try {
        // Generate sample data
        const samples = generateSampleData(testType, sampleCount);
        const metadata = samples.map((_, i) => ({
            source_ip: `192.168.1.${Math.floor(Math.random() * 255)}`,
            destination_ip: `10.0.0.${Math.floor(Math.random() * 255)}`,
            protocol: Math.random() > 0.5 ? 'tcp' : 'udp',
            port: Math.floor(Math.random() * 65535)
        }));
        
        // Send to API
        const response = await fetch(`${API_BASE}/detect`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                samples: samples,
                metadata: metadata
            })
        });
        
        const result = await response.json();
        
        // Display results
        displayTestResults(result);
        
        // Refresh dashboard
        await loadStats();
        await loadAttacks();
        
    } catch (error) {
        console.error('Test failed:', error);
        resultsDiv.innerHTML = `
            <div class="loading">❌ فشل الاختبار: ${error.message}</div>
        `;
    } finally {
        btn.disabled = false;
        btn.textContent = '▶️ تشغيل الاختبار';
    }
}

// Generate Sample Data
function generateSampleData(type, count) {
    const samples = [];
    for (let i = 0; i < count; i++) {
        const sample = [];
        for (let j = 0; j < 33; j++) {
            // Generate features based on type
            if (type === 'dos') {
                sample.push(Math.random() * 0.3 + 0.7); // High values
            } else if (type === 'probe') {
                sample.push(Math.random() * 0.5 + 0.3); // Medium values
            } else if (type === 'normal') {
                sample.push(Math.random() * 0.3); // Low values
            } else {
                sample.push(Math.random()); // Random
            }
        }
        samples.push(sample);
    }
    return samples;
}

// Display Test Results
function displayTestResults(result) {
    const resultsDiv = document.getElementById('testResults');
    
    const html = `
        <h3>📊 نتائج الاختبار</h3>
        <div class="result-summary">
            <div class="result-item">
                <h4>إجمالي العينات</h4>
                <p>${result.total_samples}</p>
            </div>
            <div class="result-item">
                <h4>هجمات مكتشفة</h4>
                <p style="color: #ef4444;">${result.attacks_detected}</p>
            </div>
            <div class="result-item">
                <h4>نسبة الكشف</h4>
                <p style="color: #f59e0b;">${result.detection_rate.toFixed(1)}%</p>
            </div>
            <div class="result-item">
                <h4>وقت المعالجة</h4>
                <p style="color: #10b981;">${result.processing_time.toFixed(3)}s</p>
            </div>
        </div>
        
        ${result.attacks.length > 0 ? `
            <h4>🚨 الهجمات المكتشفة:</h4>
            <div style="max-height: 300px; overflow-y: auto;">
                ${result.attacks.map(attack => `
                    <div class="attack-item" style="margin-bottom: 10px;">
                        <div class="attack-header">
                            <span class="attack-type ${attack.attack_type}">
                                ${getAttackIcon(attack.attack_type)} ${getAttackLabel(attack.attack_type)}
                            </span>
                            <span class="attack-confidence">${(attack.confidence * 100).toFixed(1)}%</span>
                        </div>
                        <div class="attack-details">
                            <div class="attack-detail">
                                <strong>درجة الشذوذ:</strong> 
                                <span>${attack.anomaly_score.toFixed(3)}</span>
                            </div>
                            ${attack.source_ip ? `
                                <div class="attack-detail">
                                    <strong>المصدر:</strong> 
                                    <span>${attack.source_ip}</span>
                                </div>
                            ` : ''}
                        </div>
                    </div>
                `).join('')}
            </div>
        ` : '<p style="text-align: center; color: #10b981; padding: 20px;">✅ لم يتم اكتشاف هجمات</p>'}
    `;
    
    resultsDiv.innerHTML = html;
}

// Helper Functions
function getAttackIcon(type) {
    const icons = {
        'dos': '🔥',
        'probe': '🔍',
        'r2l': '🚪',
        'u2r': '👑',
        'other': '❓',
        'normal': '✅'
    };
    return icons[type] || '❓';
}

function getAttackLabel(type) {
    const labels = {
        'dos': 'DoS Attack',
        'probe': 'Probe Attack',
        'r2l': 'R2L Attack',
        'u2r': 'U2R Attack',
        'other': 'Other',
        'normal': 'Normal'
    };
    return labels[type] || type;
}

function formatTime(timestamp) {
    const date = new Date(timestamp);
    return date.toLocaleString('ar-EG', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
}

// Load Network Traffic Data
async function loadNetworkTraffic() {
    try {
        // تحديث الإحصائيات من ترافك الشبكة
        await loadStats();
        
        // تحديث قائمة الهجمات
        await loadAttacks();
        
        // تحديث الأجهزة
        await loadDevices();
        
        // تحديث Dashboard cards
        updateDashboardCards();
        
    } catch (error) {
        console.error('Failed to load network traffic data:', error);
    }
}

// Load and Display IoT Devices
async function loadDevices() {
    try {
        const response = await fetch(`${API_BASE}/attacks?limit=100`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const attacks = await response.json();
        
        const deviceGrid = document.getElementById('deviceGrid');
        if (!deviceGrid) {
            console.warn('deviceGrid element not found in DOM');
            return;
        }
        
        // استخراج الأجهزة الفريدة من الهجمات
        const devicesMap = new Map();
        
        attacks.forEach(attack => {
            if (attack.device_name && attack.source_ip) {
                const deviceKey = attack.device_name;
                
                if (!devicesMap.has(deviceKey)) {
                    devicesMap.set(deviceKey, {
                        name: attack.device_name,
                        ip: attack.source_ip,
                        mac: attack.mac_address || 'N/A',
                        status: attack.attack_type === 'normal' ? 'green' : 
                               attack.confidence > 0.7 ? 'orange' : 'green',
                        lastSeen: attack.timestamp,
                        attackCount: 0,
                        attackType: attack.attack_type
                    });
                }
                
                // عد الهجمات لهذا الجهاز
                if (attack.attack_type !== 'normal') {
                    devicesMap.get(deviceKey).attackCount++;
                }
            }
        });
        
        // إذا لم توجد أجهزة، استخدم بيانات افتراضية للعرض
        if (devicesMap.size === 0) {
            deviceGrid.innerHTML = `
                <div class="col-span-full text-center text-gray-500 p-8">
                    <p>No devices detected yet</p>
                    <p class="text-sm mt-2">Send network traffic to see connected devices</p>
                </div>
            `;
            return;
        }
        
        // تحويل Map إلى Array وترتيبها
        const devices = Array.from(devicesMap.values()).slice(0, 8); // أول 8 أجهزة
        
        // عرض الأجهزة
        deviceGrid.innerHTML = devices.map(device => {
            // استخدام classes محددة (Tailwind يحتاج classes كاملة)
            const statusStyles = {
                'green': {
                    bg: 'bg-green-100',
                    icon: 'text-green-600',
                    dot: 'bg-green-500'
                },
                'orange': {
                    bg: 'bg-orange-100',
                    icon: 'text-orange-600',
                    dot: 'bg-orange-500'
                },
                'red': {
                    bg: 'bg-red-100',
                    icon: 'text-red-600',
                    dot: 'bg-red-500'
                }
            };
            
            const style = statusStyles[device.status] || statusStyles.green;
            
            // تحديد نوع الجهاز بناءً على الاسم
            let deviceIcon = 'ri-router-line';
            let deviceType = 'Network Device';
            let iconColor = 'text-blue-600';
            
            if (device.name.toLowerCase().includes('camera')) {
                deviceIcon = 'ri-camera-line';
                deviceType = 'Camera';
                iconColor = 'text-blue-600';
            } else if (device.name.toLowerCase().includes('sensor')) {
                deviceIcon = 'ri-temp-hot-line';
                deviceType = 'Sensor';
                iconColor = 'text-green-600';
            } else if (device.name.toLowerCase().includes('light') || device.name.toLowerCase().includes('controller')) {
                deviceIcon = 'ri-lightbulb-line';
                deviceType = 'Controller';
                iconColor = 'text-yellow-600';
            }
            
            const lastSeenDate = new Date(device.lastSeen);
            const timeAgo = getTimeAgo(lastSeenDate);
            
            return `
                <div class="border border-gray-200 rounded-lg p-4">
                    <div class="flex items-center justify-between mb-3">
                        <div class="w-8 h-8 ${style.bg} rounded-lg flex items-center justify-center">
                            <div class="w-4 h-4 flex items-center justify-center">
                                <i class="${deviceIcon} ${iconColor}"></i>
                            </div>
                        </div>
                        <div class="w-3 h-3 ${style.dot} rounded-full"></div>
                    </div>
                    <h4 class="font-medium text-gray-900 mb-1">${device.name}</h4>
                    <p class="text-sm text-gray-600 mb-2">${deviceType}</p>
                    <div class="text-xs text-gray-500 mb-3 space-y-1">
                        <div><strong>IP:</strong> ${device.ip}</div>
                        <div><strong>MAC:</strong> ${device.mac}</div>
                        <div><strong>Last seen:</strong> ${timeAgo}</div>
                        ${device.attackCount > 0 ? `
                            <div class="text-red-600"><strong>Attacks:</strong> ${device.attackCount}</div>
                        ` : ''}
                    </div>
                    <div class="flex space-x-2">
                        <button onclick="inspectDevice('${device.name}')" 
                            class="flex-1 bg-gray-100 text-gray-700 px-3 py-1 rounded text-xs font-medium hover:bg-gray-200">
                            Inspect
                        </button>
                        ${device.attackCount > 0 ? `
                            <button onclick="isolateDevice('${device.name}')" 
                                class="flex-1 bg-red-100 text-red-700 px-3 py-1 rounded text-xs font-medium hover:bg-red-200">
                                Isolate
                            </button>
                        ` : `
                            <button onclick="updateDevice('${device.name}')" 
                                class="flex-1 bg-orange-100 text-orange-700 px-3 py-1 rounded text-xs font-medium hover:bg-orange-200">
                                Update
                            </button>
                        `}
                    </div>
                </div>
            `;
        }).join('');
        
    } catch (error) {
        console.error('Failed to load devices:', error);
        const deviceGrid = document.getElementById('deviceGrid');
        if (deviceGrid) {
            deviceGrid.innerHTML = `
                <div class="col-span-full text-center text-gray-500 p-4">
                    Failed to load devices
                </div>
            `;
        }
    }
}

// Helper function for time ago
function getTimeAgo(date) {
    const seconds = Math.floor((new Date() - date) / 1000);
    
    if (seconds < 60) return 'Just now';
    if (seconds < 3600) return `${Math.floor(seconds / 60)} min ago`;
    if (seconds < 86400) return `${Math.floor(seconds / 3600)} hours ago`;
    return `${Math.floor(seconds / 86400)} days ago`;
}

// Device action functions
function inspectDevice(deviceName) {
    console.log('Inspecting device:', deviceName);
    // يمكن إضافة وظيفة للتحقق من الجهاز
    alert(`Inspecting device: ${deviceName}`);
}

function isolateDevice(deviceName) {
    console.log('Isolating device:', deviceName);
    // يمكن إضافة وظيفة لعزل الجهاز
    if (confirm(`Are you sure you want to isolate ${deviceName}?`)) {
        alert(`Device ${deviceName} has been isolated`);
    }
}

function updateDevice(deviceName) {
    console.log('Updating device:', deviceName);
    // يمكن إضافة وظيفة لتحديث الجهاز
    alert(`Updating device: ${deviceName}`);
}

// Update Dashboard Cards with Real Data
async function updateDashboardCards() {
    try {
        const response = await fetch(`${API_BASE}/stats`);
        const data = await response.json();
        
        // Update Threat Level
        const totalDetections = data.total_detections || 0;
        const threatLevelEl = document.getElementById('threatLevel');
        const threatBarEl = document.getElementById('threatBar');
        
        // ✅ التحقق من وجود العناصر قبل الوصول إليها
        if (threatLevelEl && threatBarEl) {
            if (totalDetections === 0) {
                threatLevelEl.textContent = 'LOW';
                threatLevelEl.className = 'text-3xl font-bold text-green-500 mb-2';
                threatBarEl.className = 'bg-green-500 rounded-full h-2 w-1/4';
            } else if (totalDetections < 10) {
                threatLevelEl.textContent = 'MEDIUM';
                threatLevelEl.className = 'text-3xl font-bold text-orange-500 mb-2';
                threatBarEl.className = 'bg-orange-500 rounded-full h-2 w-2/4';
            } else {
                threatLevelEl.textContent = 'HIGH';
                threatLevelEl.className = 'text-3xl font-bold text-red-500 mb-2';
                threatBarEl.className = 'bg-red-500 rounded-full h-2 w-3/4';
            }
        }
        
        // Update Threat Counts
        const byType = data.by_type || {};
        const criticalCount = document.getElementById('criticalCount');
        const mediumCount = document.getElementById('mediumCount');
        const lowCount = document.getElementById('lowCount');
        
        if (criticalCount) criticalCount.textContent = byType.dos || 0;
        if (mediumCount) mediumCount.textContent = byType.probe || 0;
        if (lowCount) lowCount.textContent = byType.other || 0;
        
        // Update Uptime (fake calculation)
        const uptimeValue = document.getElementById('uptimeValue');
        if (uptimeValue) {
            const uptime = 100 - (totalDetections * 0.1);
            uptimeValue.textContent = `${Math.max(95, uptime).toFixed(1)}%`;
        }
        
        // Update Last Updated
        const lastUpdated = document.getElementById('lastUpdated');
        if (lastUpdated) {
            const now = new Date();
            lastUpdated.textContent = `Last updated: ${now.toLocaleTimeString()}`;
        }
        
    } catch (error) {
        console.error('Failed to update dashboard cards:', error);
    }
}

// Load Alerts from API
async function loadAlerts() {
    try {
        const response = await fetch(`${API_BASE}/attacks?limit=10`);
        const attacks = await response.json();
        
        const alertsList = document.getElementById('alertsList');
        if (!alertsList) return;
        
        if (attacks.length === 0) {
            alertsList.innerHTML = '<div class="text-center text-gray-500 p-4">No alerts</div>';
            return;
        }
        
        alertsList.innerHTML = attacks.map(attack => {
            const severity = attack.confidence > 0.9 ? 'red' : 
                           attack.confidence > 0.7 ? 'orange' : 'yellow';
            const severityLabels = {
                'red': 'Critical',
                'orange': 'Medium',
                'yellow': 'Low'
            };
            
            // استخدام classes محددة (Tailwind يحتاج classes كاملة)
            const classes = {
                'red': {
                    border: 'border-red-500',
                    bg: 'bg-red-50',
                    text: 'text-red-900',
                    textLight: 'text-red-700',
                    textXLight: 'text-red-600',
                    btn: 'bg-red-600',
                    btnLight: 'bg-red-100',
                    btnText: 'text-red-700'
                },
                'orange': {
                    border: 'border-orange-500',
                    bg: 'bg-orange-50',
                    text: 'text-orange-900',
                    textLight: 'text-orange-700',
                    textXLight: 'text-orange-600',
                    btn: 'bg-orange-600',
                    btnLight: 'bg-orange-100',
                    btnText: 'text-orange-700'
                },
                'yellow': {
                    border: 'border-yellow-500',
                    bg: 'bg-yellow-50',
                    text: 'text-yellow-900',
                    textLight: 'text-yellow-700',
                    textXLight: 'text-yellow-600',
                    btn: 'bg-yellow-600',
                    btnLight: 'bg-yellow-100',
                    btnText: 'text-yellow-700'
                }
            };
            
            const style = classes[severity];
            
            return `
                <div class="border-l-4 ${style.border} ${style.bg} p-4 rounded-r-lg">
                    <div class="flex items-start justify-between">
                        <div class="flex-1">
                            <div class="font-medium ${style.text} mb-1">
                                ${severityLabels[severity]}: ${attack.attack_type.toUpperCase()} Attack Detected
                            </div>
                            <div class="text-sm ${style.textLight} mb-2">
                                ${attack.source_ip ? `Source: ${attack.source_ip}` : 'Unknown source'}
                                ${attack.device_name ? ` | Device: ${attack.device_name}` : ''}
                            </div>
                            <div class="text-xs ${style.textXLight} mb-1">
                                Confidence: ${(attack.confidence * 100).toFixed(1)}%
                            </div>
                            <div class="text-xs ${style.textXLight}">
                                ${formatTime(attack.timestamp)}
                            </div>
                        </div>
                    </div>
                    <div class="flex space-x-2 mt-3">
                        <button onclick="investigateAttack('${attack.attack_id}')" 
                            class="${style.btn} text-white px-3 py-1 rounded text-xs font-medium hover:opacity-90">
                            Investigate
                        </button>
                        <button onclick="dismissAlert('${attack.attack_id}')" 
                            class="${style.btnLight} ${style.btnText} px-3 py-1 rounded text-xs font-medium hover:opacity-90">
                            Dismiss
                        </button>
                    </div>
                </div>
            `;
        }).join('');
        
    } catch (error) {
        console.error('Failed to load alerts:', error);
        const alertsList = document.getElementById('alertsList');
        if (alertsList) {
            alertsList.innerHTML = '<div class="text-center text-gray-500 p-4">Failed to load alerts</div>';
        }
    }
}

// Helper functions for buttons
function investigateAttack(attackId) {
    console.log('Investigating attack:', attackId);
    // يمكن إضافة وظيفة للتحقيق في الهجوم
    alert(`Investigating attack: ${attackId}`);
}

function dismissAlert(attackId) {
    console.log('Dismissing alert:', attackId);
    // يمكن إضافة وظيفة لإخفاء التنبيه
    const alertsList = document.getElementById('alertsList');
    if (alertsList) {
        // إزالة التنبيه من القائمة
        const alertElement = document.querySelector(`[data-attack-id="${attackId}"]`);
        if (alertElement) {
            alertElement.remove();
        }
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    initDashboard();
    
    // Load network traffic data every 5 seconds
    setInterval(async () => {
        await loadNetworkTraffic();
        await loadAlerts();
        await loadDevices();  // ✅ تحديث الأجهزة أيضاً
    }, 5000);
});
