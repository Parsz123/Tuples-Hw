tuple1 = (4,3,2,2,-1,18)
tuple2 = (2,4,8,8,3,2,9)

def multiply_tuple_elements(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

product1 = multiply_tuple_elements(tuple1)
product2 = multiply_tuple_elements(tuple2)

print("The product of thew first tuple is", product1)
print("The product of the second tuple is", product2)
