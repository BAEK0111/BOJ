def solution(numbers, hand):
    answer = ''
    curr_left = [3, 0]
    curr_right = [3, 2]
    phone_number = {1: (0, 0), 2:(0, 1), 3:(0, 2), 4:(1, 0), 5:(1,1), 6:(1, 2), 7:(2, 0), 8:(2,1), 9:(2, 2), '*':(3, 0), 0:(3,1), '#':(3, 2)}
    
    for n in numbers:
        if n in [1, 4, 7]:
            answer += "L"
        elif n in [3, 6, 9]:
            answer += "R"
        else:
            diff_left = abs(curr_left[0] - phone_number[n][0]) + abs(curr_left[1] - phone_number[n][1])
            diff_right = abs(curr_right[0] - phone_number[n][0]) + abs(curr_right[1] - phone_number[n][1])
            if diff_left < diff_right:
                answer += 'L'
            elif diff_right < diff_left:
                answer += 'R'
            else:
                if hand == "left":
                    answer += 'L'
                else:
                    answer += 'R'
                    
        if answer[-1] == 'L':
            curr_left = phone_number[n]
        else:
            curr_right = phone_number[n]                
    
    return answer