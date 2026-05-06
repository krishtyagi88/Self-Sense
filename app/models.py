from datetime import datetime, timedelta
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    """Student/User model"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(200), nullable=False)
    branch = db.Column(db.String(50))  # e.g., CSE, ECE
    year = db.Column(db.Integer)  # 1, 2, 3, 4
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    transactions = db.relationship('Transaction', backref='user', lazy='dynamic')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.password_hash, password)
    
    def get_borrowed_books(self):
        """Get currently borrowed books"""
        return Transaction.query.filter_by(
            user_id=self.id, 
            return_date=None
        ).all()
    
    def get_reading_history(self):
        """Get all returned books"""
        return Transaction.query.filter_by(
            user_id=self.id
        ).filter(Transaction.return_date.isnot(None)).all()
    
    def get_total_books_read(self):
        """Count of books read"""
        return Transaction.query.filter_by(
            user_id=self.id
        ).filter(Transaction.return_date.isnot(None)).count()
    
    def get_favorite_categories(self, limit=3):
        """Get most borrowed categories"""
        from sqlalchemy import func
        results = db.session.query(
            Book.category, 
            func.count(Transaction.id).label('count')
        ).join(Transaction).filter(
            Transaction.user_id == self.id
        ).group_by(Book.category).order_by(
            func.count(Transaction.id).desc()
        ).limit(limit).all()
        
        return [{'category': r[0], 'count': r[1]} for r in results]
    
    def __repr__(self):
        return f'<User {self.name}>'


class Book(db.Model):
    """Book model"""
    __tablename__ = 'books'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False, index=True)
    author = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False, index=True)
    description = db.Column(db.Text)
    total_copies = db.Column(db.Integer, default=1)
    available_copies = db.Column(db.Integer, default=1)
    isbn = db.Column(db.String(20), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    transactions = db.relationship('Transaction', backref='book', lazy='dynamic')
    
    def is_available(self):
        """Check if book is available"""
        return self.available_copies > 0
    
    def get_expected_return_date(self):
        """Get earliest expected return date if unavailable"""
        if self.is_available():
            return None
        
        earliest = Transaction.query.filter_by(
            book_id=self.id,
            return_date=None
        ).order_by(Transaction.due_date).first()
        
        return earliest.due_date if earliest else None
    
    def __repr__(self):
        return f'<Book {self.title}>'


class Transaction(db.Model):
    """Book transaction (issue/return) model"""
    __tablename__ = 'transactions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id'), nullable=False)
    issue_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    due_date = db.Column(db.DateTime, nullable=False)
    return_date = db.Column(db.DateTime)
    fine = db.Column(db.Float, default=0.0)
    
    def __init__(self, **kwargs):
        super(Transaction, self).__init__(**kwargs)
        # Set issue_date if not provided
        if not self.issue_date:
            self.issue_date = datetime.utcnow()
        # Calculate due_date if not provided
        if not self.due_date:
            from config import Config
            self.due_date = self.issue_date + timedelta(days=Config.LOAN_PERIOD_DAYS)
    
    def calculate_fine(self):
        """Calculate fine for overdue books"""
        if self.return_date:
            days_late = (self.return_date - self.due_date).days
        else:
            days_late = (datetime.utcnow() - self.due_date).days
        
        if days_late > 0:
            from config import Config
            self.fine = days_late * Config.FINE_PER_DAY
        else:
            self.fine = 0.0
        
        return self.fine
    
    def is_overdue(self):
        """Check if transaction is overdue"""
        if self.return_date:
            return False
        return datetime.utcnow() > self.due_date
    
    def days_until_due(self):
        """Days remaining until due date"""
        if self.return_date:
            return 0
        delta = self.due_date - datetime.utcnow()
        return max(0, delta.days)
    
    def __repr__(self):
        return f'<Transaction User:{self.user_id} Book:{self.book_id}>'
