#!/usr/bin/env python
import sys
from types import FunctionType
from functools import reduce, partial
from itertools import chain
from operator import concat, add
from collections import Iterator, Iterable, Sequence, MutableSequence
from io import StringIO

from pyrsistent import pmap

from mochi.parser import lex
from .utils import issequence, issequence_except_str, is_tuple_or_list
from .constants import *
from .exceptions import UnquoteSplicingError, DuplicatedDefError, ReadError
from .global_env import global_env, global_mod
from .translation import binding_name_set_stack, translator, Keyword, parse


def builtin(func):
    pass


def builtin_rename(new_name):
    def _builtin(func):
        pass
    pass


#@builtin_rename('uniq')
#@builtin_rename('gensym')


@builtin
def flip(func):
    pass


@builtin
def bind(next_func, input):
    pass


@builtin
def mapchain(func, iterable):
    pass


@builtin
def mapcat(func, iterable):
    pass


@builtin
def mapadd(func, iterable):
    pass


@builtin_rename('on_err')
def handle(onerror, func, *args, **kwargs):
    pass


@builtin
def protect(during_func, after_func):
    pass


@builtin
def err(message, exc_type=Exception):
    pass


@builtin
def details(exc):
    pass


@builtin
def ignore(func, default, *args, **kwargs):
    pass


@builtin
def silent(func, *args, **kwargs):
    pass


@builtin
def gen_with(context, func):
    pass


#@builtin_rename('with')
#def _with(context, func):
#    with context:
#        return func(context)


@builtin
def gen(func, iterable):
    pass


@builtin
def each_with_index(iterable, func):
    pass


@builtin
def dorun(iterable):
    pass


@builtin
def require_py_module(*target_symbols):
    pass


@builtin
def _require_py_module(target_symbols):
    pass


@builtin
def cons(head, tail):
    pass


@builtin
def conj(seq, item):
    pass


@builtin
@builtin_rename('first')
def car(seq):
    pass


@builtin
@builtin_rename('rest')
def cdr(seq):
    pass


@builtin
def last(seq):
    pass


@builtin
def chunks(l, n):
    pass


def symbolp(obj):
    pass


def symbol_to_string(sym):
    pass


def string_to_symbol(str):
    pass


def to_obj(tkn, lineno):
    pass


class SexpReader(object):
    def __init__(self, port):
        object.__init__(self)
        self.port = port
        self.nest_level = 0
        self.line = 1
        self.commands = ("'", '(', ',', '`', '"', ';', '@', '~', '[', '{')
        self.white_spaces = (' ', '\r', '\n', '\t')
        self.separations = self.commands + self.white_spaces + (')', '~', ']', '}', EOF, '#')
        self.reader = SexpReader
        self.reader_macro_table = {
            '(': self.make_list_macro,
            '{': self.make_dict_macro,
            '!': self.make_ref_macro,
            'r': self.make_regexp_macro
        }

    def make_list_macro(self):
        pass

    def make_dict_macro(self):
        pass

    def make_regexp_macro(self):
        pass

    def make_ref_macro(self):
        pass

    def has_reader_macro(self, char):
        pass

    def get_reader_macro(self, char):
        pass

    def get_str(self):
        pass

    def skip_white_spaces(self):
        pass

    def skip_until_newline(self):
        pass

    def read_until_separation(self):
        pass

    def read_delimited_list(self, right_delim):
        pass

    def _compute_underscore_max_num(self, exps):
        pass

    def _create_underscore_args(self, exps):
        pass

    def get_sexp(self, tkn=None):
        pass


#---------------------------------------------------------
# Port Classes
class InputPort(object):
    def __init__(self, file=sys.__stdin__):
        self._closed = False
        self.file = file
        self.filename = '<string>' if isinstance(file, StringIO) else file.name
        self.buffer = ''

    def get_char(self):
        pass

    def next_char(self):
        pass

    def next_next_char(self):
        pass

    def _read(self):
        pass

    def _close(self):
        pass


class OutputPort(object):
    def __init__(self, file=sys.__stdout__):
        self.file = file

    def display(self, arg):
        pass

    def write(self, obj):
        pass


current_input_port = InputPort()
current_output_port = OutputPort()
current_error_port = OutputPort(file=sys.__stderr__)


@builtin
def display(obj):
    pass


@builtin
def write(obj, end='\n'):
    pass


@builtin
def format(s, *args, **kwargs):
    pass


@builtin
def zero(arg):
    pass


@builtin
def positive(arg):
    pass


@builtin
def negative(arg):
    pass


@builtin
def odd(arg):
    pass


@builtin
def even(arg):
    pass


@builtin
def caar(seq):
    pass


@builtin
@builtin_rename('second')
def cadr(seq):
    pass


@builtin
def cdar(seq):
    pass


@builtin
def cddr(seq):
    pass


@builtin
def caaar(seq):
    pass


@builtin
def caadr(seq):
    pass


@builtin
def cadar(seq):
    pass


@builtin
@builtin_rename('third')
def caddr(seq):
    pass


@builtin
@builtin_rename('fourth')
def cadddr(seq):
    pass


@builtin
def cdaar(seq):
    pass


@builtin
def cdadr(seq):
    pass


@builtin
def cddar(seq):
    pass


@builtin
def cdddr(seq):
    pass


@builtin
def null(obj):
    pass


