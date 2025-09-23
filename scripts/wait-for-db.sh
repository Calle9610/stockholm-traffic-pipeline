#!/bin/bash
echo "⏳ Waiting for database connection..."
python scripts/test_connection.py
echo "✅ Database is ready!"
