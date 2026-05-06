from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Book, Transaction
from sqlalchemy import func
from app import db

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    """Landing page"""
    return render_template('index.html')

@bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    # Get personalized recommendations
    recommendations = get_recommendations(current_user)
    
    return render_template('dashboard.html', recommendations=recommendations)

def get_recommendations(user, limit=6):
    """Get personalized book recommendations"""
    # Get user's favorite categories
    favorite_categories = user.get_favorite_categories(limit=3)
    
    if not favorite_categories:
        # New user - return popular books
        return Book.query.filter(Book.available_copies > 0).limit(limit).all()
    
    # Get books from favorite categories that user hasn't borrowed
    borrowed_book_ids = [t.book_id for t in Transaction.query.filter_by(user_id=user.id).all()]
    
    category_names = [cat['category'] for cat in favorite_categories]
    
    recommendations = Book.query.filter(
        Book.category.in_(category_names),
        Book.id.notin_(borrowed_book_ids),
        Book.available_copies > 0
    ).limit(limit).all()
    
    # If not enough recommendations, add popular books
    if len(recommendations) < limit:
        popular = Book.query.filter(
            Book.id.notin_(borrowed_book_ids),
            Book.available_copies > 0
        ).limit(limit - len(recommendations)).all()
        recommendations.extend(popular)
    
    return recommendations
