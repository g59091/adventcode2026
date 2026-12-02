import math
with open("day1_input.txt", "r") as dayinput:
  daylines_ints = [int(line.strip()) for line in dayinput]
  daylines_uniq = {}
  for daynum in daylines_ints:
    if daynum not in daylines_uniq:
      daylines_uniq[daynum] = daylines_ints.count(daynum)
  top_n = 6 # filters daylines, allows for the top 3 common IDs in the list
  daylines_most_com = {k: v for k,v in daylines_uniq.items() if v >= top_n}
  ## Day1 Question1: Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
  daylines_common_total = math.prod([k for k in daylines_most_com.keys()])
  print("Result, Day1_Part1: " + str(daylines_common_total))

  ## Day1_Part2:
  ## This time, you'll need to identify the three least common IDs in the list.
  bottom_n = 2 # filters daylines, allows for the bottom 3 common IDs in the list
  daylines_least_com = {k: v for k,v in daylines_uniq.items() if v <= bottom_n}
  #print(daylines_least_com)
  ## Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?
  daylines_least_total = math.prod([k for k in daylines_least_com.keys()])
  print("Result, Day1_Part2: " + str(daylines_least_total))