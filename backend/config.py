import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///users.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-key-change'
    
    # Model paths
    MODEL_PATH = os.path.join('neural_network', 'trained_model.h5')
    TRAINING_HISTORY_PATH = os.path.join('neural_network', 'training_history.json')
    
    # Data paths
    DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
