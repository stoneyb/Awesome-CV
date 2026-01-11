def doesCircleExist(commands):
    results = []
    for cmd_grp in commands:
        num_rs = cmd_grp.count('R')
        num_ls = cmd_grp.count('L')
        if num_rs != num_ls or 'G' not in cmgrp:
            results.append('YES')
        else:
            results.append('NO')
#        start_pos = (0, 0)
#        direction = (1, 0)
#        pos = start_pos
#        for cmd in cmd_grp:
#            print pos, direction
#            if cmd == 'G':
#                pos = (pos[0] + direction[0], pos[1] + direction[1])
#                print pos
#            if cmd == 'L':
#                if(direction[0] == 1): direction = (0, -1)
#                elif(direction[0] == -1): direction = (0, 1)
#                elif(direction[1] == 1): direction = (1, 0)
#                elif(direction[1] == -1): direction = (-1, 0)
#            if cmd == 'R':
#                if(direction[0] == 1): direction = (0, 1)
#                elif(direction[0] == -1): direction = (0, -1)
#                elif(direction[1] == 1): direction = (-1, 0)
#                elif(direction[1] == -1): direction = (1, 0)
#        if pos[0] == start_pos[0] and pos[1] == start_pos[1]:
#            results.append('YES')
#        else:
#            results.append('NO')
    return results

print doesCircleExist(['LLRG'])
