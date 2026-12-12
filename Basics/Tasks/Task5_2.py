# Q1: Key with maximum unique values
#
# Given a dictionary with values list, extract key whose value has most unique values.
#
# Example 1:
#
# Input:
#
# test_dict = {"CampusX" : [5, 7, 9, 4, 0], "is" : [6, 7, 4, 3, 3], "Best" : [9, 9, 6, 5, 5]}
#
# Output:
#
# CampusX
#
# Example 2:
#
# Input:
#
# test_dict = {"CampusX" : [5, 7, 7, 7, 7], "is" : [6, 7, 7, 7], "Best" : [9, 9, 6, 5, 5]}
#
# Output:
#
# best

"""
test_dict = {"campusx" : [5, 7, 9, 4, 0], "is" : [6, 7, 4, 3, 3], "best" : [9, 9, 6, 5, 5]}
final = {}
ans = -9999
i = ""
for i in test_dict:
    final[i] = set(test_dict[i])
for i in final:
    if len(final[i]) > ans:
        ans = len(final[i])
        i = i
    else:
        continue

print(i)
print(final)
"""
"""
test_dict = {"campusx" : [5, 7, 9, 4, 0], "is" : [6, 7, 4, 3, 3], "best" : [9, 9, 6, 5, 5]}

ans = ""
max = -1

for key,values in test_dict.items():
    uvalue = len(set(values))
    
    if uvalue > max:
        max = uvalue
        ans = key
print(ans)
"""

# q2: replace words from dictionary. given string, replace it’s words from lookup dictionary.
#
# example 1:
#
# input:
#
# test_str = 'campusx best for ds students.'
# repl_dict = {"best" : "is the best channel", "ds" : "data-science"}
#
# output:
#
# campusx is the best channel for data-science students.
#
# example 2:
#
# input:
#
# test_str = 'campusx best for ds students.'
# repl_dict = {"good" : "is the best channel", "ds" : "data-science"}
#
# output:
#
# campusx best for ds students.

"""
test_str = 'campusx best for ds students.'
repl_dict = {"best" : "is the best channel", "ds" : "data-science"}

for i in repl_dict:
    if i in test_str:
        test_str = test_str.replace(i,repl_dict[i])
    else:
        continue
print(test_str)
"""
"""
test_str = 'campusx best for ds students.'
repl_dict = {"best" : "is the best channel", "ds" : "data-science"}

for key,value in repl_dict.items():
    test_str = test_str.replace(key,value)
print(test_str)
"""

# q3: convert list to list of dictionaries. 
# given list values and keys list, convert these values to key value pairs in form of list of dictionaries.
#
# example 1:
#
# input:
#
# test_list = ["datascience", 3, "is", 8]
# key_list = ["name", "id"]
#
# output:
#
# [{'name': 'datascience', 'id': 3}, {'name': 'is', 'id': 8}]
#
# example 2:
#
# input:
#
# test_list = ["campusx", 10]
# key_list = ["name", "id"]
#
# output:
#
# [{'name': 'campusx', 'id': 10}]

"""
test_list = ["datascience", 3, "is", 8]
key_list = ["name", "id"]
Len = len(test_list)//2
List = []
I = 0
J = 0
while I < Len:                                         ######## HARD QUESTION ########
    Dict = {}
    for i in key_list:
        Dict[i] = test_list[J]
        J += 1
    List.append(Dict)
    I += 1
print(List)
"""
"""
test_list = ["datascience", 3, "is", 8]
key_list = ["name", "id"]
result = []
for i in range(0,len(test_list),len(key_list)):
    new_dict = dict(zip(key_list,test_list[i:i+len(key_list)]))
    result.append(new_dict)
print(result)
"""

# Q4: Convert a list of Tuples into Dictionary.
#
# Example 1:
#
# Input:
#
# [("akash", 10), ("gaurav", 12), ("anand", 14), ("suraj", 20), ("akhil", 25), ("ashish", 30)]
#
# Output:
#
# {'akash': [10], 'gaurav': [12], 'anand': [14], 'suraj': [20], 'akhil': [25], 'ashish': [30]}
#
# Example 2:
#
# Input:
#
# [('A', 1), ('B', 2), ('C', 3)]
#
# Output:
#
# {'A': [1], 'B': [2], 'C': [3]}

"""
I = [("akash", 10), ("gaurav", 12), ("anand", 14), ("suraj", 20), ("akhil", 25), ("ashish", 30)]
O = {}

for i in I:
    K = []
    for j in range(len(i)-1):
        K.append(i[j+1])
        O[i[j]] = K
print(O)
"""
"""
I = [("akash", 10), ("gaurav", 12), ("anand", 14), ("suraj", 20), ("akhil", 25), ("ashish", 30)]
O = {key:[value] for key,value in I}
print(O)
# for key,value in I:
#   O[key] = [value]
"""

# Q5: Sort Dictionary key and values List.
#
# Example 1:
#
# Input:
#
# {'c': [3], 'b': [12, 10], 'a': [19, 4]}
#
# Output:
#
# {'a': [4, 19], 'b': [10, 12], 'c': [3]}
#
# Example 2:
#
# Input:
#
# {'c': [10, 34, 3]}
#
# Output:
#
# {'c': [3, 10, 34]}
"""
I = {'c': [3], 'b': [12, 10], 'a': [19, 4]}

O = {key: sorted(I[key]) for key in sorted(I)}

print(O) 
"""
