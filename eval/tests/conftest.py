import sys
import pathlib

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))           # for `import helpers`
sys.path.insert(0, str(here.parent))    # for `import validate`
