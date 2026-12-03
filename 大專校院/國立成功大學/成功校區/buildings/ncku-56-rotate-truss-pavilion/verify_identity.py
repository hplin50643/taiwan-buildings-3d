"""Validate the current display package without overwriting historic identity evidence."""
from pathlib import Path
import runpy, sys
sys.dont_write_bytecode=True
runpy.run_path(str(Path(__file__).with_name("verify_package.py")),run_name="__main__")
