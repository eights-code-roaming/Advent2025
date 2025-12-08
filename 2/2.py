#!/usr/bin/env python

import os
import sys
import re

def iseven(y):
	if y % 2 == 0:
		return 1
	else:
		return 0

data = '/home/eightzplaysgames/src/AdventSecrets/2025/2.txt'
test = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"""
test = test.split(',')
with open(data, 'r') as fh:
	data = fh.read().split(',')
	#data = test
	all_invalids = list()
	all_invalids2 = list()
	for d in data:
		first,last = d.split('-')
		lfirst = len(first)
		llast = len(last)

		invalids = list()
		invalids2 = list()
		for x in range(int(first), int(last) + 1):
			sx = str(x)
			if iseven(len(sx)):
				halflen = int(len(sx)/ 2)
				firsthalf = sx[0:halflen]
				secondhalf = sx[halflen:]
				if firsthalf == secondhalf:
					invalids.append(x)

				for r in range(1, int(len(sx) / 2) + 1):
					subx = sx[:r]
					res = re.findall(subx, sx)
					if res:
						reslen = len(res)
						if reslen * len(subx) == len(sx):
							invalids2.append(x)
			else:
				# Odd len case with repeats of 3 etc ...

				for r in range(1, int(len(sx) / 2) + 1):
					subx = sx[:r]
					res = re.findall(subx, sx)
					if res:
						reslen = len(res)
						if reslen * len(subx) == len(sx):
							invalids2.append(x)

		invalids2 = list(set(invalids2))

		all_invalids += invalids
		all_invalids2 += invalids2

	#print(all_invalids)
	print('Part 1', sum(all_invalids))
	print('Part 2', sum(all_invalids2))