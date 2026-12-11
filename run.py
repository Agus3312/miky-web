# Arma el sitio en dist/ (lo usa Vercel). Antes parcheaba build.py; ahora todo está en build.py.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
build.main()
