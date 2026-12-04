from typing import Any, Callable, Iterable, List, Union

# A value on the stack is either an int or a signal: a function int -> int.
Signal = Callable[[int], int]
Value = Union[int, Signal]

EMPTY = None   # the empty stack


def push(stack, value):
    """Return a new stack with value on top."""
    return (value, stack)



def top(stack):
    """Return the top value of the stack."""
    return stack[0]


def rest(stack):
    """Return the stack without its top value."""
    return stack[1]


def reduce(function: Callable[[Any, Any], Any], iterable: Iterable[Any], initial: Any) -> Any:
    """Fold function over iterable, starting from initial."""
    if not iterable:
        return initial
    return reduce(function, rest(iterable), function(initial,top(iterable)))
    


def diff(f: Signal) -> Signal:
    """Return the signal g with g(x) = f(x + 1) - f(x)."""
    return lambda x: f(x+1)-f(x)


def accumulate(f: Signal) -> Signal:
    """Return the signal h with h(x) = f(0) + f(1) + ... + f(x)."""
    def helper(x):
        if x==0:
            return f(0)
        return f(x)+helper(x-1)
    return helper
 
def stacker(lst):
    if not lst:
        return None
    return push(stacker(lst[1:]), lst[0])


def step(functions: dict, words: dict) -> Callable[[Any, Any], Any]:
    """Return the combiner combine(stack, token) that reduce uses for one token."""
    def combine(stack, token):
        
        if token=="diff": return push(rest(stack),diff(top(stack)))
        elif token=="accumulate": return push(rest(stack),accumulate(top(stack)))
        elif token=="sample": 
            foo=top(rest(stack))
            val=top(stack)
            return push(rest(rest(stack)),foo(val))
        elif token=="+": return push(rest(rest(stack)),top(rest(stack))+top(stack))
        elif token=="-": return push(rest(rest(stack)),top(rest(stack))-top(stack))
        elif token=="*":return push(rest(rest(stack)),top(rest(stack))*top(stack))
        elif type(token)== int:
            return push(stack,token)
        elif token in words:
            return reduce(combine, stacker(words[token]), stack)
        elif token in functions:
            return push(stack,functions[token])

        else: pass
    return combine
    
    
def final_value(stack) -> Value:
    """Return the single value left on the stack."""
    return top(stack)



def evaluate_postfix(tokens: List[Any], functions: dict, words: dict) -> Value:
    """Evaluate the tokens and return the result, an int or a signal."""
    
        
    tokenstack = stacker(tokens)
    combiner = step(functions, words)
    
    final_stack = reduce(combiner, tokenstack, None)
    result = final_value(final_stack)

    # if callable(result):

    #     coords_stack = stacker([0, 1, 2, 3])
    #     return reduce(lambda acc, x: acc + [result(x)], coords_stack, [])
        
    return result

