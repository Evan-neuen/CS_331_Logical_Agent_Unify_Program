# Evan Neuenschwander
#

from typing import Any

def unify(symbols: dict, expr_1: list[Any], expr_2: list[Any], subs: list[Any]) -> bool:
    """Unify expr_1 and expr_2. Add all substitutions to the argument subs.

    Args:
      symbols: A dictionary with 4 properties containing the symbols used in expr_1 and expr_2.
      expr_1: The first expression.
      expr_2: The second expression.
      subs: A list, initially empty. If the unification is successful, your code
          must populate subs with the substitutions corresponding to an MGU for
          the 2 expressions.

    Returns:
      True if unification succeeds, False otherwise.
    """
    if not expr_1 and not expr_2:
        return True
    elif not expr_1 or not expr_2:
        return False
    elif type(expr_1) is str and type(expr_2) is str:
        if expr_1 == expr_2:
            return True
        elif expr_1 in symbols['variables'] and expr_2 in symbols['variables']:
            mgu = [expr_1, expr_2]
            subs.append(mgu)
            return True
        elif expr_1 in symbols['variables'] and expr_2 in symbols['constants']:
            mgu = [expr_1, expr_2]
            subs.append(mgu)
            return True
        elif expr_2 in symbols['variables'] and expr_1 in symbols['constants']:
            mgu = [expr_2, expr_1]
            subs.append(mgu)
            return True
        else:
            return False
    elif expr_1 in symbols['variables']:
        if deepGroupCheck(expr_2, expr_1):
            return False
        else:
            mgu = [expr_1, expr_2]
            subs.append(mgu)
            return True
    elif expr_2 in symbols['variables']:
        if deepGroupCheck(expr_1, expr_2):
            return False
        else:
            mgu = [expr_2, expr_1]
            subs.append(mgu)
            return True
    elif expr_1 in symbols['constants'] or expr_2 in symbols['constants']:
        return False
    else:
        head_1 = expr_1[0]
        head_2 = expr_2[0]
        subs_1 = subs
        result_1 = unify(symbols, head_1, head_2, subs_1)
        if not result_1:
            return False
        tail_1 = expr_1[1:]
        tail_2 = expr_2[1:]
        if subs_1:
            tail_1_new = applySub(subs_1, tail_1)
            tail_2_new = applySub(subs_1, tail_2)
        else:
            tail_1_new = tail_1
            tail_2_new = tail_2
        subs_2 = subs
        result_2 = unify(symbols, tail_1_new, tail_2_new, subs_2)
        if not result_2:
            return False
        else:
            mgu = subs_1 + subs_2
            subs = mgu
            return True

def applySub(subs, value):
    if isinstance(value, str):
        for var, newVal in subs:
            if value == var:
                value = newVal
        return value
    elif isinstance(value, list):
        return [applySub(subs, v) for v in value]


def deepGroupCheck(group, value):
    if value in group:
        return True
    else:
        return any(deepGroupCheck(subgroup, value) for subgroup in group if isinstance(subgroup, list))

