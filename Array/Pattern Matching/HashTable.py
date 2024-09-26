
""" 
    The main strategy is hash all substring of size of pattern and count pattern
     space is combination of C( len pattern, len word )
""" 

def HashPattern(word, pattern):

    # slide window to prepared hash
    p_map = {}

    k = len(pattern)

    # Add first windows to hash
    substring = word[0:k]
    key = hash(substring)
    p_map[key] = 1

    left = 1
    right = k + 1
    
    while right < len(word):
        substring = word[left:right]
        key = hash(substring)
        if key not in p_map:
            p_map[key] = 1
        else:
            p_map[key] += 1

        left+=1
        right+=1

    return 0 if hash(pattern) not in p_map else  p_map[hash(pattern)] 



word = "AGCATGCTGCAGTCATGCTTAGGCTA"

pattern = "GCT"

sol = HashPattern(word,pattern)

print(sol)



       
