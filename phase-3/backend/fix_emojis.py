#!/usr/bin/env python3
"""
Fix Unicode emoji characters in Python files for Windows compatibility.
"""
import os
import re

# Emoji mapping
EMOJI_MAP = {
    '[ROCKET]': '[ROCKET]',
    '[OK]': '[OK]',
    '[FAIL]': '[FAIL]',
    '[*]': '[*]',
    '[*]': '[*]',
    '[LIST]': '[LIST]',
    '[TEST]': '[TEST]',
    '[SUCCESS]': '[SUCCESS]',
    '[WARN]': '[WARN]',
    '[INFO]': '[INFO]',
    '[SEARCH]': '[SEARCH]',
    '[FOLDER]': '[FOLDER]',
    '[FILE]': '[FILE]',
    '[WEB]': '[WEB]',
    '[LOCK]': '[LOCK]',
    '[UNLOCK]': '[UNLOCK]',
    '[SETTINGS]': '[SETTINGS]',
    '[TOOLS]': '[TOOLS]',
    '[SAVE]': '[SAVE]',
    '[CHART]': '[CHART]',
    '[UP]': '[UP]',
    '[DOWN]': '[DOWN]',
    '[BELL]': '[BELL]',
    '[WRENCH]': '[WRENCH]',
    '[DATABASE]': '[DATABASE]',
    '[KEY]': '[KEY]',
    '[NOTE]': '[NOTE]',
}

def fix_file(filepath):
    """Fix emojis in a single file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        original_content = content
        for emoji, replacement in EMOJI_MAP.items():
            content = content.replace(emoji, replacement)

        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"[OK] Fixed: {filepath}")
            return True
        return False
    except Exception as e:
        print(f"[FAIL] Error fixing {filepath}: {e}")
        return False

def main():
    """Fix all Python files in the backend directory."""
    print("[*] Fixing emoji characters in Python files...")

    fixed_count = 0
    for root, dirs, files in os.walk('.'):
        # Skip virtual environment
        if '.venv' in root or '__pycache__' in root:
            continue

        for file in files:
            if file.endswith('.py'):
                filepath = os.path.join(root, file)
                if fix_file(filepath):
                    fixed_count += 1

    print(f"\n[SUCCESS] Fixed {fixed_count} files!")

if __name__ == '__main__':
    main()
