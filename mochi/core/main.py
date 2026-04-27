import argparse
from pathlib import Path
import sys
import os
from platform import platform, system
import traceback

import astunparse

from mochi import __version__, IS_PYPY, GE_PYTHON_34, GE_PYTHON_33
from mochi.parser import lex, REPL_CONTINUE, ParsingError
from .builtins import current_error_port, eval_sexp_str, eval_tokens
from .global_env import global_env
from .translation import syntax_table, global_scope, translator, ast2py


MONKEY_PATCH_ENV = 'import_global_env_and_monkey_patch.mochi'
GLOBAL_ENV = 'import_global_env.mochi'


def output_code(code):
    pass


def output_pyc(code, buffer=sys.stdout.buffer):
    pass


def compile_file(src_path, optimize=-1, show_tokens=False):
    # binding_name_set_stack[0].update(global_env.keys())
    pass


def load_file(path, env, optimize=-1):
    pass


def execute_compiled_file(path):
    pass


def interact(show_tokens=False):
    pass


def init(no_monkeypatch=False):
    def eval_from_file(path_obj):
        pass
    pass


def _pyc_compile(in_file_name, env, out_file_name, show_tokens=False, optimize=-1):
    """Compile a Mochi file into a Python bytecode file.
    """
    pass


def pyc_compile_monkeypatch(in_file_name, out_file_name=None, show_tokens=False, optimize=-1):
    pass


def pyc_compile_no_monkeypatch(in_file_name, out_file_name=None, show_tokens=False, optimize=-1):
    pass


def make_py_source_file(mochi_file_name, python_file_name=None, mochi_env='',
                        add_init=False, show_tokens=False):
    """Generate Python source code from Mochi code.
    """
    pass


def pprint_ast(mochi_file_name, ast_file_name=None, show_tokens=False):
    """Generate a nicly formatted AST from Mochi code.
    """
    pass


def clean_source(source):
    # TODO: Fix AST generation so this function is not needed.
    """Dirty cleaning of dirty source."""
    pass


def parse_args():
    pass


def run_processes(cpu_nums):
    def processor(address):
        pass
    pass


def main():
    def spawn_m(fun, *args):
        pass
    pass


if __name__ == '__main__':
    main()
