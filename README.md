<h1 align="center">🦉 OTele</h1>

<p align="center"><b>Authorized Motion Monitor</b></p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Category-OCore-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Python-3.9%2B-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OTele/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Use only on systems you own or have explicit written permission to test. Unauthorised use is illegal.

## 📌 Overview

OTele is an authorized motion-monitoring tool that watches a camera feed for movement and can send alerts to a configured destination. It captures frames via OpenCV, detects motion against a rolling baseline, and records clips for review. It is intended strictly for authorized physical-security and lab use.

---

## ✨ Features

- Camera-based motion detection using OpenCV frame differencing
- Configurable capture interval, clip duration and camera index
- Alerting to a configured endpoint (token/chat id stored in a local config file)
- Rolling-baseline detection to reduce false triggers
- Local JSON configuration persisted to the user's home directory
- Desktop UI in the OWLSec theme with an offline --self-test
- A camera that cannot be opened is reported as an error; nothing is sent in its place
- The settings file with the bot token is readable only by its owner

---

## ⚙️ Requirements

- **Linux** with a desktop session (GUI) and a camera; `--self-test` needs neither
- **Python 3.9+** with `tkinter` (on some distributions install the `python3-tk` package), plus `opencv-python`, `numpy` and `requests`

## 📥 Install

```bash
git clone https://github.com/owlsecx/OTele.git
cd OTele
pip install .          # installs the `OTele` command
# or run it without installing:
python3 -m otele
```

## 🚀 Usage

```bash
OTele                        # launch the GUI
OTele --self-test            # offline self-test (no camera, no Telegram)
OTele --help

# without installing:
python3 -m otele --help
```

## 🗂️ Project layout

A Python package (`otele/`): `camera`, `config`, `constants`, `deps`, `entry_point`, `gui`, `recorder`, `telegram`, `widgets`.

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OTele/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
