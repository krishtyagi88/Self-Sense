from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Book, Transaction
from datetime import datetime

bp = Blueprint('books', __name__, url_prefix='/books')

@bp.route('/search')
@login_required
def search():
    """Search books page"""
    query = request.args.get('q', '')
    category = request.args.get('category', '')
    
    books = Book.query
    
    if query:
        books = books.filter(
            (Book.title.ilike(f'%{query}%')) | 
            (Book.author.ilike(f'%{query}%'))
        )
    
    if category:
        books = books.filter_by(category=category)
    
    books = books.all()
    
    # Get all unique categories for filter
    categories = [cat[0] for cat in Book.query.with_entities(Book.category).distinct().all()]
    
    return render_template('search.html', books=books, categories=categories, query=query, selected_category=category)

@bp.route('/borrow/<int:book_id>', methods=['POST'])
@login_required
def borrow(book_id):
    """Borrow a book"""
    book = Book.query.get_or_404(book_id)
    
    # Check if book is available
    if not book.is_available():
        flash('This book is currently unavailable', 'danger')
        return redirect(url_for('books.search'))
    
    # Check if user already has this book
    existing = Transaction.query.filter_by(
        user_id=current_user.id,
        book_id=book_id,
        return_date=None
    ).first()
    
    if existing:
        flash('You have already borrowed this book', 'warning')
        return redirect(url_for('books.search'))
    
    # Create transaction
    transaction = Transaction(user_id=current_user.id, book_id=book_id)
    book.available_copies -= 1
    
    db.session.add(transaction)
    db.session.commit()
    
    flash(f'Successfully borrowed "{book.title}"!', 'success')
    return redirect(url_for('books.my_books'))

@bp.route('/return/<int:transaction_id>', methods=['POST'])
@login_required
def return_book(transaction_id):
    """Return a borrowed book"""
    transaction = Transaction.query.get_or_404(transaction_id)
    
    # Verify ownership
    if transaction.user_id != current_user.id:
        flash('Unauthorized action', 'danger')
        return redirect(url_for('main.dashboard'))
    
    # Check if already returned
    if transaction.return_date:
        flash('This book has already been returned', 'warning')
        return redirect(url_for('books.my_books'))
    
    # Process return
    transaction.return_date = datetime.utcnow()
    transaction.calculate_fine()
    transaction.book.available_copies += 1
    
    db.session.commit()
    
    if transaction.fine > 0:
        flash(f'Book returned. Fine: ₹{transaction.fine:.2f}', 'warning')
    else:
        flash('Book returned successfully!', 'success')
    
    return redirect(url_for('books.my_books'))

@bp.route('/my-books')
@login_required
def my_books():
    """User's borrowed books page"""
    borrowed = current_user.get_borrowed_books()
    history = current_user.get_reading_history()
    
    return render_template('my_books.html', borrowed=borrowed, history=history)

@bp.route('/details/<int:book_id>')
@login_required
def details(book_id):
    """Book details page"""
    book = Book.query.get_or_404(book_id)
    
    # Check if user has borrowed this book
    user_transaction = Transaction.query.filter_by(
        user_id=current_user.id,
        book_id=book_id,
        return_date=None
    ).first()
    
    return render_template('book_details.html', book=book, user_transaction=user_transaction)
