import os

def getWords(filename):
    """Reads words from a file and returns them as a tuple."""
    words_list = []
    
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            for line in f:
                words_in_line = line.split()
                words_list.extend(words_in_line)
        
        return tuple(words_list)
    else:
        print(f"Warning: {filename} not found.")
        return ()

test_file = "vocabulary.txt"
if not os.path.exists(test_file):
    with open(test_file, 'w') as f:
        f.write("python programming lists dictionaries tuples functions")

vocabulary = getWords(test_file)

print("Vocabulary Tuple:", vocabulary)