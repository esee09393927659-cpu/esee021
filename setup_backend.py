#!/usr/bin/env python3
"""
ERP Backend Auto-Setup Script
تمام فایل‌های backend را خودکار ایجاد می‌کند
"""

import os
import sys
from pathlib import Path

def create_file(path, content):
    """فایل را ایجاد کنید و محتوا را بنویسید"""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content)
    print(f"✅ {path}")

def setup():
    print("🚀 شروع ساخت ERP Backend...\n")
    
    # تمام فایل‌ها و محتویات
    files = {
        # Package markers
        "backend/app/__init__.py": "# package marker\n",
        "backend/app/core/__init__.py": "# package marker\n",
        "backend/app/models/__init__.py": "# package marker\n",
        "backend/app/schemas/__init__.py": "# package marker\n",
        "backend/app/api/__init__.py": "# package marker for api subpackage\n",
        "backend/app/services/__init__.py": "# package marker\n",
        "backend/app/automation/__init__.py": "# package marker\n",
        
        "backend/app/core/config.py": '''import os
from pathlib import Path
from pydantic import BaseSettings, AnyUrl

class Settings(BaseSettings):
    APP_NAME: str = "ERP API"
    DEBUG: bool = True
    DATABASE_URL: AnyUrl | str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./dev.db")
    OPENAI_API_KEY: str | None = None

    class Config:
        env_file = Path(".env")

settings = Settings()
''',
        # ... (rest of files)
    }
    
    # ایجاد تمام فایل‌ها
    for file_path, content in files.items():
        create_file(file_path, content)
    
    print("\n✅ تمام فایل‌ها با موفقیت ایجاد شدند!\n")

if __name__ == "__main__":
    setup()