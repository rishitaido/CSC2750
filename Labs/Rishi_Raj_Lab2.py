def arr_resize(arr, capacity, isUpsizing): 
    if isUpsizing == True:
        updated_capacity = int(capacity * 1.25)

    if isUpsizing == False: 
        updated_capacity = int(capacity * 0.75)

    new_arr = [None] * updated_capacity

    for i in range(min(len(arr), updated_capacity)):
            new_arr[i] = arr[i]
    
    print(new_arr)
    return(new_arr)

arr_resize([1,2,3,4,5,6,7,8], 8, True) 		# Expected output [1,2,3,4,5,6,7,8,None,None]
arr_resize([1,2,3,4], 4, True) 			# Expected output [1,2,3,4,None]
arr_resize([1,2,3,None, None, None, None, None], 8, False) # [1,2,3,None,None,None]
arr_resize([1,2,3,None, None, None], 6, False)	# [1,2,3,None]


