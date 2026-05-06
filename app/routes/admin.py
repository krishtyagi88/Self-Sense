from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import User, Book, Transaction
from datetime import datetime, timedelta
from sqlalchemy import func

bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    """Decorator to require admin access"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('You need admin privileges to access this page', 'danger')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/')
@login_required
@admin_required
def dashboard():
    """Admin dashboard with analytics"""
    # Statistics
    total_books = Book.query.count()
    total_users = User.query.filter_by(is_admin=False).count()
    active_loans = Transaction.query.filter_by(return_date=None).count()
    overdue_loans = Transaction.query.filter(
        Transaction.return_date.is_(None),
        Transaction.due_date < datetime.utcnow()
    ).count()
    
    # Recent transactions
    recent_transactions = Transaction.query.order_by(
        Transaction.issue_date.desc()
    ).limit(10).all()
    
    # Popular books
    popular_books = db.session.query(
        Book, func.count(Transaction.id).label('borrow_count')
    ).join(Transaction).group_by(Book.id).order_by(
        func.count(Transaction.id).desc()
    ).limit(5).all()
    
    # Books low on stock
    low_stock = Book.query.filter(Book.available_copies <= 1).all()
    
    return render_template('admin/dashboard.html',
                         total_books=total_books,
                         total_users=total_users,
                         active_loans=active_loans,
                         overdue_loans=overdue_loans,
                         recent_transactions=recent_transactions,
                         popular_books=popular_books,
                         low_stock=low_stock)

@bp.route('/books')
@login_required
@admin_required
def books():
    """Manage books"""
    books = Book.query.order_by(Book.title).all()
    return render_template('admin/books.html', books=books)

@bp.route('/books/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_book():
    """Add new book"""
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        category = request.form.get('category')
        description = request.form.get('description')
        isbn = request.form.get('isbn')
        total_copies = int(request.form.get('total_copies', 1))
        
        book = Book(
            title=title,
            author=author,
            category=category,
            description=description,
            isbn=isbn,
            total_copies=total_copies,
            available_copies=total_copies
        )
        
        db.session.add(book)
        db.session.commit()
        
        flash(f'Book "{title}" added successfully!', 'success')
        return redirect(url_for('admin.books'))
    
    return render_template('admin/add_book.html')

@bp.route('/books/edit/<int:book_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_book(book_id):
    """Edit book details"""
    book = Book.query.get_or_404(book_id)
    
    if request.method == 'POST':
        book.title = request.form.get('title')
        book.author = request.form.get('author')
        book.category = request.form.get('category')
        book.description = request.form.get('description')
        book.isbn = request.form.get('isbn')
        
        new_total = int(request.form.get('total_copies'))
        difference = new_total - book.total_copies
        book.total_copies = new_total
        book.available_copies += difference
        
        db.session.commit()
        
        flash(f'Book "{book.title}" updated successfully!', 'success')
        return redirect(url_for('admin.books'))
    
    return render_template('admin/edit_book.html', book=book)

@bp.route('/books/delete/<int:book_id>', methods=['POST'])
@login_required
@admin_required
def delete_book(book_id):
    """Delete a book"""
    book = Book.query.get_or_404(book_id)
    
    # Check if book has active loans
    active_loans = Transaction.query.filter_by(book_id=book_id, return_date=None).count()
    if active_loans > 0:
        flash(f'Cannot delete "{book.title}" - it has active loans', 'danger')
        return redirect(url_for('admin.books'))
    
    title = book.title
    db.session.delete(book)
    db.session.commit()
    
    flash(f'Book "{title}" deleted successfully!', 'success')
    return redirect(url_for('admin.books'))

@bp.route('/users')
@login_required
@admin_required
def users():
    """Manage users"""
    users = User.query.filter_by(is_admin=False).order_by(User.name).all()
    return render_template('admin/users.html', users=users)

@bp.route('/users/<int:user_id>')
@login_required
@admin_required
def user_details(user_id):
    """View user details"""
    user = User.query.get_or_404(user_id)
    borrowed = user.get_borrowed_books()
    history = user.get_reading_history()
    
    return render_template('admin/user_details.html', user=user, borrowed=borrowed, history=history)

@bp.route('/transactions')
@login_required
@admin_required
def transactions():
    """View all transactions"""
    page = request.args.get('page', 1, type=int)
    transactions = Transaction.query.order_by(
        Transaction.issue_date.desc()
    ).paginate(page=page, per_page=20, error_out=False)
    
    return render_template('admin/transactions.html', transactions=transactions)
