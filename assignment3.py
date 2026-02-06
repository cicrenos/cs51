#TODO: Write your names here
# Student 1:
# Student 2:

def bitwise_and(x, y):
    """
    Performs the bitwise and operation on x and y
    Example: bitwise_and(6, 5) = 4
    Legal ops: ~ |
    Max ops: 8
    param x: (num)
    parm y: (num)
    return: (num) x&y
    """

    r = 2 # TODO: edit this line so that r is equal to x&y but you are only allowed to use the ~ and | operators.
    return r


def bitwise_nor(x, y):
    """
    Performs the bitwise nor operation on x and y
    Example: bitwise_nor(6, 5) = -8
    Legal ops: ~ &
    Max ops: 8
    param x: (num)
    parm y: (num)
    return: (num) ~(x|y)
    """
    
    r = 2 # TODO: edit this line so that r is equal to ~(x|y) but you are only allowed to use the ~ and & operators.
    return r


def bitwise_xor(x, y):
    """
    Performs the bitwise xor operation on x and y
    Example: bitwise_xor(4, 5) = 1
    Legal ops: ~ &
    Max ops: 14
    param x: (num)
    parm y: (num)
    return: (num) x^y
    """

    r = 2 # TODO: edit this line so that r is equal to x^y but you are only allowed to use the ~ and & operators.
    return r


def are_equal(x, y):
    """
    Checks whether x and y are equal
    Example: are_equal(5, 5) = 1, are_equal(4, 5) = 0
    Legal ops: ~ ^ | + << >> !=
    Max ops: 5
    param x: (num)
    parm y: (num)
    return: (num) 1 if x==y, 0 otherwise
    """

    r = 2 # TODO: edit this line so that r is equal to 1 if x and y are equal and 0 otherwise. You cannot use if/else statements. You can only use the operators ~ & ^ | + << >> !=
    return r


def negate(x):
    """
    Negates x
    Example: negate(47) = -47, negate(-47) = 47, negate(0) = 0
    Legal ops: ~ & ^ | + << >>
    Max ops: 5
    param x: (num)
    return: (num) -x
    """

    r = 2 # TODO: edit this line so that r is equal to -x. You cannot use if/else statements. You can only use the operators ~ & ^ | + << >>
    return r


def is_even(x):
    """
    Checks whether x is even
    Example: is_even(47) = 0, is_even(48) = 1
    Legal ops: ~ & ^ | + << >>
    Max ops: 5
    param x: (num)
    return: (num) 1 if x is even, 0 otherwise
    """
    
    r = 2 # TODO: edit this line so that r is equal to 1 if x is even 0 otherwise. You cannot use if/else statements. You can only use the operators ~ & ^ | + << >>
    return r



def absolute(x):
    """
    Returns the absolute value of x
    Example: absolute(-47) = 47, absolute(47) = 47, absolute(0) = 0
    Legal ops: ~ & ^ | + << >> != bit_length()
    Max ops: 10
    param x: (num)
    return: (num) abs(x)
    """
    
    r = 2 # TODO: edit this line so that r is equal to the absolute value of x. You cannot use if/else statements. You can only use the operators ~ & ^ | + << >> !=
    return r


def least_significant_bit(x):
    """
    Isolates the least significant set bit, that is the right-most bit that is set to 1 in the binary representation.
    Example: least_significant_bit(48) = 16, because 48 in binary is 110000 and the 4th bit being the right-most 1 corresponds to 2^4=16.
    Similarly, least_significant_bit(-384) = 128, because -384 in two's complement is 1010000000 and the 7th bit being the right-most 1 corresponds to 2^7=128
    Legal ops: ~ & ^ | + << >> !=
    Max ops: 10
    param x: (num)
    return: (num) isolates the least significant set bit and returns its index as power of 2
    """
    
    r = 2 # TODO: edit this line so that r is equal to thleast significant set bit and returns its index as power of 2
    return r


# Tests -----------------------------------------------------------

# bitwise_and tests -----------------
def test_bitwise_and1():
    return bitwise_and(6,5) == 4

def test_bitwise_and2():
    return False

def test_bitwise_and3():
    return False

# bitwise_nor tests -----------------
def test_bitwise_nor1():
    return bitwise_nor(6,5) == -8

def test_bitwise_nor2():
    return False

def test_bitwise_nor3():
    return False

# bitwise_xor tests -----------------
def test_bitwise_xor1():
    return bitwise_xor(4,5) == 1

def test_bitwise_xor2():
    return False

def test_bitwise_xor3():
    return False

# are_equal tests -----------------
def test_are_equal1():
    return are_equal(6,0) == 0

def test_are_equal2():
    return False

def test_are_equal3():
    return False

# negate tests -----------------
def test_negate1():
    return negate(-47) == 47

def test_negate2():
    return False

def test_negate3():
    return False


# is_even tests -----------------
def test_is_even1():
    return is_even(47) == 0

def test_is_even2():
    return False

def test_is_even3():
    return False

# absolute tests -----------------
def test_absolute1():
    return absolute(-47) == 47

def test_absolute2():
    return False

def test_absolute3():
    return False

# least_significant_bit tests -----------------
def test_least_significant_bit1():
    return least_significant_bit(44) == 4

def test_least_significant_bit2():
    return False

def test_least_significant_bit3():
    return False

# TODO Write at least one more print statement per function to test your code
def test_all_functions():
    # run all bitwise_and tests
    if test_bitwise_and1() and test_bitwise_and2() and test_bitwise_and3():
        print(":) -- All bitwise_and tests passed!")
    else:
        print(":( -- bitwise_and tests did not all pass")

    # run all bitwise_nor tests
    if test_bitwise_nor1() and test_bitwise_nor2() and test_bitwise_nor3():
        print(":) -- All bitwise_nor tests passed!")
    else:
        print(":( -- bitwise_nor tests did not all pass")

    # run all bitwise_xor tests
    if test_bitwise_xor1() and test_bitwise_xor2() and test_bitwise_xor3():
        print(":) -- All bitwise_xor tests passed!")
    else:
        print(":( -- bitwise_xor tests did  all pass")

    # run all are_equal tests
    if test_are_equal1() and test_are_equal2() and test_are_equal3():
        print(":) -- All are_equal tests passed!")
    else:
        print(":( -- all_equal tests did not all pass")

    # run all negate tests
    if test_negate1() and test_negate2() and test_negate3():
        print(":) -- All are_equal tests passed!")
    else:
        print(":( --all_equal tests did not all pass")

    # run all is_even tests
    if test_is_even1() and test_is_even2() and test_is_even3():
        print(":) -- All is_even tests passed!")
    else:
        print(":( -- is_even tests did not all pass")

    # run all absolute tests
    if test_absolute1() and test_absolute2() and test_absolute3():
        print(":) -- All absolute tests passed!")
    else:
        print(":( -- absolute tests did not all pass")

    # run all least_significant_bit tests
    if test_least_significant_bit1() and test_least_significant_bit2() and test_least_significant_bit3():
        print(":) -- All least_significant_bit tests passed!")
    else:
        print(":( -- least_significant_bit tests did not all pass")

    