@builtin
class cell(Sequence):
    __slots__ = ('_head', '_tail')

    def __init__(self, head, tail=None):
        self._head = head
        if isinstance(tail, cell) or (tail is None):
            self._tail = tail
        else:
            raise TypeError('tail: expected None or cell, but ' + type(tail) + ' found')

    def __getitem__(self, index):
        if isinstance(index, slice):
            start = index.start
            pos_index = start if start >= 0 else self.__len__() + start
        else:
            start = None
            pos_index = index if index >= 0 else self.__len__() + index

        item = self
        while pos_index > 0:
            if isinstance(item, cell):
                item = item._tail
            else:
                raise IndexError('index out of range')
            pos_index -= 1

        if start is None:
            if item is None:
                raise IndexError('index out of range')
            return item._head

        return item

    def __len__(self):
        length = 0
        item = self
        while True:
            if isinstance(item, cell):
                item = item._tail
                length += 1
            else:
                return length

    def __repr__(self):
        repr_strs = ['L(']
        for item in self:
            repr_strs.append(repr(item))
            repr_strs.append(' ')
        if len(repr_strs) == 0:
            repr_strs.append(')')
        else:
            repr_strs[-1] = ')'

        return ''.join(repr_strs)


@builtin_rename('clist')
@builtin_rename('cell*')
def make_cell_list(*args):
    pass


@builtin
class lazyseq(Sequence):
    def __init__(self, iterable):
        self._cache = []
        self._iterator = iter(iterable)

    def __getitem__(self, index):
        if isinstance(index, slice):
            start = index.start if index.start >= 0 else len(self) + index.start
            stop = len(self) if index.stop is None else index.stop if index.stop >= 0 else len(self) + index.stop
            try:
                len_cache = len(self._cache)
                while len_cache < stop:
                    self._cache.append(next(self._iterator))
                    len_cache += 1
            except StopIteration:
                raise IndexError('index out of range')
            return self._cache[slice(start, stop, index.step)]
        else:
            pos_index = index if index >= 0 else len(self) + index
            try:
                len_cache = len(self._cache)
                while len_cache <= pos_index:
                    self._cache.append(next(self._iterator))
                    len_cache += 1
            except StopIteration:
                raise IndexError('index out of range')
            return self._cache[pos_index]

    def __len__(self):
        self._cache.extend(list(self._iterator))
        return len(self._cache)

    def __repr__(self):
        return 'lazyseq(' + repr(self._iterator) + ')'

    def __call__(self, index, *rest):
        len_rest = len(rest)
        if len_rest == 1:
            return self.__getitem__(slice(index, rest[0]))
        elif len_rest == 2:
            return self.__getitem__(slice(index, rest[0], rest[1]))
        elif len_rest >= 3:
            slice(index, *rest)
        else:
            return self.__getitem__(index)


@builtin
def table(*keyvalues, **somedict):
    pass


@builtin
def listtab(lis):
    pass


@builtin
def tablist(tabl):
    pass


@builtin
def getslice(seq, start, end=None, step=1):
    pass


@builtin
def curried(func):
    pass


@builtin
def rcurried(func):
    pass


@builtin
def auto_partial(func):
    def _partial(*args):
        pass
    pass


@builtin
def apply(func, args, kwargs=None):
    pass


@builtin
def compose(*funcs, unpack=False):
    def composed_func(*args, **kwargs):
        pass
    pass


@builtin
def conjoin(*funcs):
    def conjoined_func(*args, **kwargs):
        pass
    pass


@builtin
def disjoin(*funcs):
    def disjoined_func(*args, **kwargs):
        pass
    pass


@builtin
def compare(comparer, scorer):
    pass


@builtin
def complement(func):
    pass


@builtin
def ref(value):
    # getter
    def _0():
        pass
    def _1(update_func):
        pass
    pass


#@builtin_rename('set!')
#def update_ref(ref, update_func):
#    return ref[1](update_func)


def _check_duplicated_binding_name(symbol, filename, lis):
    pass


def check_duplicated_binding_name(symbol, filename):
    pass
    # return _check_duplicated_binding_name(symbol, filename, binding_name_set_stack)


def check_duplicated_binding_name_outer(symbol, filename):
    pass


def check_duplicated_binding(sexps, filename):
    pass


@builtin
def unquote_splice(lis):
    pass


@builtin
def tuple_it(obj):
    pass


def eval_tokens(tokens, globals=global_env, locals=None):
    pass


@builtin_rename('eval')
def eval_code_block(block, globals=global_env, locals=None):
    pass


def eval_sexp_str(sexp_str):
    pass


@builtin_rename('_del_hidden_var')
def del_hidden_var(name):
    pass


@builtin_rename('_get_hidden_vars')
def get_hidden_vars():
    pass


@builtin_rename('delitem')
def _del(name, env):
    pass


@builtin_rename('macex1')
@builtin_rename('macroexpand_1')
def macroexpand1(exp):
    pass


@builtin
@builtin_rename('macex')
def macroexpand(exp):
    pass


@builtin
def is_macro(func):
    pass


@builtin
def is_function(func):
    pass


@builtin
def iter_except(func, exc):
    pass


@builtin
def assert_equal(value1, value2):
    pass


@builtin
def assert_not_equal(value1, value2):
    pass


@builtin
def assert_none(value):
    pass


@builtin
def assert_not_none(value):
    pass


@builtin
def assert_same(value1, value2):
    pass


@builtin
def assert_not_same(value1, value2):
    pass
