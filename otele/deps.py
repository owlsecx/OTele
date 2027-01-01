#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║           OWL OS  —  OTele Authorized Motion Monitor                     ║
║           Developer : khaled.s.haddad                        ║
║           Website   : owlsec.org                             ║
║           Version   : v2.0.0                                 ║
║           License   : GPL-3.0-only                           ║
╚══════════════════════════════════════════════════════════════╝
⚠  FOR AUTHORIZED SECURITY TESTING AND EDUCATIONAL USE ONLY.
   Authorized physical-security / lab use only. Unauthorized surveillance is illegal.
"""


import argparse
try:
    import tkinter as tk
    from tkinter import ttk, scrolledtext, messagebox, filedialog
except ImportError:
    tk = None
    ttk = None
    scrolledtext = None
    messagebox = None
    filedialog = None
import platform, cv2, time, requests, os, sys, tempfile, json
import numpy as np, threading, hashlib, base64, subprocess
from datetime import datetime
from pathlib import Path
from collections import deque
from typing import Optional
