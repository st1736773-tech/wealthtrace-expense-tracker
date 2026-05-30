import os
from flask import Flask, render_template, redirect, url_for, request, flash, send_file
from models import db, User, Transaction, Reminder
from ai_engine import FinanceAIEngine
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from datetime import datetime
import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

app = Flask(__name__)
app.config['SECRET_KEY'] = 'fintech-super-secret-key-9988'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- ROUTING LOGIC ---

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(email=email).first() or User.query.filter_by(username=username).first():
            flash('User profile credentials already exist.', 'danger')
            return redirect(url_for('signup'))
        
        new_user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password, method='scrypt')
        )
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return redirect(url_for('dashboard'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid verification credentials provided.', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    transactions = Transaction.query.filter_by(user_id=current_user.id).order_by(Transaction.date.desc()).all()
    reminders = Reminder.query.filter_by(user_id=current_user.id, is_paid=False).order_by(Reminder.due_date.asc()).all()
    
    # Financial Analytics Calculations
    income = sum(t.amount for t in transactions if t.type == 'income')
    expense = sum(t.amount for t in transactions if t.type == 'expense')
    balance = income - expense
    savings_pct = round(((income - expense) / income * 100), 1) if income > 0 else 0
    
    # Category Breakdowns (Chart payload optimization)
    cat_data = {}
    for t in transactions:
        if t.type == 'expense':
            cat_data[t.category] = cat_data.get(t.category, 0) + t.amount

    ai_insights = FinanceAIEngine.generate_insights(current_user, transactions, reminders)

    return render_template(
        'dashboard.html',
        balance=balance, income=income, expense=expense, savings_pct=savings_pct,
        recent_transactions=transactions[:5], reminders=reminders[:4],
        cat_labels=list(cat_data.keys()), cat_values=list(cat_data.values()),
        ai=ai_insights
    )

@app.route('/transactions', methods=['GET', 'POST'])
@login_required
def transactions():
    if request.method == 'POST':
        # Add Operation
        action = request.form.get('action')
        if action == 'add':
            t_type = request.form.get('type')
            amount = float(request.form.get('amount'))
            category = request.form.get('category')
            date_str = request.form.get('date')
            desc = request.form.get('description')
            
            new_t = Transaction(
                user_id=current_user.id, type=t_type, amount=amount,
                category=category, date=datetime.strptime(date_str, '%Y-%m-%d').date(),
                description=desc
            )
            db.session.add(new_t)
            db.session.commit()
            flash('Transaction logged successfully.', 'success')
            
        elif action == 'delete':
            t_id = request.form.get('id')
            t = Transaction.query.get_or_400(t_id)
            if t.user_id == current_user.id:
                db.session.delete(t)
                db.session.commit()
                flash('Transaction tracking line removed.', 'success')
        return redirect(url_for('transactions'))

    # Filtering Operations via Query Parameters
    q_cat = request.args.get('category')
    q_type = request.args.get('type')
    
    query = Transaction.query.filter_by(user_id=current_user.id)
    if q_cat: query = query.filter_by(category=q_cat)
    if q_type: query = query.filter_by(type=q_type)
    
    all_transactions = query.order_by(Transaction.date.desc()).all()
    categories = ["Food", "Travel", "Shopping", "Bills", "Salary", "Freelancing", "Investments", "Entertainment"]
    return render_template('transactions.html', transactions=all_transactions, categories=categories)

@app.route('/reminders', methods=['POST'])
@login_required
def add_reminder():
    title = request.form.get('title')
    amount = float(request.form.get('amount'))
    category = request.form.get('category')
    due_date = request.form.get('due_date')
    
    rem = Reminder(
        user_id=current_user.id, title=title, amount=amount, category=category,
        due_date=datetime.strptime(due_date, '%Y-%m-%d').date()
    )
    db.session.add(rem)
    db.session.commit()
    return redirect(url_for('dashboard'))

@app.route('/reminders/pay/<int:id>')
@login_required
def pay_reminder(id):
    rem = Reminder.query.get_or_404(id)
    if rem.user_id == current_user.id:
        # Auto-transform into live transactions ledger balance logic
        t = Transaction(
            user_id=current_user.id, type='expense', amount=rem.amount,
            category=rem.category, date=datetime.today().date(), description=f"Paid: {rem.title}"
        )
        db.session.add(t)
        db.session.delete(rem)
        db.session.commit()
        flash('Bill tracking paid and converted to expense.', 'success')
    return redirect(url_for('dashboard'))

@app.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    if request.method == 'POST':
        current_user.currency = request.form.get('currency')
        current_user.monthly_budget = float(request.form.get('budget') or 0.0)
        
        password = request.form.get('password')
        if password:
            current_user.password_hash = generate_password_hash(password, method='scrypt')
            
        db.session.commit()
        flash('Account adjustments updated.', 'success')
        return redirect(url_for('settings'))
    return render_template('settings.html')

# --- DATA EXPORT SERVICES ---

@app.route('/export/excel')
@login_required
def export_excel():
    ts = Transaction.query.filter_by(user_id=current_user.id).all()
    data = [{ 'Date': t.date, 'Type': t.type, 'Category': t.category, 'Amount': t.amount, 'Description': t.description } for t in ts]
    df = pd.DataFrame(data)
    
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Ledger_Statements')
    output.seek(0)
    return send_file(output, download_name="Financial_Statement.xlsx", as_attachment=True)

@app.route('/export/pdf')
@login_required
def export_pdf():
    ts = Transaction.query.filter_by(user_id=current_user.id).all()
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []
    
    styles = getSampleStyleSheet()
    elements.append(Paragraph("<b>Fintech Wallet Statement Audit</b>", styles['Title']))
    elements.append(Spacer(1, 20))
    
    table_data = [["Date", "Type", "Category", "Amount"]]
    for t in ts:
        table_data.append([str(t.date), t.type.upper(), t.category, f"{current_user.currency}{t.amount}"])
        
    t = Table(table_data)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1e1e2f")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#f8f9fa")),
        ('GRID', (0,0), (-1,-1), 1, colors.HexColor("#dee2e6"))
    ]))
    elements.append(t)
    doc.build(elements)
    buffer.seek(0)
    return send_file(buffer, download_name="Financial_Statement.pdf", as_attachment=True)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)