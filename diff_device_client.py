import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://10.185.44.139:8080/")

print("Palindrome:", proxy.is_palindrome("madam"))
print("Leap Year:", proxy.is_leap_year(2024))
print("GCD:", proxy.gcd(20, 8))
print("Square Root:", proxy.square_root(25)) 
print("Swap:", proxy.swap(10, 5))
print("Array Stats (max,min,avg):", proxy.array_stats([1, 2, 3, 4, 5]))
print("Compare Strings:", proxy.compare_strings("abc", "abc"))
print("Is Substring:", proxy.is_substring("distributed", "trib"))
print("Concatenate:", proxy.concatenate("Hello ", "World"))
print("Reverse Array:", proxy.reverse_array([1,2,3,4,5]))
