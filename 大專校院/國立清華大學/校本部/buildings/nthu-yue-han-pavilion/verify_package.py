"""Validate current native QA and lossless output without overwriting archived source."""
import sys
sys.dont_write_bytecode=True
from verify_lossless_webp import verify
if __name__=="__main__":verify()
