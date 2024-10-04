# Problem Set 4A
# Name: <your name here>
# Collaborators:
# Time Spent: x:xx

def get_permutations(sequence):
    '''
    Enumerate all permutations of a given string

    sequence (string): an arbitrary string to permute. Assume that it is a
    non-empty string.  

    You MUST use recursion for this part. Non-recursive solutions will not be
    accepted.

    Returns: a list of all permutations of sequence

    Example:
    >>> get_permutations('abc')
    ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']

    Note: depending on your implementation, you may return the permutations in
    a different order than what is listed here.
    '''

    # Base case
    if len(sequence)==1:
        return sequence
    
    # Recursive cases
    else:
        permutations = []
        first_char = sequence[0]
        remaining_sequence = sequence[1:]
        previous_permutations = get_permutations(remaining_sequence)
        
        for p in previous_permutations:
            for pos in range(0,len(p)+1):
                new_permutation = p[:pos] + first_char + p[pos:]
                permutations.append(new_permutation)
        
        return list(set(permutations))
                
                


#if __name__ == '__main__':
#    #EXAMPLE

  
#    print('Expected Output:', ['abc', 'acb', 'bac', 'bca', 'cab', 'cba'])
#    print('Actual Output:', get_permutations(example_input))
    
#    # Put three example test cases here (for your sanity, limit your inputs
#    to be three characters or fewer as you will have n! permutations for a 
#    sequence of length n)


