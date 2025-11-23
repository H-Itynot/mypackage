def top_n(items, n):
    """Return the top n items in an array in desc order.
    
    Args:
       items(array): list or array-like object
       n(int): number of top items to return

    Return:
       array: top n items in desc order

    Example:
         >>> top_n([8, 3, 2, 7, 4], 3)
         [8, 7, 3]
    """
    for i in range(len(n)):     #Keep sorting until n items are sorted
        for j in range(len(items)-1-i):

            if items[j] > items[j+1]:   #Swap if the item is greater than next item
                items[j], items[j+1] = items[j+1], items[j]    #Swap the two items

    #get the last two items from the sorted array
    top_n = items[-n:]
    #return in desc order
    return top_n[::-1]