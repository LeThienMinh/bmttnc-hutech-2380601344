def truy_cap_phan_tu(tuple_data):
    first_element = tuple_data[0]
    last_element = tuple_data[-1]
    return first_element, last_element

input_list = input("Nhập các phần tử của Tuple, cách nhau bằng dấu phẩy: ")
my_tuple = tuple(x.strip() for x in input_list.split(','))
first, last = truy_cap_phan_tu(my_tuple)
print("Tuple:", my_tuple)
print("Phần tử đầu tiên:", first)
print("Phần tử cuối cùng:", last)
