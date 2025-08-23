// Dashboard state
let transactions = [];
let categories = [];
let charts = {};
let editingTransaction = null;
let deleteTransactionId = null;

// Initialize dashboard
document.addEventListener('DOMContentLoaded', async () => {
    try {
        await loadCategories();
        await loadTransactions();
        await loadAnalytics();
        setupEventListeners();
        setupFilters();
    } catch (error) {
        console.error('Error initializing dashboard:', error);
    }
});

// Load categories
async function loadCategories() {
    try {
        categories = await apiCall('/api/categories');
        populateCategorySelects();
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

// Load transactions
async function loadTransactions() {
    try {
        const transactionsContainer = document.getElementById('transactions-list');
        transactionsContainer.innerHTML = '<div class="loading">Loading transactions...</div>';
        
        transactions = await apiCall('/api/transactions');
        renderTransactions(transactions);
    } catch (error) {
        console.error('Error loading transactions:', error);
        document.getElementById('transactions-list').innerHTML = 
            '<div class="empty-state"><i class="fas fa-exclamation-triangle"></i><h3>Error loading transactions</h3></div>';
    }
}

// Load analytics data
async function loadAnalytics() {
    try {
        const analytics = await apiCall('/api/analytics');
        updateSummaryCards(analytics);
        updateCharts(analytics);
    } catch (error) {
        console.error('Error loading analytics:', error);
    }
}

// Render transactions
function renderTransactions(transactionsList) {
    const container = document.getElementById('transactions-list');
    
    if (transactionsList.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-receipt"></i>
                <h3>No transactions yet</h3>
                <p>Start by adding your first income or expense</p>
            </div>
        `;
        return;
    }
    
    container.innerHTML = transactionsList.map(transaction => `
        <div class="transaction-item">
            <div class="transaction-icon ${transaction.transaction_type}">
                <i class="fas fa-${transaction.transaction_type === 'income' ? 'arrow-up' : 'arrow-down'}"></i>
            </div>
            <div class="transaction-details">
                <div class="transaction-info">
                    <h4>${transaction.description || transaction.category.name}</h4>
                    <p style="color: ${transaction.category.color}">
                        <i class="fas fa-tag"></i> ${transaction.category.name}
                    </p>
                </div>
                <div class="transaction-meta">
                    <div class="transaction-amount ${transaction.transaction_type}">
                        ${transaction.transaction_type === 'income' ? '+' : '-'}${formatCurrency(transaction.amount)}
                    </div>
                    <div class="transaction-date">${formatDate(transaction.date)}</div>
                </div>
            </div>
            <div class="transaction-actions">
                <button class="action-btn edit" onclick="editTransaction(${transaction.id})" title="Edit">
                    <i class="fas fa-edit"></i>
                </button>
                <button class="action-btn delete" onclick="showDeleteModal(${transaction.id})" title="Delete">
                    <i class="fas fa-trash"></i>
                </button>
            </div>
        </div>
    `).join('');
}

// Update summary cards
function updateSummaryCards(analytics) {
    document.getElementById('total-income').textContent = formatCurrency(analytics.total_income);
    document.getElementById('total-expenses').textContent = formatCurrency(analytics.total_expenses);
    document.getElementById('net-balance').textContent = formatCurrency(analytics.net_income);
    
    // Update balance card color
    const balanceCard = document.querySelector('.summary-card.balance .card-content .amount');
    balanceCard.style.color = analytics.net_income >= 0 ? '#2ecc71' : '#e74c3c';
}

// Update charts
function updateCharts(analytics) {
    updateMonthlyChart(analytics.monthly_data);
    updateCategoryChart(analytics.category_data);
}

// Update monthly chart
function updateMonthlyChart(monthlyData) {
    const ctx = document.getElementById('monthly-chart').getContext('2d');
    
    if (charts.monthly) {
        charts.monthly.destroy();
    }
    
    const months = Object.keys(monthlyData).sort().slice(-6); // Last 6 months
    const incomeData = months.map(month => monthlyData[month]?.income || 0);
    const expenseData = months.map(month => monthlyData[month]?.expenses || 0);
    const labels = months.map(month => {
        const [year, monthNum] = month.split('-');
        return new Date(year, monthNum - 1).toLocaleDateString('en-US', { month: 'short', year: '2-digit' });
    });
    
    charts.monthly = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Income',
                data: incomeData,
                backgroundColor: 'rgba(46, 204, 113, 0.8)',
                borderColor: 'rgba(46, 204, 113, 1)',
                borderWidth: 1
            }, {
                label: 'Expenses',
                data: expenseData,
                backgroundColor: 'rgba(231, 76, 60, 0.8)',
                borderColor: 'rgba(231, 76, 60, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                }
            },
            plugins: {
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return context.dataset.label + ': ' + formatCurrency(context.parsed.y);
                        }
                    }
                }
            }
        }
    });
}

// Update category chart
function updateCategoryChart(categoryData) {
    const ctx = document.getElementById('category-chart').getContext('2d');
    
    if (charts.category) {
        charts.category.destroy();
    }
    
    const sortedCategories = Object.entries(categoryData)
        .sort(([,a], [,b]) => b - a)
        .slice(0, 8); // Top 8 categories
    
    if (sortedCategories.length === 0) {
        // Show empty state
        ctx.canvas.style.display = 'none';
        const container = ctx.canvas.parentElement;
        if (!container.querySelector('.empty-chart')) {
            const emptyDiv = document.createElement('div');
            emptyDiv.className = 'empty-chart';
            emptyDiv.innerHTML = '<p style="text-align: center; color: #666; padding: 2rem;">No expense data available</p>';
            container.appendChild(emptyDiv);
        }
        return;
    }
    
    ctx.canvas.style.display = 'block';
    const emptyChart = ctx.canvas.parentElement.querySelector('.empty-chart');
    if (emptyChart) emptyChart.remove();
    
    const labels = sortedCategories.map(([name]) => name);
    const data = sortedCategories.map(([,amount]) => amount);
    const colors = labels.map(name => {
        const category = categories.find(c => c.name === name);
        return category ? category.color : '#95a5a6';
    });
    
    charts.category = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: data,
                backgroundColor: colors,
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((context.parsed / total) * 100).toFixed(1);
                            return context.label + ': ' + formatCurrency(context.parsed) + ' (' + percentage + '%)';
                        }
                    }
                }
            }
        }
    });
}

// Populate category selects
function populateCategorySelects() {
    const categorySelect = document.getElementById('transaction-category');
    const filterSelect = document.getElementById('category-filter');
    
    // Clear existing options
    categorySelect.innerHTML = '';
    filterSelect.innerHTML = '<option value="all">All Categories</option>';
    
    categories.forEach(category => {
        const option = document.createElement('option');
        option.value = category.id;
        option.textContent = category.name;
        categorySelect.appendChild(option.cloneNode(true));
        
        const filterOption = document.createElement('option');
        filterOption.value = category.id;
        filterOption.textContent = category.name;
        filterSelect.appendChild(filterOption);
    });
}

// Setup event listeners
function setupEventListeners() {
    // Transaction form
    document.getElementById('transaction-form').addEventListener('submit', handleTransactionSubmit);
    
    // Set default date to today
    document.getElementById('transaction-date').valueAsDate = new Date();
}

// Setup filters
function setupFilters() {
    const typeFilter = document.getElementById('type-filter');
    const categoryFilter = document.getElementById('category-filter');
    
    typeFilter.addEventListener('change', applyFilters);
    categoryFilter.addEventListener('change', applyFilters);
}

// Apply filters
function applyFilters() {
    const typeFilter = document.getElementById('type-filter').value;
    const categoryFilter = document.getElementById('category-filter').value;
    
    let filteredTransactions = transactions;
    
    if (typeFilter !== 'all') {
        filteredTransactions = filteredTransactions.filter(t => t.transaction_type === typeFilter);
    }
    
    if (categoryFilter !== 'all') {
        filteredTransactions = filteredTransactions.filter(t => t.category.id == categoryFilter);
    }
    
    renderTransactions(filteredTransactions);
}

// Modal functions
function showAddTransactionModal() {
    editingTransaction = null;
    document.getElementById('modal-title').textContent = 'Add Transaction';
    document.getElementById('transaction-form').reset();
    document.getElementById('transaction-date').valueAsDate = new Date();
    document.getElementById('transaction-modal').classList.add('show');
}

function editTransaction(id) {
    editingTransaction = transactions.find(t => t.id === id);
    if (!editingTransaction) return;
    
    document.getElementById('modal-title').textContent = 'Edit Transaction';
    document.getElementById('transaction-type').value = editingTransaction.transaction_type;
    document.getElementById('transaction-amount').value = editingTransaction.amount;
    document.getElementById('transaction-category').value = editingTransaction.category.id;
    document.getElementById('transaction-date').value = editingTransaction.date.split('T')[0];
    document.getElementById('transaction-description').value = editingTransaction.description || '';
    document.getElementById('transaction-modal').classList.add('show');
}

function closeTransactionModal() {
    document.getElementById('transaction-modal').classList.remove('show');
    editingTransaction = null;
}

function showDeleteModal(id) {
    deleteTransactionId = id;
    document.getElementById('delete-modal').classList.add('show');
}

function closeDeleteModal() {
    document.getElementById('delete-modal').classList.remove('show');
    deleteTransactionId = null;
}

// Handle transaction form submission
async function handleTransactionSubmit(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData.entries());
    
    try {
        let result;
        if (editingTransaction) {
            result = await apiCall(`/api/transactions/${editingTransaction.id}`, {
                method: 'PUT',
                body: JSON.stringify(data)
            });
            showNotification('Transaction updated successfully!', 'success');
        } else {
            result = await apiCall('/api/transactions', {
                method: 'POST',
                body: JSON.stringify(data)
            });
            showNotification('Transaction added successfully!', 'success');
        }
        
        closeTransactionModal();
        await loadTransactions();
        await loadAnalytics();
        
    } catch (error) {
        console.error('Error saving transaction:', error);
    }
}

// Confirm delete
async function confirmDelete() {
    if (!deleteTransactionId) return;
    
    try {
        await apiCall(`/api/transactions/${deleteTransactionId}`, {
            method: 'DELETE'
        });
        
        showNotification('Transaction deleted successfully!', 'success');
        closeDeleteModal();
        await loadTransactions();
        await loadAnalytics();
        
    } catch (error) {
        console.error('Error deleting transaction:', error);
    }
}

// Close modals when clicking outside
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('modal')) {
        if (e.target.id === 'transaction-modal') {
            closeTransactionModal();
        } else if (e.target.id === 'delete-modal') {
            closeDeleteModal();
        }
    }
});

// Close modals with Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        closeTransactionModal();
        closeDeleteModal();
    }
});
