#!/usr/bin/env python3
"""ElevenLabs trial: make sure every Science character has a designed ElevenLabs voice (eleven/voices.json),
keeping every Voice Design preview in eleven/audition/ so the other options can be heard.
Usage: ELEVENLABS_API_KEY=... python3 eleven_voices.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sci import eleven
v = eleven.ensure_voices(os.path.join(eleven.DIR, 'audition'))
for k in eleven.ROLES:
    print(f'{k}: {v[k]}')
