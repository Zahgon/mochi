import ast
from collections import Iterable, Sequence, MutableSequence
from functools import reduce
from pathlib import Path
from os import chdir
from os.path import normpath, abspath

import astunparse

from mochi import GE_PYTHON_34, IS_PYPY
from mochi.parser import Symbol, Keyword, parse, lex, get_temp_name
from .utils import issequence_except_str
from .constants import *
from .exceptions import MochiSyntaxError, DuplicatedDefError
from .global_env import global_env


if GE_PYTHON_34:
    expr_and_stmt_ast = (ast.Expr, ast.If, ast.For, ast.FunctionDef, ast.Assign, ast.Delete, ast.Try, ast.Raise,
                         ast.With, ast.While, ast.Break, ast.Return, ast.Continue, ast.ClassDef,
                         ast.Import, ast.ImportFrom, ast.Pass, ast.Assert)
else:
    expr_and_stmt_ast = (ast.Expr, ast.If, ast.For, ast.FunctionDef, ast.Assign, ast.Delete, ast.TryFinally,
                         ast.TryExcept, ast.Raise, ast.With, ast.While, ast.Break, ast.Return, ast.Continue,
                         ast.ClassDef, ast.Import, ast.ImportFrom, ast.Pass)

syntax_table = {}


#-- double builtins :(
def chunks(l, n):
    pass

def tuple_it(obj):
    pass

#---

def syntax(*names):
    def _syntax(func):
        pass
    pass

required_filenames_stack = [set()]


def lexical_scope_for_require(func):
    def _lexical_scope(*args, **kwargs):
        pass
    pass


def lexical_scope(quasi=False):
    def _lexical_scope(func):
        def __lexical_scope(*args, **kwargs):
            pass
        pass
    pass


def flatten_list(lis):
    pass


def add_binding_name(binding_name, file_name):
    pass


