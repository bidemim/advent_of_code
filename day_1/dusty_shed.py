from math import prod

def dusty_shed(ids: list):
    frequency = {}
    max_items = []
    counter = 1

    # show each ids and how many times each id occurs.
    for id in ids:
        counter = ids.count(id)
        frequency[id] = counter
        if id in frequency:
            counter += 1

    # get the top three ids with the highest frequency.
    sorted_items = dict(sorted(frequency.items(), key=lambda item: item[1], reverse=True))
    for i, (k) in enumerate(sorted_items):
        if i <= 2:
            max_items.append(k)
        (max_items)

    # get the product of max_items
    result = prod(max_items)
    return result


if __name__ == "__main__":
    id_list = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    print(dusty_shed(id_list))

    # id list as a txt file    
    with open("id_list.txt") as input_list:
        content = input_list.read()
        list_of_ids = []
        for line in content.splitlines():
            id = int(line)
            if line:
                list_of_ids.append(id)

    print(dusty_shed(list_of_ids))