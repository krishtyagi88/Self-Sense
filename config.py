import os

class Config:
    """Application configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///shelfsense.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Fine calculation
    FINE_PER_DAY = 5  # Rs. 5 per day
    LOAN_PERIOD_DAYS = 14  # 2 weeks
