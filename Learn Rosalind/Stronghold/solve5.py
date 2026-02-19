def fibobaci_loop(months, offspring):
    parent, child = 1, 1
    for itr in range(months - 1):
        child, parent = parent, parent + (child * offspring)
    return child

print(fibobaci_loop(32, 4))

# def wascally_wabit(months, offspring):
#     if months == 1:
#         return 1
#     if months == 2:
#         return offspring

#     oneGen = wascally_wabit (months - 1, offspring)
#     twoGen = wascally_wabit (months - 2, offspring)

#     if months <= 4:
#         return (oneGen + twoGen)
#     return (oneGen + (twoGen * offspring))

# print(wascally_wabit(32,4))