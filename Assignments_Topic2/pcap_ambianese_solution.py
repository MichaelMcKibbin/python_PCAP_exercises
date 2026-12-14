code_words = ['lucozade', 'office', 'car', 'cornflakes', 'soup']

temp_list = []


def translate():

    sentence_to_translate = input()
    sentence_list = sentence_to_translate.split()
    
    for x in sentence_list:
        
        if x.isdecimal():
            temp_list.append('$' + x)
        
        elif x.find('lunch') >= 0:
            temp_list.append('1:30PM')
        
        elif x in code_words:
            temp_list.append('Ambiance')
        
        elif len(x) > 8:
            temp_list.append('Ambiance')
        
        else:
            
            first_char = x[0]
            remaining_chars = x[1:]
                        
            if first_char.islower():
                first_char = chr(ord(first_char) - 32)
            
            temp_list.append(first_char + remaining_chars)
        
        
    translated_sentence = ' '.join(temp_list)
    print(translated_sentence)
    
translate()
