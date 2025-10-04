
chat_file = open("meeting_saved_new_chat.txt", "r")
list_of_chat = chat_file.readlines()

refined_list_of_chat = []
for i in range(len(list_of_chat)-1):
    if i%2 == 0:
        new_string = list_of_chat[i][9:]
        new_string2 = new_string[:-1]
        print(new_string2)
        refined_list_of_chat.append(new_string2)

    else:
        new_string = list_of_chat[i][1:]
        new_string2 = new_string[:-1]
        print(new_string2)
        refined_list_of_chat.append(new_string2)

refined_list_of_chat.append(list_of_chat[len(list_of_chat)-1][1:])


list_dict_chat = []
for i in range(0,len(refined_list_of_chat),2):
    dict = {
        refined_list_of_chat[i]:refined_list_of_chat[i+1]
    }
    print(dict)
    list_dict_chat.append(dict)
