def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
      if record_id % 2 != 0:
        record_ids.remove(record_id)
    return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# expected: [4, 6, 10]
# actual: [3, 4, 6, 9, 10]

#TASK 1
def clean_database_inplace(record_ids):
    # Iterate backwards so removing doesn't skip elements
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)
    return record_ids

def clean_database_newlist(record_ids):
    # new list with only even IDs
    return [record_id for record_id in record_ids if record_id % 2 == 0]

# Test Cases
data1 = [1, 3, 4, 6, 7, 9, 10]
print("In-place fix:", clean_database_inplace(data1[:]))  # EXPECTED: [4, 6, 10]

data2 = [1, 3, 4, 6, 7, 9, 10]
print("New list fix:", clean_database_newlist(data2))     # EXPECTED: [4, 6, 10]


#TASK 2
# 1.Observation:
# The first skip happens at index 1 
# when 1 was removed from the list and 3 which was at index 1 was moved to index 0 

#2.Why
# because in python changing a list while you’re looping through it causes Python skip items.
# And that is why some odd numbers still appeared in the list even though when divided by 2 their remainder is not 0

#3.Fix
#Fix 1 (Modify original list):
#By iterating backwards with indexes, I can remove odd numbers without skipping.
#This keeps the same list object but cleans it correctly.

#Fix 2 (Create new list):
#Instead of modifying the original list, I build a new list using list comprehension.
#This method, Python checks every element and only keeps the even numbers.


