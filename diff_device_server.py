from xmlrpc.server import SimpleXMLRPCServer
import math

def is_palindrome(s):
    return s == s[::-1]

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def square_root(n):
    return math.sqrt(n)

def swap(a, b):
    return b, a

def array_stats(arr):
    maximum = max(arr)
    minimum = min(arr)
    avg = sum(arr) / len(arr)
    return maximum, minimum, avg

def compare_strings(s1, s2):
    return 0 if s1 == s2 else (-1 if s1 < s2 else 1)

def is_substring(s, sub):
    return sub in s

def concatenate(st1, st2):
    return st1 + st2

def reverse_array(arr):
    return arr[::-1]

server = SimpleXMLRPCServer(("0.0.0.0", 8080))
print("RPC Server running on port 8080...")

server.register_function(is_palindrome)
server.register_function(is_leap_year)
server.register_function(gcd)
server.register_function(square_root)
server.register_function(swap)
server.register_function(array_stats)
server.register_function(compare_strings)
server.register_function(is_substring)
server.register_function(concatenate)
server.register_function(reverse_array)

server.serve_forever()
