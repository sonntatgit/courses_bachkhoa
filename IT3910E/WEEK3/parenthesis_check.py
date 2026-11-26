bracket_list_1 = ['(', '[', '{']
bracket_list_2 = [')', ']', '}']
stack = []

bracket_list = input()
if bracket_list[0] in bracket_list_2:
    print(0)
else:
    stack.append(bracket_list[0])
    for i in range(1, len(bracket_list)):
        if bracket_list[i] in bracket_list_1:
            stack.append(bracket_list[i])
        else:
            if len(stack) == 0:
                print(0)
                exit()
            else:
                index = bracket_list_2.index(bracket_list[i])
                if bracket_list_1[index] != stack[-1]:
                    print(0)
                else:
                    stack.pop()
        
    if len(stack) == 0:
        print(1)
    else:
        print(0)
