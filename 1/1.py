#!/usr/bin/env python

import os
import sys
import re

seq = '/home/eightzplaysgames/src/AdventSecrets/2025/1.txt'
test = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""
test = test.split('\n')

start = 50
zero_counter = 0
part2_counter = 0

def bounds(val):
	if val < 0:
		return (100 + val), 1
	elif val == 100:
		return 0, 0
	elif val > 99:
		return (val - 100), 1
	else:
		return val, 0


#print(start)
with open(seq, 'r') as fh:
	data = fh.read().split('\n')

	#data = test
	for d in data:
		lr = d[0]
		val = int(d[1:])
		val2 = int(d[1:])
		zpass = 0
		zero_pass = 0

		if val > 100:
			zero_pass = int(val / 100)
			val = val % 100
		
		if lr == 'L':
			# Subtract
			if start != 0:
				start, zpass = bounds(start - val)
			else:
				start, zpass = bounds(start - val)
				zpass = 0

		elif lr == 'R':
			# Add
			if start != 0:
				start, zpass = bounds(start + val)
			else:
				start, zpass = bounds(start + val)
				zpass = 0
\
		if start == 0:
			zero_counter += 1
			part2_counter += 1
		part2_counter += zpass
		part2_counter += zero_pass
		#print(lr, val, val2, start, zpass, zero_pass)


print("Part 1:", zero_counter)
print("Part 2:", part2_counter)