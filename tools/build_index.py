"""The list of infographics, read from build_library.py so that the guide and the deck always match."""
import ast, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_library.py")).read()
node = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "IG")
IG = [tuple(ast.literal_eval(e) for e in (t.elts[0], t.elts[2], t.elts[3], t.elts[4])) for t in node.value.elts]
