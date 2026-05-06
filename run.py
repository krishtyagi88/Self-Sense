from app import create_app, db
from app.models import User, Book, Transaction

app = create_app()

@app.shell_context_processor
def make_shell_context():
    """Make database models available in Flask shell"""
    return {'db': db, 'User': User, 'Book': Book, 'Transaction': Transaction}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create tables if they don't exist
    app.run(debug=True)