class Translator(object):
    def __init__(self, macro_table={}, filename='<string>'):
        self.hidden_vars = []
        self.macro_table = macro_table
        self.filename = filename

    def translate_block(self, mochi_block, filename='<string>',
                        show_tokens=False):
        """Translate sexpressions into a Python AST.
        """
        pass

    def translate_file(self, filename, show_tokens=False):
        """Translate a Mochi file into a Python AST.
        """
        pass

    def translate_loaded_file(self, filename, show_tokens=False):
        pass

    def translate_required_file(self, filename):
        pass

    def translate_loaded_files(self, file_paths):
        pass

    def translate_required_files(self, file_paths):
        pass

    def translate_sexp_to_interact(self, sexp):
        pass

    def translate_sexp(self, sexp):
        # TODO value
        pass

    def is_self_evaluating(self, exp):
        pass

    def translate_self_evaluating(self, exp):
        pass

    def _translate_items(self, items):
        pass

    def is_variable(self, exp):
        pass

    def is_get_attrs(self, exp):
        pass

    def translate_ref(self, exp):
        pass

    def translate_atom(self, exp):
        pass

    @syntax('_val')
    def translate_def(self, exp):
        pass

    def create_assign_target(self, symbol):
        pass

    def create_assign_targets(self, seq):
        pass

    #@syntax('set')
    def translate_assign(self, exp, visible=True):
        pass

    #@syntax('del')
    #def translate_del(self, exp):
    #    return (ast.Delete(targets=[ast.Name(id=exp[1].name,
    #                                         lineno=exp[1].lineno,
    #                                         col_offset=exp[1].col_offset,
    #                                         ctx=ast.Del())],
    #                       lineno=exp[0].lineno,
    #                       col_offset=exp[0].col_offset),), self.translate_ref(NONE_SYM)[1]

    @syntax('yield')
    def translate_yield(self, exp):
        pass

    @syntax('yield_from')
    def translate_yield_from(self, exp):
        pass

    def _translate_args(self, args):
        pass

    def _translate_sequence(self, exps, enclose=True):
        pass

    @syntax('do')
    def translate_do(self, exp, enclose=False):
        pass

    @syntax('if')
    def translate_if(self, exp):
        pass

    def _translate_if(self, exp, temp_var_symbol):
        pass

    @syntax('+', '-', '*', '/', '%', '**',
            '<<', '>>', '|', '^^', '&&', '//')
    def translate_bin_op(self, exp):
        pass

    @syntax('and', 'or')
    def translate_bool_op(self, exp):
        pass

    @syntax('==', '!=', '<', '<=', '>', '>=',
            'is', 'is_not', 'in', 'not_in')
    def translate_compare(self, exp):
        pass

    def make_return(self, exp):
        pass

    @syntax('for', 'each')
    def translate_foreach(self, exp):
        pass

    @syntax('while')
    def translate_while(self, exp):
        pass

    @syntax('break')
    def translate_break(self, exp):
        pass

    @syntax('continue')
    def translate_continue(self, exp):
        pass

    def _translate_get_index(self, exp):
        pass

    def _translate_get_slice(self, lineno, target, start=None, stop=None, step=None):
        pass

    @syntax('get')
    def translate_get(self, exp):
        pass

    @syntax('car', 'first')
    def translate_car(self, exp):
        pass

    @syntax('cdr', 'rest')
    def translate_cdr(self, exp):
        pass

    @syntax('last')
    def translate_last(self, exp):
        pass

    @syntax('cadr')
    def translate_cadr(self, exp):
        pass

    @syntax('getattr')
    def translate_getattr(self, exp):
        pass

    @syntax('with_decorator')
    def translate_with_decorator(self, exp):
        pass

    class DuplicatedBindingChecker(ast.NodeTransformer):
        def __init__(self, filename):
            self.filename = filename

        @lexical_scope()
        def visit_ClassDef(self, node):
            pass

        @lexical_scope(quasi=True)
        def visit_If(self, node):
            pass

        def create_init_assign(self, node):
            pass

        @lexical_scope()
        def visit_FunctionDef(self, node):
            pass

        def visit_Assign(self, node):
            pass

        def visit_ExceptHandler(self, node):
            pass

    def _check_duplicated_binding(self, func_ast):
        pass

    class SelfTailRecursiveCallTransformer(ast.NodeTransformer):

        optimized = False

        def __init__(self, target_func):
            self.target_func = target_func

        def visit_FunctionDef(self, node):
            pass

        def visit_Return(self, node):
            pass

    def _tail_recursion_optimize(self, func_ast):
        pass

    def _tail_to_return_s(self, exps):

        def except_tail_to_return(except_exp):
            pass
        pass

    @syntax('return')
    def translate_return(self, exp):
        pass

    def _translate_handler(self, exp):
        pass

    def _translate_handlers(self, exps):
        pass

    @syntax('try')
    def translate_try(self, exp):
        pass

    @syntax('with')
    def translate_with(self, exp):
        pass

    def translate_with_34(self, exp):
        pass

    def translate_with_old(self, exp):
        pass

    @syntax('raise')
    def translate_raise(self, exp):
        pass

    @syntax('def')
    @lexical_scope_for_require
    def translate_defun(self, exp, decorator_exps=None, visible=True):
        pass

    def _generate_new_method_def(self, cls_name, members_exp):
        pass

    @syntax('vector')
    def translate_vector(self, exp):
        pass

    @syntax('assert')
    def translate_assert(self, exp):
        pass

    @syntax('record')
    def translate_record(self, exp):
        pass

    @syntax('class')
    def translate_class(self, exp):
        pass

    @syntax('import')
    def translate_import(self, exp):
        pass

    @syntax('from_import')
    def translate_from(self, exp):
        pass

    def is_macro(self, exp):
        pass

    def has_macro(self, name):
        pass

    def add_macro(self, name, macro_func):
        pass

    def expand_macro(self, name, args):
        pass

    @syntax('mac')
    def translate_def_macro(self, exp):
        pass

    def translate_apply(self, exp):
        pass

    @syntax('fn')
    def translate_fn(self, exp):
        pass

    @syntax('make_tuple')
    @syntax('make_pvector')
    def translate_make_pvector(self, exp):
        pass

    @syntax('make_list')
    def translate_make_list(self, exp):
        pass

    @syntax('quote')
    def translate_quote(self, exp):
        pass

    def call_unquote_splicing(self, list_ast):
        pass

    @syntax('quasiquote')
    def translate_quasi_quote(self, exp):
        pass

    def enclose(self, py_ast, flag):

        pass

    def translate(self, exp, enclose=True, quoted=False, quasi_quoted=False):
        pass


class Scope(dict):
    def __init__(self, quasi=False):
        self.quasi = quasi
        self.children = []

    def add_child(self, child):
        pass

    def merge_children(self):
        pass

    def add_binding_name(self, binding_name, file_name):
        # TODO _gs
        pass

# 'translator' and 'bindingNameSetStack' is a global variable.
translator = Translator()
global_scope = Scope()
for name in global_env.keys():
    global_scope.add_binding_name(name, "<builtin>")
binding_name_set_stack = [global_scope]


INIT_CODE = """
from mochi.core import init

init()
"""


def ast2py(ast, mochi_env='', add_init=False):
    """Translate Python AST to Python code.

    :param ast: Python AST
    :param env: Mochi environment such monkey patch
    :param add_init: Add Mochi intialization or not
    :return: Python source code
    """
    pass
