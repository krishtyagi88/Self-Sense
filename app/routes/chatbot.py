from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.models import Book, Transaction
from datetime import datetime

bp = Blueprint('chatbot', __name__, url_prefix='/chatbot')

@bp.route('/')
@login_required
def index():
    """Chatbot interface page"""
    return render_template('chatbot.html')

@bp.route('/ask', methods=['POST'])
@login_required
def ask():
    """Process chatbot queries"""
    data = request.get_json()
    user_message = data.get('message', '').lower().strip()
    
    response = process_query(user_message, current_user)
    
    return jsonify({'response': response})

def process_query(message, user):
    """Rule-based chatbot logic"""
    
    # Greetings
    if any(word in message for word in ['hello', 'hi', 'hey', 'greetings']):
        return f"Hello {user.name.split()[0]}! 👋 How can I help you today? You can ask me about book availability, library rules, your borrowed books, or fines."
    
    # Book information - tell me about a book
    if any(phrase in message for phrase in ['tell me about', 'information about', 'details about', 'what is', 'describe']):
        # Extract potential book title
        book_title = extract_book_title(message)
        if book_title:
            book = Book.query.filter(Book.title.ilike(f'%{book_title}%')).first()
            if book:
                availability = f"Available ({book.available_copies} copies)" if book.is_available() else "Currently unavailable"
                response = f"📚 **{book.title}**\n\n"
                response += f"**Author:** {book.author}\n"
                response += f"**Category:** {book.category}\n"
                response += f"**Availability:** {availability}\n"
                if book.description:
                    response += f"\n**About:** {book.description}\n"
                if book.isbn:
                    response += f"\n**ISBN:** {book.isbn}"
                return response
            else:
                return f"I couldn't find a book matching '{book_title}'. Try searching in the Search Books page for more accurate results!"
        return "Please specify which book you'd like to know about. For example: 'Tell me about Database Management Systems'"
    
    # Book availability
    if 'available' in message or 'availability' in message:
        if any(word in message for word in ['how many', 'total', 'count']):
            available_count = Book.query.filter(Book.available_copies > 0).count()
            return f"We currently have {available_count} books available for borrowing. Use the search feature to find specific books!"
        return "To check if a specific book is available, please search for it using the Search Books feature. I can help you with general library information!"
    
    # Borrowed books
    if 'borrowed' in message or 'my books' in message:
        borrowed = user.get_borrowed_books()
        if borrowed:
            book_list = ', '.join([f'"{t.book.title}"' for t in borrowed[:3]])
            if len(borrowed) > 3:
                return f"You have {len(borrowed)} books borrowed. Here are some: {book_list}, and more. Check 'My Books' page for details!"
            return f"You have {len(borrowed)} book(s) borrowed: {book_list}. Visit 'My Books' to manage them!"
        return "You don't have any books borrowed currently. Browse our collection and borrow your first book!"
    
    # Due dates
    if 'due' in message or 'return' in message:
        borrowed = user.get_borrowed_books()
        if borrowed:
            due_soon = [t for t in borrowed if t.days_until_due() <= 3]
            if due_soon:
                return f"You have {len(due_soon)} book(s) due soon! Please check 'My Books' for details and return them on time to avoid fines."
            return "All your borrowed books are within the due date. Keep reading! 📚"
        return "You don't have any books to return right now."
    
    # Fines
    if 'fine' in message or 'penalty' in message:
        if 'how much' in message or 'rate' in message:
            return "Our fine rate is ₹5 per day for overdue books. Please return books on time to avoid fines!"
        
        borrowed = user.get_borrowed_books()
        overdue = [t for t in borrowed if t.is_overdue()]
        if overdue:
            total_fine = sum([t.calculate_fine() for t in overdue])
            return f"You have {len(overdue)} overdue book(s) with a total fine of ₹{total_fine}. Please return them soon!"
        return "Great news! You don't have any fines. Keep up the good reading habits! 🎉"
    
    # Loan period
    if 'how long' in message or 'loan period' in message or 'borrow period' in message:
        return "You can borrow books for 14 days (2 weeks). Make sure to return them on time to avoid fines!"
    
    # Library rules
    if 'rule' in message or 'policy' in message or 'policies' in message:
        return """📋 Library Rules:
• Loan period: 14 days
• Fine: ₹5 per day for overdue books
• Handle books with care
• Return books on time
• Maximum books per student: No limit (borrow responsibly!)"""
    
    # Categories
    if 'category' in message or 'categories' in message or 'subject' in message:
        categories = [cat[0] for cat in Book.query.with_entities(Book.category).distinct().all()]
        return f"We have books in these categories: {', '.join(categories)}. Use the search feature to filter by category!"
    
    # Reading stats
    if 'stats' in message or 'statistics' in message or 'profile' in message:
        total_read = user.get_total_books_read()
        borrowed_count = len(user.get_borrowed_books())
        fav_cats = user.get_favorite_categories(limit=2)
        
        response = f"📊 Your Reading Stats:\n• Books read: {total_read}\n• Currently borrowed: {borrowed_count}"
        if fav_cats:
            cats = ', '.join([c['category'] for c in fav_cats])
            response += f"\n• Favorite categories: {cats}"
        return response
    
    # Help
    if 'help' in message or 'what can you do' in message:
        return """I can help you with:
• Book information (e.g., "Tell me about Database Management Systems")
• Book availability and search
• Your borrowed books and due dates
• Fine information and calculations
• Library rules and policies
• Your reading statistics
• Book categories

Just ask me anything! 😊"""
    
    # Thanks
    if 'thank' in message or 'thanks' in message:
        return "You're welcome! Happy reading! 📚 Feel free to ask if you need anything else."
    
    # Bye
    if 'bye' in message or 'goodbye' in message:
        return "Goodbye! Have a great day and happy reading! 👋"
    
    # Default response
    return "I'm not sure I understand. Try asking about book availability, your borrowed books, fines, library rules, or type 'help' to see what I can do!"

def extract_book_title(message):
    """Extract book title from user message"""
    # Remove common phrases
    phrases_to_remove = [
        'tell me about', 'information about', 'details about', 
        'what is', 'describe', 'the book', 'book called', 'book named'
    ]
    
    cleaned = message.lower()
    for phrase in phrases_to_remove:
        cleaned = cleaned.replace(phrase, '')
    
    # Clean up and return
    cleaned = cleaned.strip().strip('?.,!').strip()
    return cleaned if len(cleaned) > 2 else None
