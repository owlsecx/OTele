#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║           OWL OS  —  OTele Authorized Motion Monitor                     ║
║           Developer : khaled.s.haddad                        ║
║           Website   : owlsec.org                             ║
║           Version   : v1.0                                   ║
║           License   : Authorized Use Only                    ║
╚══════════════════════════════════════════════════════════════╝
⚠  FOR AUTHORIZED SECURITY TESTING AND EDUCATIONAL USE ONLY.
   Authorized physical-security / lab use only. Unauthorized surveillance is illegal.
"""


import argparse
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import platform, cv2, time, requests, os, sys, tempfile, json
import numpy as np, threading, hashlib, base64, subprocess
from datetime import datetime
from pathlib import Path
from collections import deque
from typing import Optional
