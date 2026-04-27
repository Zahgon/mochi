"""Import a Python object made by compiling a Mochi file.
"""

import os

from mochi.core import init, pyc_compile_monkeypatch


def get_function(name, file_path):
    """Python function from Mochi.

    Compiles a Mochi file to Python bytecode and returns the
    imported function.
    """
    pass


def get_module(full_name, file_path):
    """Python function from Mochi.

    Compiles a Mochi file to Python bytecode and returns the
    Python module.
    """
    pass

init()
