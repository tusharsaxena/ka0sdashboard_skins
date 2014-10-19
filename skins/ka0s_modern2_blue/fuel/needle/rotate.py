# !/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title        : rotate.py
# Author       : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date         : 20-Jun-2014
# Description  : Rotate an image using Imagemagick
# Dependency   : Imagemagick :: http://www.imagemagick.org/
# Sample Usage : python rotate.py -f needle.png
# Help         : python rotate.py -h
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

import argparse
import os

# -------------------------------------
# Global Variables
# -------------------------------------

IMAGEMAGICK_CONVERT_EXE_PATH = 'D:\Apps\ImageMagick-6.8.9-5\convert.exe'
BACKGROUND_RGBA = 'rgba(0,0,0,0)'

# -------------------------------------
if __name__ == "__main__":
# -------------------------------------

	parser = argparse.ArgumentParser()
	parser.add_argument('-v', '--verbose', help='enable descriptive status messages', action='store_true', default=False)
	parser.add_argument('-f', '--file', help='base file to use for rotation')
	parser.add_argument('-s', '--startangle', help='start angle for rotation', type=int, default=0)
	parser.add_argument('-e', '--endangle', help='end angle for rotation', type=int, default=359)
	parser.add_argument('-p', '--separator', help='separator to use for building new file name', type=str, default='.')
	args = parser.parse_args()

	base_file_name, base_file_extension = os.path.splitext(args.file)
	for i in range(args.startangle, args.endangle + 1):
		filename = '%s%s%03d%s' % (base_file_name, args.separator, i, base_file_extension)
		command = '"%s -distort ScaleRotateTranslate %d -background %s %s %s"' % (IMAGEMAGICK_CONVERT_EXE_PATH, i, BACKGROUND_RGBA, args.file, filename)
		returnval = os.system(command)
		if returnval == 0:
			if args.verbose:
				print('OK | %s' % command)
			else:
				print('OK | %s => %s' % (args.file, filename))
		else:
			if args.verbose:
				print('ERROR | %s' % command)
			else:
				print('ERROR | %s => %s' % (args.file, filename))

