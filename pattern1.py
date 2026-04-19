for x in range (5):
    for y in range (5):
        if (y == 2 or x == 2):
            print ("*", end= " ")
        else:
            print ("-", end= " ")
    print()