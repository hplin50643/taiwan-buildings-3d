#!/usr/bin/env python3
'''Compatibility entry point for validating the current full-size Xiangshan WebP delivery.'''
import pathlib,subprocess,sys
strict=pathlib.Path(__file__).resolve().with_name('verify_xiangshan_full.py')
subprocess.run([sys.executable,str(strict),'--strict-retired',*sys.argv[1:]],check=True)
