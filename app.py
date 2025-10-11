#!/usr/bin/env python3
"""
Community Development Center - Data Analysis and Visualization Platform

A comprehensive web-based platform for collecting community beneficiary data,
analyzing program needs, and presenting actionable insights through interactive
visualizations.

Author: Community Development Center
Version: 1.0.0
"""

import os
from flask import Flask
from app import create_app

# Create Flask application
app = create_app(os.getenv('FLASK_CONFIG', 'development'))

if __name__ == '__main__':
    # Get configuration from environment variables
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print("=" * 60)
    print("Community Development Center - Platform Starting")
    print("=" * 60)
    print(f"Environment: {os.getenv('FLASK_CONFIG', 'development')}")
    print(f"Host: {host}")
    print(f"Port: {port}")
    print(f"Debug: {debug}")
    print("=" * 60)
    
    # Run the application
    app.run(
        host=host,
        port=port,
        debug=debug,
        threaded=True
    )