Python 3.13.7 (v3.13.7:bcee1c32211, Aug 14 2025, 19:10:51) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> # Write a python program to find the second largest element in a list.
... 
... def second_largest(nums):
...     a=list(set(nums))
...     a.sort()
...     if len(a)<2:
...         return None
...     return a[-2]
... nums=[10,20,78,4,45,99,20,34,78]
... print("second largest is: ",second_largest(nums))
