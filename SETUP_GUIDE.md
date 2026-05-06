# ShelfSense - Setup & Usage Guide

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Seed Database
```bash
python seed_data.py
```

### 3. Run Application
```bash
python run.py
```

### 4. Access Application
Open browser: `http://127.0.0.1:5000`

---

## 👤 Test Accounts

### Admin Account
- **Email:** admin@example.com
- **Password:** admin123
- **Access:** Full admin panel access

### Student Accounts
- **Email:** ved@example.com
- **Password:** password123
- **Profile:** CSE, 3rd Year (has borrowed books)

- **Email:** priya@example.com
- **Password:** password123
- **Profile:** ECE, 2nd Year (new user)

---

## 🎯 Features Overview

### For Students:
1. **Dashboard** - View stats, borrowed books, recommendations
2. **Search Books** - Find books by title, author, or category
3. **My Books** - Manage borrowed books and view history
4. **Chatbot** - Ask questions about books, rules, fines
5. **Book Details** - View detailed information and borrow

### For Admins:
1. **Admin Dashboard** - View analytics and statistics
2. **Manage Books** - Add, edit, delete books
3. **Manage Users** - View user details and activity
4. **View Transactions** - Monitor all borrowing activity
5. **Analytics** - Popular books, low stock alerts

---

## 🤖 Chatbot Commands

Try these queries with the chatbot:

### Book Information
- "Tell me about Database Management Systems"
- "What is Artificial Intelligence book about?"
- "Describe Clean Code"

### General Queries
- "Hello" - Greeting
- "What are my borrowed books?"
- "Do I have any fines?"
- "What are the library rules?"
- "Show my reading stats"
- "How long can I borrow books?"
- "What categories do you have?"
- "Help" - See all commands

---

## 📊 System Features

### Smart Recommendations
- Based on reading history
- Category preferences
- Excludes already borrowed books

### Fine Calculation
- ₹5 per day for overdue books
- Automatic calculation on return
- Real-time fine tracking

### Reading Profile
- Total books read
- Favorite categories
- Reading trends

### Availability Prediction
- Shows expected return date
- Real-time stock updates

---

## 🔧 Admin Functions

### Add New Book
1. Go to Admin Panel
2. Click "Add New Book"
3. Fill in details (title, author, category, copies)
4. Submit

### Edit Book
1. Go to "Manage Books"
2. Click edit icon
3. Update details
4. Save changes

### View User Activity
1. Go to "Manage Users"
2. Click "View" on any user
3. See borrowed books and history

---

## 📝 Database Schema

### Users Table
- id, name, email, password_hash
- branch, year, is_admin
- created_at

### Books Table
- id, title, author, category
- description, isbn
- total_copies, available_copies
- created_at

### Transactions Table
- id, user_id, book_id
- issue_date, due_date, return_date
- fine

---

## 🎨 UI Features

- Modern card-based design
- Responsive layout
- Status badges (Active, Due Soon, Overdue)
- Smooth animations
- Interactive chatbot
- Clean typography

---

## 🔐 Security

- Password hashing (Werkzeug)
- Admin role-based access
- Login required for all features
- Session management (Flask-Login)

---

## 📦 Technology Stack

- **Backend:** Flask (Python)
- **Database:** SQLite + SQLAlchemy ORM
- **Authentication:** Flask-Login
- **Frontend:** HTML, CSS, Bootstrap 5
- **Icons:** Bootstrap Icons
- **JavaScript:** Vanilla JS (minimal)

---

## 🐛 Troubleshooting

### Database Issues
```bash
# Reset database
python seed_data.py
```

### Port Already in Use
```bash
# Change port in run.py
app.run(debug=True, port=5001)
```

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

---

## 📈 Future Enhancements (Optional)

- Email notifications for due dates
- Book reviews and ratings
- Advanced search filters
- Export reports (PDF/Excel)
- Mobile app
- Barcode scanning
- Multi-language support

---

## 📞 Support

For issues or questions, refer to the README.md file or check the code comments.

---

**Developed with ❤️ for modern library management**
