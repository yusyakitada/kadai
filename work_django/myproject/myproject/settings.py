from pathlib import Path
import os
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-$zsvo12j59h#2p#rsws%%@u4#qmpo&30%*v)uc0aybu-d3f33-'

DEBUG = True
ALLOWED_HOSTS = []
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'helloapp',
    'bookapp',
    'todoapp', 
    'educationapp', 
    'appendixapp',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',  
    'django.middleware.csrf.CsrfViewMiddleware', 
    'django.contrib.auth.middleware.AuthenticationMiddleware', 
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware', 
]
ROOT_URLCONF = 'myproject.urls'
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates', 
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True, 
        'OPTIONS': {
            'context_processors': [  
                'django.template.context_processors.request',  
                'django.contrib.auth.context_processors.auth', 
                'django.contrib.messages.context_processors.messages', 
            ],
        },
    },
]
WSGI_APPLICATION = 'myproject.wsgi.application'
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  
        'NAME': BASE_DIR / 'db.sqlite3',  
    }
}
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',  # ユーザー情報と似たパスワード禁止
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',  # 最低文字数をチェック
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',  # よくあるパスワードはNG
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',  # 数字だけのパスワードはNG
    },
]
LANGUAGE_CODE = 'ja' 
TIME_ZONE = 'Asia/Tokyo'  

USE_I18N = True 
USE_TZ = True 
STATIC_URL = 'static/' 
STATICFILES_DIRS = [BASE_DIR / "static",] 
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField' 
from django.contrib.messages import constants as message_constants
MESSAGE_LEVEL = message_constants.DEBUG
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
LOGIN_URL = '/'
LOGIN_REDIRECT_URL = 'menu/'
LOGOUT_REDIRECT_URL = '/'