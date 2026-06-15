#!/bin/bash

# Belépés a projekt mappájába
cd "$(dirname "$0")"

# Virtuális környezet aktiválása
source venv/bin/activate

# A program futtatása
python3 server.py
python3 __main__.py
