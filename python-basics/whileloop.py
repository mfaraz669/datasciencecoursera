count = 2
while count < 15:
    print("The count is:", count)
    count += 1

#break statement
count = 1
while count < 15:
    print("The count is:", count)
    count += 1
    if count == 8:
        break

#continue statement
count = 10
while count < 100:
    count += 1
    if count % 2 == 0:
        continue
    print("The count:", count)
    