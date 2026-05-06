# 📚 ShelfSense – Smart Library Management System

## 🎯 Project Overview

**ShelfSense** is a personalized, AI-assisted library management system designed to modernize traditional college libraries. It integrates student profiles, intelligent book recommendations, and a chatbot-based assistance system to enhance user experience and improve library efficiency.

Unlike conventional systems, ShelfSense focuses on **user-centric design**, **reading behavior analysis**, and **interactive assistance**, making it more than just a management tool—it becomes a **smart academic companion**.

---

## 🚀 Key Features

### 👤 1. Student Profile Integration
- Each student has a personalized account
- Tracks:
  - Borrowed books
  - Reading history
  - Due dates and fines
- Displays a **custom dashboard** with all relevant activity

---

### 📊 2. Reading Profile (Unique Feature)
- Generates insights based on user activity:
  - Total books read
  - Favorite categories (e.g., AI, DBMS, Fiction)
  - Reading trends
- Helps users understand their reading habits

---

### 📚 3. Book Management System
- Add, update, and manage books (Admin)
- Search books by:
  - Title
  - Author
  - Category
- Track availability and multiple copies
- Issue and return functionality

---

### 🔍 4. Smart Availability Prediction
- If a book is unavailable:
  - Shows expected return date
  - Helps users plan borrowing

---

### ⭐ 5. Recommendation System
- Suggests books based on:
  - User’s borrowing history
  - Preferred categories
  - Popular books among similar users
- Example:
  > “Because you read DBMS, you might like these…”

---

### 🔔 6. Reminder & Notification System
- Alerts for:
  - Due dates
  - Overdue fines
- Displayed on dashboard (optional email support)

---

### 🤖 7. Chatbot Librarian
- Interactive assistant for users
- Can answer:
  - Book availability
  - Book summaries
  - Library rules & fines
- Provides quick and user-friendly support

---

## 🧠 System Architecture

### Backend
- Python (Flask Framework)
- Flask-SQLAlchemy (ORM)
- Flask-Login (Authentication)

### Database
- SQLite (for prototyping and simplicity)

### Frontend
- HTML, CSS, Bootstrap
- Basic JavaScript for interactivity

---

## 🗄️ Database Design

### Users Table
- id
- name
- branch
- year

### Books Table
- id
- title
- author
- category
- description

### Transactions Table
- id
- user_id
- book_id
- issue_date
- due_date
- return_date

---

## 🔄 Workflow

1. User logs in
2. Dashboard displays:
   - Current books
   - Due alerts
   - Reading profile
   - Recommendations
3. User searches for books
4. Issues or returns books
5. Chatbot assists with queries

---

## 💡 Innovation & Uniqueness

- Personalized **Reading Profile System**
- Intelligent **Recommendation Engine**
- Interactive **Chatbot Librarian**
- Predictive **Book Availability System**

These features transform a basic system into a **smart, user-focused platform**.

---

## 👨‍💻 Conclusion

ShelfSense demonstrates how traditional systems can be enhanced using personalization and intelligent features. It improves both **user experience** and **library efficiency**, making it a practical and scalable solution for modern educational institutions.

---

## 📌 Project Info

- **Project Title:** ShelfSense – Smart Library Management System  
- **Technology Stack:** Flask, SQLite, HTML/CSS/JS  
- **Type:** Web Application  
- **Developed By:** [Your Name]  
- **Year:** 3rd Year  
