
#!/usr/bin/env python3

original_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_set = set()

for number in original_list:
    if number > 5:
        new_set.add(number + 2)

print(original_list)
print(new_set)
