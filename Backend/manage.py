#!/usr/bin/env python
import os
import sys
import dotenv

def main():
    # Load environment variables from .env file
    dotenv.load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
        
    # Ensure current directory is in python path
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
