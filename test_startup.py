#!/usr/bin/env python
import sys
import traceback

try:
    from app.main import app
    print("✅ Application imported successfully!")
    print(f"App routes: {[route.path for route in app.routes]}")
except Exception as e:
    print(f"❌ Error importing application:")
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    traceback.print_exc()
    sys.exit(1)
