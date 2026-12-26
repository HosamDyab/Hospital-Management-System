"""Database settings. The values come from the environment or from a local .env file, never from the code."""

import os

from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', '3306')),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'hospital_management_system'),
    'raise_on_warnings': True,
    'autocommit': True,
    'buffered': True,
    'pool_name': 'hospital_pool',
    'pool_size': 5
}
