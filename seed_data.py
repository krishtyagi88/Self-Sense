"""Seed database with sample data for testing"""
from app import create_app, db
from app.models import User, Book, Transaction
from datetime import datetime, timedelta

def seed_database():
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        print("Clearing existing data...")
        db.drop_all()
        db.create_all()
        
        # Create sample users
        print("Creating sample users...")
        admin = User(name="Admin User", email="admin@example.com", branch="Admin", year=0, is_admin=True)
        admin.set_password("admin123")
        
        user1 = User(name="Ved Prakash", email="ved@example.com", branch="CSE", year=3)
        user1.set_password("password123")
        
        user2 = User(name="Priya Sharma", email="priya@example.com", branch="ECE", year=2)
        user2.set_password("password123")
        
        db.session.add_all([admin, user1, user2])
        db.session.commit()
        
        # Create sample books
        print("Creating sample books...")
        books = [
            Book(title="Database Management Systems", author="Raghu Ramakrishnan", 
                 category="DBMS", description="Comprehensive guide to database systems",
                 total_copies=3, available_copies=3, isbn="978-0072465631"),
            
            Book(title="Artificial Intelligence: A Modern Approach", author="Stuart Russell", 
                 category="AI", description="The leading textbook in Artificial Intelligence",
                 total_copies=2, available_copies=2, isbn="978-0136042594"),
            
            Book(title="Introduction to Algorithms", author="Thomas H. Cormen", 
                 category="Algorithms", description="Comprehensive introduction to algorithms",
                 total_copies=4, available_copies=4, isbn="978-0262033848"),
            
            Book(title="Computer Networks", author="Andrew S. Tanenbaum", 
                 category="Networks", description="Classic text on computer networking",
                 total_copies=2, available_copies=2, isbn="978-0132126953"),
            
            Book(title="Operating System Concepts", author="Abraham Silberschatz", 
                 category="OS", description="Fundamentals of operating systems",
                 total_copies=3, available_copies=3, isbn="978-1118063330"),
            
            Book(title="Clean Code", author="Robert C. Martin", 
                 category="Software Engineering", description="A handbook of agile software craftsmanship",
                 total_copies=2, available_copies=2, isbn="978-0132350884"),
            
            Book(title="Design Patterns", author="Erich Gamma", 
                 category="Software Engineering", description="Elements of reusable object-oriented software",
                 total_copies=2, available_copies=2, isbn="978-0201633610"),
            
            Book(title="The Pragmatic Programmer", author="Andrew Hunt", 
                 category="Software Engineering", description="Your journey to mastery",
                 total_copies=2, available_copies=2, isbn="978-0135957059"),
            
            Book(title="Machine Learning", author="Tom Mitchell", 
                 category="AI", description="Introduction to machine learning",
                 total_copies=2, available_copies=2, isbn="978-0070428072"),
            
            Book(title="Python Crash Course", author="Eric Matthes", 
                 category="Programming", description="A hands-on, project-based introduction to programming",
                 total_copies=3, available_copies=3, isbn="978-1593279288"),
        ]
        
        db.session.add_all(books)
        db.session.commit()
        
        # Create sample transactions (Ved has borrowed some books)
        print("Creating sample transactions...")
        
        # Ved borrowed DBMS book 5 days ago
        trans1 = Transaction(
            user_id=user1.id,
            book_id=books[0].id,
            issue_date=datetime.utcnow() - timedelta(days=5),
            due_date=datetime.utcnow() + timedelta(days=9)
        )
        books[0].available_copies -= 1
        
        # Ved borrowed AI book 10 days ago
        trans2 = Transaction(
            user_id=user1.id,
            book_id=books[1].id,
            issue_date=datetime.utcnow() - timedelta(days=10),
            due_date=datetime.utcnow() + timedelta(days=4)
        )
        books[1].available_copies -= 1
        
        # Ved returned Clean Code 20 days ago
        trans3 = Transaction(
            user_id=user1.id,
            book_id=books[5].id,
            issue_date=datetime.utcnow() - timedelta(days=34),
            due_date=datetime.utcnow() - timedelta(days=20),
            return_date=datetime.utcnow() - timedelta(days=20)
        )
        
        # Ved returned Design Patterns 15 days ago
        trans4 = Transaction(
            user_id=user1.id,
            book_id=books[6].id,
            issue_date=datetime.utcnow() - timedelta(days=29),
            due_date=datetime.utcnow() - timedelta(days=15),
            return_date=datetime.utcnow() - timedelta(days=15)
        )
        
        # Ved returned Algorithms book 10 days ago
        trans5 = Transaction(
            user_id=user1.id,
            book_id=books[2].id,
            issue_date=datetime.utcnow() - timedelta(days=24),
            due_date=datetime.utcnow() - timedelta(days=10),
            return_date=datetime.utcnow() - timedelta(days=10)
        )
        
        db.session.add_all([trans1, trans2, trans3, trans4, trans5])
        db.session.commit()
        
        print("\n✅ Database seeded successfully!")
        print("\nTest Credentials:")
        print("\n--- Admin Account ---")
        print("Email: admin@example.com")
        print("Password: admin123")
        print("\n--- Student Accounts ---")
        print("Email: ved@example.com")
        print("Password: password123")
        print("\nEmail: priya@example.com")
        print("Password: password123")

if __name__ == '__main__':
    seed_database()
