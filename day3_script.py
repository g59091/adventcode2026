# Code below to check runtime of programs...
# import timeit
# s = "import math"
# t = '''
# '''
# print(timeit.timeit(setup=s, stmt=t, number=1))
def part1_square_counter(tree_map):
  # ET: Assuming a table is X by Y characters:
  # Start at the top left of the grid then loop EVERY X rows by Y cols such that:
  # Check index (X + 1 by Y) for hashtag... nothing... then index (X + 2 by Y)... etc...
  #   IF hashtag found at that above point: check for hashtag (X by Y + 1)... then index (X by Y + 2)... etc...
  #   THEN if hashtag found at (X + i by Y + j).. THEN mark it as a square...
  #   IN THIS PROCESS: I AND J MUST BE EQUAL (SQUARE WITH EQUAL SIZES OF COURSE)
  #print(testdata)
  # NOTE: THIS IS LIKELY GOING TO BE N^2 RUNTIME: THIS IS INCREDIBLY UN-IDEAL
  square_count = 0
  for row_ind, row in enumerate(tree_map):
    for col_ind, col_val in enumerate(row):
      print(f"Row index: {row_ind}, Column Index: {col_ind}")
      # Oh my god: we might have to do n^2^2, fuck lets see?...
      if col_val == "#":
        # go down the x axis?
        for rem_ind, rem_val in enumerate(row[col_ind+1:len(row)]):
          if rem_val == "#": # second hashtag found in row...
            print(f"Current rem ind caught a hashtag: {rem_ind}")
            new_box_height = row_ind + rem_ind + 1
            new_box_length = col_ind + rem_ind + 1
            if new_box_height < len(tree_map): #lets check if other rows exist...
              bottom_left_sq_check = tree_map[new_box_height][col_ind] == "#"
              bottom_right_sq_check = tree_map[new_box_height][new_box_length] == "#"
              print(f"First hashtag?: {bottom_left_sq_check}", f"Second hashtag?: {bottom_right_sq_check}")
              if bottom_left_sq_check and bottom_right_sq_check: # check if hashtag in bottom left and bottom right...
                square_count += 1
                print("INCREMENT")
        print("Remaining-col for loop has ended.")
  print(f"Total squares found: {square_count}")

def part2_square_counter(tree_map):
  # ET: Assuming again a table is X by Y characters:
  # For X and Y...
  square_count = 0
  for row_ind, row in enumerate(tree_map):
    for col_ind, col_val in enumerate(row):
      pass
  print(f"Total squares found: {square_count}")

testdata = [
"#####",
"#####",
"#####",
"#####",
"#####"
]
with open("day3_input.txt", "r") as dayinput:
  tree_map = [tree_line.strip() for tree_line in dayinput]
  ## "The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square."
  print(tree_map)
  #part1_square_counter(testdata)
  #part1_square_counter(tree_map)
  # Took 0.93286 seconds to run... not bad!...

  ## Day3_Part2:
  ## "Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square... Analyze your map again. Allowing for rotated squares, how many squares does the map contain?"
  part2_square_counter(testdata)