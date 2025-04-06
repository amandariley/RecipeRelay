import os, subprocess, sys

def test_help_runs():
    out = subprocess.check_output([sys.executable, 'src/reciperelay.py', '--json', '--tag', 'quick']).decode()
    assert 'shopping_list' not in out
