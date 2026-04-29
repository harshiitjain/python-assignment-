set_a = {10, 20, 30, 40, 50}
set_b = {40, 50, 60, 70, 80}

print(set_a)
print(30 in set_a)

set_a.add(90)
print(set_a)

set_a.remove(10)
print(set_a)

union_result = set_a.union(set_b)
print(union_result)

intersection_result = set_a.intersection(set_b)
print(intersection_result)

difference_result = set_a.difference(set_b)
print(difference_result)