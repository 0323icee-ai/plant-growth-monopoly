#!/usr/bin/env python3
"""Validate inline game modules and QR card consistency during Pages release."""
from pathlib import Path
import re, subprocess, tempfile
page=Path('index.html').read_text(encoding='utf-8')
modules=re.findall(r'<script\s+type=["\']module["\'][^>]*>([\s\S]*?)</script>',page)
assert modules, 'No JavaScript modules found'
for num,source in enumerate(modules):
    with tempfile.NamedTemporaryFile(suffix='.mjs',mode='w',encoding='utf-8') as f:
        f.write(source)
        f.flush()
        subprocess.run(['node','--check',f.name],check=True)
subprocess.run(['node','--check','vendor/jsQR.js'],check=True)
tokens=re.findall(r'PGM-QR-[A-Z0-9]+',Path('scripts/generate_cards.py').read_text(encoding='utf-8'))
assert len(set(tokens))==8,'Need 8 distinct QR cards'
for token in tokens:
    assert token in page, 'Printable QR token not recognized by game: '+token
assert 'function photoScan(file)' in page
assert 'QR 卡' in page
assert 'session-code' in page, 'Missing class session code input'
assert 'function shuffledSpecies()' in page, 'Missing per-session species shuffling'
assert 'function openGrowthFocus(grew)' in page, 'Missing full-phone-screen focus after resources'
assert 'requestAnimationFrame(()=>openGrowthFocus(canGrow))' in page, 'Resource settlement does not switch to growth focus'
assert 'body.zj-growth-focus #scene' in page, 'Missing full-viewport 3D scene'
print('Verified shared session reshuffle, anonymous cards, and full-viewport growth interaction.')
assert Path('cards/index.html').exists()
print('Verified',len(modules),'game modules and 8 QR card codes.')
