#!/usr/bin/env python3
"""
Database UI - Web interface to view and manage PGMT database
"""

from flask import Flask, render_template_string, jsonify, request
import sqlite3
from datetime import datetime
from pathlib import Path
import json

app = Flask(__name__)
DB_PATH = Path(__file__).parent / "pgmt.db"

# HTML Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PGMT Database UI</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        .header {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }
        
        .header h1 {
            color: #333;
            margin-bottom: 10px;
        }
        
        .header p {
            color: #666;
            font-size: 14px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .stat-card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            text-align: center;
        }
        
        .stat-card .number {
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
            margin: 10px 0;
        }
        
        .stat-card .label {
            color: #666;
            font-size: 14px;
        }
        
        .tabs {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            background: white;
            padding: 10px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .tab-btn {
            padding: 10px 20px;
            border: none;
            background: #f0f0f0;
            color: #333;
            cursor: pointer;
            border-radius: 5px;
            font-weight: 500;
            transition: all 0.3s ease;
        }
        
        .tab-btn.active {
            background: #667eea;
            color: white;
        }
        
        .tab-btn:hover {
            background: #667eea;
            color: white;
        }
        
        .table-container {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            overflow-x: auto;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
        }
        
        th {
            background: #f5f5f5;
            padding: 12px;
            text-align: left;
            font-weight: 600;
            color: #333;
            border-bottom: 2px solid #e0e0e0;
        }
        
        td {
            padding: 12px;
            border-bottom: 1px solid #e0e0e0;
            color: #666;
        }
        
        tr:hover {
            background: #f9f9f9;
        }
        
        .badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }
        
        .badge.yes {
            background: #d4edda;
            color: #155724;
        }
        
        .badge.no {
            background: #f8d7da;
            color: #721c24;
        }
        
        .badge.pending {
            background: #fff3cd;
            color: #856404;
        }
        
        .badge.fixed {
            background: #d4edda;
            color: #155724;
        }
        
        .empty-state {
            text-align: center;
            padding: 40px;
            color: #999;
        }
        
        .empty-state svg {
            width: 80px;
            height: 80px;
            margin-bottom: 20px;
            opacity: 0.5;
        }
        
        .actions {
            margin-bottom: 20px;
        }
        
        .btn {
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-weight: 500;
            transition: all 0.3s ease;
        }
        
        .btn-danger {
            background: #dc3545;
            color: white;
        }
        
        .btn-danger:hover {
            background: #c82333;
        }
        
        .btn-primary {
            background: #667eea;
            color: white;
        }
        
        .btn-primary:hover {
            background: #5568d3;
        }
        
        .alert {
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
        }
        
        .alert-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .alert-danger {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .loading {
            text-align: center;
            padding: 40px;
            color: #667eea;
        }
        
        .tab-content {
            display: none;
        }
        
        .tab-content.active {
            display: block;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            color: white;
            margin-top: 30px;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 PGMT Database Management</h1>
            <p>Real-time database viewer and manager</p>
        </div>
        
        <div class="stats-grid" id="statsGrid">
            <div class="stat-card">
                <div class="label">👥 Total Users</div>
                <div class="number" id="userCount">0</div>
            </div>
            <div class="stat-card">
                <div class="label">🍽️ Total Meals</div>
                <div class="number" id="mealCount">0</div>
            </div>
            <div class="stat-card">
                <div class="label">🔧 Service Requests</div>
                <div class="number" id="requestCount">0</div>
            </div>
            <div class="stat-card">
                <div class="label">📅 Eating Today</div>
                <div class="number" id="eatingToday">0</div>
            </div>
        </div>
        
        <div class="actions">
            <button class="btn btn-primary" onclick="refreshData()">🔄 Refresh</button>
            <button class="btn btn-danger" onclick="clearDatabase()">⚠️ Clear Database</button>
        </div>
        
        <div id="alertContainer"></div>
        
        <div class="tabs">
            <button class="tab-btn active" onclick="switchTab('users')">👥 Users</button>
            <button class="tab-btn" onclick="switchTab('meals')">🍽️ Meals</button>
            <button class="tab-btn" onclick="switchTab('requests')">🔧 Requests</button>
        </div>
        
        <div id="users" class="tab-content active">
            <div class="table-container">
                <table id="usersTable">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>Phone</th>
                            <th>Aadhar</th>
                            <th>Admin</th>
                            <th>Created</th>
                        </tr>
                    </thead>
                    <tbody id="usersBody">
                        <tr>
                            <td colspan="6" class="empty-state">Loading...</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
        
        <div id="meals" class="tab-content">
            <div class="table-container">
                <table id="mealsTable">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>User ID</th>
                            <th>Meal Type</th>
                            <th>Date</th>
                            <th>Eating</th>
                            <th>Type</th>
                            <th>Created</th>
                        </tr>
                    </thead>
                    <tbody id="mealsBody">
                        <tr>
                            <td colspan="7" class="empty-state">Loading...</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
        
        <div id="requests" class="tab-content">
            <div class="table-container">
                <table id="requestsTable">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>User ID</th>
                            <th>Issue</th>
                            <th>Status</th>
                            <th>Created</th>
                            <th>Resolved</th>
                        </tr>
                    </thead>
                    <tbody id="requestsBody">
                        <tr>
                            <td colspan="6" class="empty-state">Loading...</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
        
        <div class="footer">
            💡 Database: pgmt.db | Last updated: <span id="lastUpdate">Never</span>
        </div>
    </div>
    
    <script>
        function switchTab(tabName) {
            // Hide all tabs
            document.querySelectorAll('.tab-content').forEach(tab => {
                tab.classList.remove('active');
            });
            document.querySelectorAll('.tab-btn').forEach(btn => {
                btn.classList.remove('active');
            });
            
            // Show selected tab
            document.getElementById(tabName).classList.add('active');
            event.target.classList.add('active');
        }
        
        function showAlert(message, type) {
            const alertContainer = document.getElementById('alertContainer');
            const alert = document.createElement('div');
            alert.className = `alert alert-${type}`;
            alert.textContent = message;
            alertContainer.innerHTML = '';
            alertContainer.appendChild(alert);
            
            setTimeout(() => {
                alert.remove();
            }, 5000);
        }
        
        function refreshData() {
            fetch('/api/stats')
                .then(r => r.json())
                .then(data => {
                    document.getElementById('userCount').textContent = data.users;
                    document.getElementById('mealCount').textContent = data.meals;
                    document.getElementById('requestCount').textContent = data.requests;
                    document.getElementById('eatingToday').textContent = data.eating_today;
                    document.getElementById('lastUpdate').textContent = new Date().toLocaleTimeString();
                });
            
            fetch('/api/users')
                .then(r => r.json())
                .then(data => loadUsers(data));
            
            fetch('/api/meals')
                .then(r => r.json())
                .then(data => loadMeals(data));
            
            fetch('/api/requests')
                .then(r => r.json())
                .then(data => loadRequests(data));
        }
        
        function loadUsers(users) {
            const tbody = document.getElementById('usersBody');
            if (users.length === 0) {
                tbody.innerHTML = '<tr><td colspan="6" class="empty-state">No users found</td></tr>';
                return;
            }
            
            tbody.innerHTML = users.map(u => `
                <tr>
                    <td>${u.id}</td>
                    <td>${u.name}</td>
                    <td>${u.phone}</td>
                    <td>****${u.aadhar.slice(-4)}</td>
                    <td><span class="badge ${u.is_admin ? 'yes' : 'no'}">${u.is_admin ? 'Yes' : 'No'}</span></td>
                    <td>${u.created_at.substring(0, 19)}</td>
                </tr>
            `).join('');
        }
        
        function loadMeals(meals) {
            const tbody = document.getElementById('mealsBody');
            if (meals.length === 0) {
                tbody.innerHTML = '<tr><td colspan="7" class="empty-state">No meals found</td></tr>';
                return;
            }
            
            tbody.innerHTML = meals.map(m => `
                <tr>
                    <td>${m.id}</td>
                    <td>${m.user_id}</td>
                    <td>${m.meal_type}</td>
                    <td>${m.date}</td>
                    <td><span class="badge ${m.is_eating ? 'yes' : 'no'}">${m.is_eating ? 'Yes' : 'No'}</span></td>
                    <td>${m.veg_non_veg}</td>
                    <td>${m.created_at.substring(0, 19)}</td>
                </tr>
            `).join('');
        }
        
        function loadRequests(requests) {
            const tbody = document.getElementById('requestsBody');
            if (requests.length === 0) {
                tbody.innerHTML = '<tr><td colspan="6" class="empty-state">No requests found</td></tr>';
                return;
            }
            
            tbody.innerHTML = requests.map(r => `
                <tr>
                    <td>${r.id}</td>
                    <td>${r.user_id}</td>
                    <td>${r.issue.substring(0, 50)}${r.issue.length > 50 ? '...' : ''}</td>
                    <td><span class="badge ${r.status === 'Pending' ? 'pending' : 'fixed'}">${r.status}</span></td>
                    <td>${r.created_at.substring(0, 19)}</td>
                    <td>${r.resolved_at ? r.resolved_at.substring(0, 19) : 'Pending'}</td>
                </tr>
            `).join('');
        }
        
        function clearDatabase() {
            if (confirm('⚠️ Are you SURE you want to delete ALL data? This cannot be undone!')) {
                if (confirm('This will delete all users, meals, and service requests. Type "YES" to confirm.')) {
                    fetch('/api/clear', { method: 'POST' })
                        .then(r => r.json())
                        .then(data => {
                            if (data.success) {
                                showAlert('✅ All data cleared!', 'success');
                                setTimeout(() => refreshData(), 1000);
                            } else {
                                showAlert('❌ Error: ' + data.error, 'danger');
                            }
                        });
                }
            }
        }
        
        // Load data on page load
        refreshData();
        
        // Auto-refresh every 10 seconds
        setInterval(refreshData, 10000);
    </script>
</body>
</html>
"""

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/stats')
def get_stats():
    """Get database statistics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM users")
    users = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM meals")
    meals = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM service_requests")
    requests = cursor.fetchone()[0]
    
    from datetime import date
    today = date.today().isoformat()
    cursor.execute("SELECT COUNT(*) FROM meals WHERE date = ? AND is_eating = 1", (today,))
    eating_today = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'users': users,
        'meals': meals,
        'requests': requests,
        'eating_today': eating_today
    })

@app.route('/api/users')
def get_users():
    """Get all users"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    return jsonify([dict(row) for row in rows])

@app.route('/api/meals')
def get_meals():
    """Get all meals"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM meals ORDER BY date DESC, id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    return jsonify([dict(row) for row in rows])

@app.route('/api/requests')
def get_requests():
    """Get all service requests"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM service_requests ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    return jsonify([dict(row) for row in rows])

@app.route('/api/clear', methods=['POST'])
def clear_data():
    """Clear all data"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM meals")
        cursor.execute("DELETE FROM service_requests")
        cursor.execute("DELETE FROM users")
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("""
╔════════════════════════════════════════════════════════════════╗
║              PGMT Database UI - Starting...                    ║
╚════════════════════════════════════════════════════════════════╝

🌐 Open your browser and go to: http://localhost:5000

Features:
  ✓ View all users, meals, and service requests
  ✓ Real-time statistics
  ✓ Auto-refresh every 10 seconds
  ✓ Beautiful UI with charts
  ✓ Clear database option

Press Ctrl+C to stop the server.
""")
    app.run(debug=True, port=5000)
