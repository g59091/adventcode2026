def robot_traveler(waypointstr, robot_program):
  dist_total = 0 # distance
  for prog_i, newpoint in enumerate(robot_program):
    if newpoint in waypointstr: # checking if char in question is in waypoint map
      point_index = waypointstr.index(newpoint)
      #print(point_index)
      if prog_i == 0:
        counter_i = 0 # 'r' = repeating_waypoints[0]
      #  dist_total = 0 # distance
      #else:
      if point_index > counter_i:
        dist_total += (point_index - counter_i)
      elif point_index <= counter_i:
        dist_total += ((len(waypointstr) + point_index) - counter_i)
      # EX: 0 -> 5: 5 - 0 = 5, 2 -> 4: 4 - 2 = 2, 3 -> 0: 6+0 - 3 = 3
      # 0 -> 0 = 6, 0 -> 5 = 5, 5 -> 0 = 1, 2 -> 3 = 1, 3 -> 2 = 5
      counter_i = point_index # pointer moves to new index
    #print(dist_total)
  #print(robotprog, dist_total)
  return "Total travel dist: " + str(dist_total)

def robot_orderer(robot_program):
  # "groovyyoyo" = 3+3+1+6+4+3+6+5+1+5 = 37
  # "rvgyyyoooo" = 6+5+4+5+6+6+5+6+6+6 = 55
  # So goal could be... "r"'s first?... then reverse order of waypoints?...
  robotprog_set = {}
  for step in robot_program:
    if step not in robotprog_set:
      robotprog_set[step] = 0
    robotprog_set[step] += 1
  #print(robotprog_set)
  # below: assuming set's values have the same length as robotprog...
  ordered_robotprog = []
  if "r" in robotprog_set:
    ordered_robotprog.append("r"*robotprog_set["r"])
  if "v" in robotprog_set:
    ordered_robotprog.append("v"*robotprog_set["v"])
  if "b" in robotprog_set:
    ordered_robotprog.append("b"*robotprog_set["b"])
  if "g" in robotprog_set:
    ordered_robotprog.append("g"*robotprog_set["g"])
  if "y" in robotprog_set:
    ordered_robotprog.append("y"*robotprog_set["y"])
  if "o" in robotprog_set:
    ordered_robotprog.append("o"*robotprog_set["o"])
  ordered_robotprog = "".join(ordered_robotprog)
  return ordered_robotprog

with open("day2_input.txt", "r") as dayinput:
  ## "However, the robot's actual program is much longer. Starting at a red waypoint, what distance would the program cause the robot to travel?"
  repeating_waypoints = "roygbv"
  dev_num = 5
  # Robot repeats these waypoints over and over... "roygbvroygbvroygbv..."
  robotprog = [line.strip('\n') for line in dayinput][0]
  # Travel the length of the robot's program, count = 994 instructions (!)
  print("Result, Day2_Part1: " + robot_traveler(repeating_waypoints, robotprog))

  ## Day2_Part2:
  ## "Use the Elves' trick to rearrange the instructions in the program. Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?"
  ordered_robotprog = robot_orderer(robotprog)
  print("Result, Day2_Part2: " + robot_traveler(repeating_waypoints, ordered_robotprog))
  #print(ordered_robotprog)
  #print(robot_traveler(repeating_waypoints, "roygbvroygbvroygbv"))
  # 6 + 6 + 4 + 6 + 4 + 6 = 32
  #new_prog_str = robot_orderer("roygbvroygbvroygbv")
  #print(new_prog_str)
  #print(robot_traveler(repeating_waypoints, new_prog_str))