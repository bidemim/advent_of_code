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
    print(frequency)

    # get the top three ids with the highest frequency.
    sorted_items = dict(sorted(frequency.items(), key=lambda item: item[1], reverse=True))
    print(sorted_items)
    print(type(sorted_items))
    for i, (k) in enumerate(sorted_items):
        if i <= 2:
            max_items.append(k)
        (max_items)
    print(max_items)

    # get the product of max_items
    result = prod(max_items)
    return result


if __name__ == "__main__":
    id_list = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    print(dusty_shed(id_list))