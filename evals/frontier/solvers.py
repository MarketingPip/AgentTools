"""Deterministic reference tools. Only the named benchmark grammars are supported."""
import ast
import operator
import re


def arithmetic(node):
    if isinstance(node, ast.Constant) and type(node.value) is int and abs(node.value)<10000:
        return node.value
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):
        return -arithmetic(node.operand)
    if isinstance(node,ast.BinOp):
        op = {ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul}.get(type(node.op))
        if op:
            return op(arithmetic(node.left),arithmetic(node.right))
    raise ValueError("unsupported expression")


def boolean(node):
    if isinstance(node,ast.Constant) and type(node.value) is bool:
        return node.value
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.Not):
        return not boolean(node.operand)
    if isinstance(node,ast.BoolOp):
        values = [boolean(x) for x in node.values]
        return all(values) if isinstance(node.op,ast.And) else any(values)
    raise ValueError("unsupported boolean")


def navigate(text):
    direction = x = y = 0
    for step in text.split("? ",1)[1].splitlines()[0].strip(".").split(". "):
        if step == "Always face forward":
            continue
        if step.startswith("Turn "):
            direction += {"left":-1,"right":1,"around":2}[step[5:]]
            continue
        m = re.fullmatch(r"Take (\d+) steps?(?: (\w+))?",step)
        if not m:
            raise ValueError("unknown move")
        side = {None:0,"forward":0,"left":-1,"right":1,"backward":2}[m[2]]
        dx,dy = [(0,1),(1,0),(0,-1),(-1,0)][(direction+side)%4]
        x += int(m[1])*dx
        y += int(m[1])*dy
    return "Yes" if (x,y)==(0,0) else "No"


def solve(family, text):
    if family=="navigate":
        return navigate(text)
    if family=="word_sorting":
        return " ".join(sorted(text.split("List: ")[1].split()))
    if family=="web_of_lies":
        statements = text.removeprefix("Question: ").split(". ")
        truth = {}
        for sentence in statements[:-1]:
            m = re.fullmatch(r"(\w+) (?:says (\w+) )?(lies|tells the truth)",sentence)
            if not m:
                raise ValueError("unsupported statement")
            truth[m[1]] = (m[3]=="tells the truth") == (truth[m[2]] if m[2] else True)
        return "Yes" if truth[statements[-1].split()[1]] else "No"
    if family=="dyck_languages":
        stack = []
        pairs = dict(zip("([{<",")]}>" ))
        for symbol in text.split("Input: ")[1].split():
            if symbol in pairs:
                stack.append(pairs[symbol])
            elif not stack or stack.pop()!=symbol:
                raise ValueError("unbalanced prefix")
        return " ".join(reversed(stack))
    if family=="boolean_expressions":
        return str(boolean(ast.parse(text.removesuffix(" is"),mode="eval").body))
    if family=="multistep_arithmetic_two":
        return str(arithmetic(ast.parse(text.removesuffix(" ="),mode="eval").body))
    raise ValueError("unavailable")


SUPPORTED = {"navigate","word_sorting","web_of_lies","dyck_languages",
             "boolean_expressions","multistep_arithmetic_two"}
