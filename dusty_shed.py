def dusty_shed(ids: list):
    frequency = {}

    for id in ids:
        print(id)
        print(ids.count(id))
        counter = ids.count(id)

        frequency[id] = counter
        if id in frequency:
            counter += 1
    print(frequency)
    

if __name__ == "__main__":
    id_list = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    print(dusty_shed(id_list))