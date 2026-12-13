#Assignement 1
# In this code IDW should be coded from scratch. I tried to do a step by step approach, so you will find the final code at the bottom of the file,
# but also the steps I took to get there. So everythink unncessary is commented out. only the example_input
# and the final code and the help functions are not commented out.

example_input = [
[1.0, None, 3.0],
[None, None, 2.0],
[4.0, 5.0, None]
];

# First of all, since IDW uses the distance between points, the euclidean distance function should be defined.
# The function should take two points as input and return the distance between them. 

#As input for the euclidean distance function we define a points location after the entry in the grid, 
# so a points location will be defined as row and a col entry in the grid 

def euclidean_distance(row_1, col_1, row_2, col_2):
    return ((row_2 - row_1) ** 2 + (col_2 - col_1) ** 2) ** 0.5

#Now I want to be able to derive for each entry the row and column index as well as the value
#for that we need to iterate through the grid and I will use enumerate to derive the row and col index 


#for row, row_list in enumerate(example_input):
#    for col, value in enumerate(row_list):
#        print(row, col, value)

#this somehow needs to happen inside our function idw so the values should be stored. Since we want to interpolate the missing values,
#  we need to store the known points and their values. This way we keep the known points and unknown points separate.

#def idw(example_input ):
    # Create a list to store the known points (row, col, value)
    #known_points = []
    
    # Iterate through the grid to find known values
    # for row, row_list in enumerate(example_input ):
    #     for col, value in enumerate(row_list):
    #         if value is not None:
    #             known_points.append((row, col, value))
    # return known_points

#print(idw(example_input))

#now we need a new grid that will store the interpolated values. This grid should should stay the same only that none values are 
# now replaced with the interpolated values.

#def idw(example_input ):
    # Create a list to store the known points (row, col, value)
    #known_points = []
    # Iterate through the grid to find known values
    # for row, row_list in enumerate(example_input ):
    #     for col, value in enumerate(row_list):
    #         if value is not None:
    #             known_points.append((row, col, value))

    # new_grid = []
    # for row, row_list in enumerate(example_input):
    #     new_row = []
    #     for col, value in enumerate(row_list):
    #         if value is not None:
    #             # for the known value, I want to keep it as it is in the new grid
    #             new_row.append(value)
    #         else:
    #             # here the IDW would take action in a next step, for now only a placeholer with 0 
    #             new_row.append(0)   # placeholder
    #     new_grid.append(new_row)

    # return known_points, new_grid


#print(idw(example_input))


#so now the base structure of the code is done, now we need to implement the IDW 
# IDW works by putting a wegiht on the known points based on their distance to the unknown point. 
# we define this funciton outside of the main function so we just call it in the main function


def idw_weight(distance, p=2):
    return 1 / distance ** p
# as defined in the assignment, the power parameter p is set to 2 by default.


#now I want to implement the main functions step, the interpolation step
#def idw(example_input):
    # # Create a list to store the known points (row, col, value)
    # known_points = []
    # # Iterate through the grid to find known values
    # for row, row_list in enumerate(example_input ):
    #     for col, value in enumerate(row_list):
    #         if value is not None:
    #             known_points.append((row, col, value))

    # new_grid = []
    # for row, row_list in enumerate(example_input):
    #     new_row = []
    #     for col, value in enumerate(row_list):
    #         if value is not None:
    #             # for the known value, I want to keep it as it is in the new grid
    #             new_row.append(value)
    #         else:
    #             # for the unknown value, I want to replace it with the interpolated value.
    #             # for the idw we need to use numerator and denominator to calculate the weighted average of the known points 
    #             # based on their distance to the unknown point. So we initialize the numerator and denominator to 0 and then iterate 
    #             # through the known points 
    #             numerator = 0
    #             denominator = 0
    #             for known_row, known_col, known_value in known_points:
    #                 #so here we also enter the row and col index of the new list of the known p
    #                 distance = euclidean_distance(row, col, known_row, known_col)
    #                 weight = idw_weight(distance)
    #                 numerator += weight * known_value
    #                 #update the numerator and denominator based on the weight and the known value. 
    #                 # The numerator is the sum of the weights times the known value
    #                 denominator += weight
    #             new_row.append(numerator / denominator)
    #             #now we can just append the new value to the new row, which is the numerator divided by the denominator.
    #     new_grid.append(new_row)
    #     #and finally here we update the new grid with the new row which is the row with the interpolated values.

    # return new_grid

#print(idw(example_input))

#it worked!!
#so now we just chagne example_input to grid so that you can use the function with any grid you want.



#now I want to implement the main functions step, the interpolation step
def idw(grid):
    # Create a list to store the known points (row, col, value)
    known_points = []
    # Iterate through the grid to find known values
    for row, row_list in enumerate(grid):
        for col, value in enumerate(row_list):
            if value is not None:
                known_points.append((row, col, value))

    new_grid = []
    for row, row_list in enumerate(grid):
        new_row = []
        for col, value in enumerate(row_list):
            if value is not None:
                # for the known value, I want to keep it as it is in the new grid
                new_row.append(value)
            else:
                # for the unknown value, I want to replace it with the interpolated value.
                # for the idw we need to use numerator and denominator to calculate the weighted average of the known points 
                # based on their distance to the unknown point. So we initialize the numerator and denominator to 0 and then iterate 
                # through the known points 
                numerator = 0
                denominator = 0
                for known_row, known_col, known_value in known_points:
                    #so here we also enter the row and col index of the new list of the known p
                    distance = euclidean_distance(row, col, known_row, known_col)
                    weight = idw_weight(distance)
                    numerator += weight * known_value
                    #update the numerator and denominator based on the weight and the known value. 
                    # The numerator is the sum of the weights times the known value
                    denominator += weight
                new_row.append(numerator / denominator)
                #now we can just append the new value to the new row, which is the numerator divided by the denominator.
        new_grid.append(new_row)
        #and finally here we update the new grid with the new row which is the row with the interpolated values.

    return new_grid

print(idw(example_input))

