import os

class Config:
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    DEBUG = True
    
    # File upload settings
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB limit
    ALLOWED_EXTENSIONS = {'wav', 'mp3', 'ogg'}
    
    # Voice processing settings
    VOICE_TYPES = ['male', 'female', 'child', 'custom1', 'custom2']
    DEFAULT_VOICE_TYPE = 'male'
    
    # Server settings
    HOST = '0.0.0.0'
    PORT = 5000