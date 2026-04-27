import warnings
from collections import Sequence

import rply
from rply import ParserGenerator

from mochi import __version__

name_seq = 0


def get_temp_name():
    pass


class ParsingError(Exception):
    def __init__(self, file_path, lineno=1, colno=1):
        self.file_path = file_path
        self.lineno = lineno
        self.colno = colno

    def __str__(self):
        return 'ParsingError: file=' \
               + self.file_path\
               + ' lineno='\
               + str(self.lineno)\
               + ' colno='\
               + str(self.colno)


def parse(lexer, filename="<string>"):
    pass


class Symbol(object):
    def __init__(self, name, lineno=0, col_offset=0):
        self.name = name
        self.outer_name = name
        self.lineno = lineno
        self.col_offset = col_offset

    def eval(self, env):
        pass

    def __repr__(self):
        return self.outer_name

    def __str__(self):
        return self.outer_name

    def __eq__(self, other):
        if type(other) is not Symbol:
            return False
        if self.name == other.name:
            return True
        else:
            return False

    def __hash__(self):
        return (self.name.__hash__() << 16) + self.outer_name.__hash__()


class Keyword(object):
    def __init__(self, name, lineno=0, col_offset=0):
        self.name = name
        self.lineno = lineno
        self.col_offset = col_offset
        self.repr = ':' + self.name

    def __repr__(self):
        return self.repr

    def __str__(self):
        return self.name

    def __call__(self, table):
        return table[self.name]

    def __eq__(self, other):
        if type(other) is not Keyword:
            return False
        if self.name == other.name:
            return True
        else:
            return False

    def __hash__(self):
        return self.name.__hash__()


pg = ParserGenerator(['NUMBER', 'OPPLUS', 'OPMINUS', 'OPTIMES', 'OPDIV', 'OPLEQ', 'OPGEQ', 'OPEQ', 'OPNEQ',
                      'OPLT', 'OPGT', 'OPBITOR', 'OPPOW',
                      'OPRSHIFT', 'OPLSHIFT', 'OPFLOORDIV', 'OPBITAND', 'OPBITXOR',
                      'OPAND', 'OPOR', 'OPIS', 'NOT', 'NEWLINE', 'PERCENT', 'EXPORT', 'ASSERT',
                      'LPAREN', 'RPAREN', 'TRUE', 'FALSE', 'TQUOTE_STR', 'DQUOTE_STR', 'SQUOTE_STR',
                      'AT', 'BANG', 'DOT_NAME', 'TQUOTE_RAW_STR', 'DQUOTE_RAW_STR', 'SQUOTE_RAW_STR',
                      'NAME', 'EQUALS', 'IF', 'ELSEIF', 'ELSE', 'COLON', 'SEMI', 'DATA', 'IMPORT', 'REQUIRE',
                      'LBRACK', 'RBRACK', 'COMMA', 'DEF', 'DOC', 'CALET', 'PIPELINE', 'PIPELINE_BIND', 'PIPELINE_FIRST',
                      'PIPELINE_FIRST_BIND', 'PIPELINE_SEND', 'PIPELINE_MULTI_SEND', 'RETURN', 'VECTOR',
                      'LBRACE', 'RBRACE', 'MATCH', 'DEFM', 'RECORD', 'AMP', 'FN', 'THINARROW', 'RECEIVE',
                      'YIELD', 'FROM', 'FOR', 'IN', 'INDENT', 'DEDENT', 'TRY', 'FINALLY', 'EXCEPT', 'REF',
                      'MODULE', 'AS', 'RAISE', 'WITH', 'MACRO', 'QUOTE', 'QUASI_QUOTE', 'UNQUOTE', 'UNQUOTE_SPLICING'],
                     precedence=[('left', ['EQUALS']),
                                 ('left', ['NOT']),
                                 ('left', ['OPIS']),
                                 ('left', ['IN']),
                                 ('left', ['OPEQ', 'OPLEQ', 'OPGEQ', 'OPNEQ', 'OPLT', 'OPGT', 'OPAND', 'OPOR',
                                           'PIPELINE', 'PIPELINE_BIND', 'PIPELINE_FIRST', 'PIPELINE_FIRST_BIND',
                                           'PIPELINE_SEND', 'PIPELINE_MULTI_SEND']),
                                 ('left', ['OPPLUS', 'OPMINUS']),
                                 ('left', ['LBRACK', 'RBRACK']),
                                 ('left', ['OPTIMES', 'OPDIV', 'OPFLOORDIV', 'PERCENT', 'OPBITAND', 'OPBITOR',
                                           'OPBITXOR', 'OPPOW', 'OPRSHIFT', 'OPLSHIFT']),
                                 ('left', ['IF'])],
                     cache_id='mochi_' + __version__)


@pg.production('program : block')
def program(p):
    pass


@pg.production('block : stmts')
def block(p):
    pass


@pg.production('stmts : stmts stmt')
def stmts_b(p):
    pass


@pg.production('stmts : stmt')
def stmts_stmt(p):
    pass


@pg.production('stmt : NEWLINE')
@pg.production('stmt : SEMI')
def stmt_newline(p):
    pass


@pg.production('stmt : binop_expr')
@pg.production('stmt : let_expr')
@pg.production('stmt : deco_expr')
@pg.production('stmt : def_expr')
@pg.production('stmt : defm_expr')
@pg.production('stmt : vector_expr')
@pg.production('stmt : record_expr')
@pg.production('stmt : data_expr')
@pg.production('stmt : import_expr')
@pg.production('stmt : require_expr')
@pg.production('stmt : module_expr')
@pg.production('stmt : from_expr')
@pg.production('stmt : try_stmt')
@pg.production('stmt : with_stmt')
@pg.production('stmt : raise_stmt')
@pg.production('stmt : return_stmt')
@pg.production('stmt : macro_stmt')
@pg.production('stmt : q_stmt')
@pg.production('stmt : qq_stmt')
@pg.production('stmt : assert_stmt')
def stmt(p):
    pass


@pg.production('import_expr : IMPORT names_list')
def import_expr(p):
    pass


@pg.production('names_list : names_list COMMA names')
def names(p):
    pass


@pg.production('names_list : names')
def names_single(p):
    pass


@pg.production('names : _names')
def names(p):
    pass


@pg.production('_names : NAME')
def _names_one(p):
    pass


@pg.production('_names : _names DOT_NAME')
def _names(p):
    pass


@pg.production('require_expr : REQUIRE string')
def require_expr(p):
    pass


@pg.production('module_expr : MODULE NAME COLON NEWLINE INDENT export_cls_list block DEDENT')
def module_expr(p):
    pass


@pg.production('export_cls_list : export_cls_list NEWLINE export_cls')
def export_cls_list(p):
    pass


@pg.production('export_cls_list : export_cls')
def export_cls_list_one(p):
    pass


@pg.production('export_cls : EXPORT namelist')
def export_cls(p):
    pass


@pg.production('namelist : namelist COMMA name')
def names(p):
    pass


@pg.production('namelist : name')
def names_single(p):
    pass


@pg.production('name : NAME')
def name(p):
    pass


@pg.production('tuple_elt : binop_expr COMMA')
def tuple_elt(p):
    pass


@pg.production('from_expr : FROM names IMPORT namelist')
def from_expr(p):
    pass


@pg.production('suite : binop_expr')  # TODO multi
def suite_expr(p):
    pass


@pg.production('suite : NEWLINE INDENT stmts DEDENT')
def suite_stmts(p):
    pass


@pg.production('suite2 : NEWLINE INDENT stmts DEDENT')
def suite2_stmts(p):
    pass


@pg.production('try_stmt : TRY COLON suite2 finally_cls')
def try_finally_stmt(p):
    pass


@pg.production('try_stmt : TRY COLON suite2 except_cls_list')
def try_except_stmt(p):
    pass


@pg.production('try_stmt : TRY COLON suite2 except_cls_list finally_cls')
def try_excepts_finally_stmt(p):
    pass


@pg.production('except_cls_list : except_cls_list except_cls')
def except_cls_list(p):
    pass


@pg.production('except_cls_list : except_cls')
def except_cls_list(p):
    pass


@pg.production('except_cls : EXCEPT binop_expr AS NAME COLON suite2')
def except_cls(p):
    pass


@pg.production('finally_cls : FINALLY COLON suite2')
def finally_cls(p):
    pass


@pg.production('raise_stmt : RAISE binop_expr')
def raise_stmt(p):
    pass


@pg.production('macro_stmt : MACRO fun_header COLON suite2')
def macro_stmt(p):
    pass


@pg.production('q_stmt : QUOTE COLON suite')
def q_stmt(p):
    pass


@pg.production('quote_expr : QUOTE LPAREN binop_expr RPAREN')
def quote_expr(p):
    pass


@pg.production('qq_stmt : QUASI_QUOTE COLON suite')
def qq_stmt(p):
    pass


@pg.production('quasi_quote_expr : QUASI_QUOTE LPAREN binop_expr RPAREN')
def quasi_quote_expr(p):
    pass


@pg.production('uq_expr : UNQUOTE LPAREN binop_expr RPAREN')
def qq_stmt(p):
    pass


@pg.production('uqs_expr : UNQUOTE_SPLICING LPAREN binop_expr RPAREN')
def qq_stmt(p):
    pass


@pg.production('assert_stmt : ASSERT binop_expr')
def assert_stmt(p):
    pass


@pg.production('with_stmt : WITH with_contexts COLON suite2')
def with_stmt(p):
    pass


@pg.production('with_contexts : with_contexts COMMA with_context')
def with_contexts(p):
    pass


@pg.production('with_contexts : with_context')
def with_contexts_one(p):
    pass


@pg.production('with_context : binop_expr AS NAME')
def with_context(p):
    pass


@pg.production('return_stmt : RETURN binop_expr')
def raise_stmt(p):
    pass


def token_to_symbol(token):
    pass


def token_to_keyword(token):
    pass


@pg.production('let_expr : binop_expr EQUALS binop_expr')
def let_expr(p):
    pass


@pg.production('binding : NAME')
def binding(p):
    pass


@pg.production('expr : fn_expr')
@pg.production('expr : paren_expr')
@pg.production('expr : if_expr')
@pg.production('expr : prim_expr')
@pg.production('expr : uq_expr')
@pg.production('expr : uqs_expr')
@pg.production('expr : app_expr')
@pg.production('expr : left_app_expr')
@pg.production('expr : dict_expr')
@pg.production('expr : tuple_expr')
@pg.production('expr : match_expr')
@pg.production('expr : receive_expr')
@pg.production('expr : yield_expr')
@pg.production('expr : yield_from_expr')
@pg.production('expr : for_expr')
@pg.production('expr : block_expr')
@pg.production('expr : dot_expr')
@pg.production('expr : get_expr')
@pg.production('expr : send_msg_expr')
@pg.production('expr : quote_expr')
@pg.production('expr : quasi_quote_expr')
@pg.production('expr : id_expr')
#@pg.production('expr : app_nc_expr')
def expr(p):
    pass


@pg.production('paren_expr : LPAREN binop_expr RPAREN')
def paren_expr(p):
    pass


@pg.production('prim_expr : NUMBER')
def expr_num(p):
    pass


@pg.production('prim_expr : string')
def expr_string(p):
    pass


@pg.production('string : DQUOTE_STR')
@pg.production('string : SQUOTE_STR')
def expr_quote_str(p):
    pass


@pg.production('string : TQUOTE_STR')
def expr_triple_quote_str(p):
    pass


def quote_str(string):
    pass


@pg.production('string : DQUOTE_RAW_STR')
@pg.production('string : SQUOTE_RAW_STR')
def expr_quote_raw_str(p):
    pass


@pg.production('string : TQUOTE_RAW_STR')
def expr_triple_quote_raw_str(p):
    pass


@pg.production('prim_expr : bool_expr')
def expr_false(p):
    pass


@pg.production('bool_expr : TRUE')
def expr_true(p):
    pass


@pg.production('bool_expr : FALSE')
def expr_false(p):
    pass


@pg.production('id_expr : NAME')
def id_expr(p):
    pass


@pg.production('id_expr : AMP')
def id_expr(p):
    pass


@pg.production('if_expr : IF binop_expr COLON suite elseif_exprs')
def if_expr(p):
    pass


@pg.production('if_expr : IF binop_expr COLON suite elseif_exprs ELSE COLON suite')
def if_else_expr(p):
    pass


@pg.production('elseif_exprs : elseif_exprs elseif_expr')
def elseif_exprs(p):
    pass


@pg.production('elseif_exprs : elseif_expr')
def elseif_exprs_expr(p):
    pass


@pg.production('elseif_expr : ELSEIF binop_expr COLON suite')
def elseif_expr(p):
    pass


@pg.production('elseif_expr :')
def elseif_expr_empty(p):
    pass


#@pg.production('trailing_if_expr : binop_expr IF binop_expr ELSE binop_expr')
def trailing_if_expr(p):
    pass


@pg.production('yield_expr : YIELD binop_expr')
def yield_expr(p):
    pass


@pg.production('yield_from_expr : YIELD FROM binop_expr')
def yield_from_expr(p):
    pass


def issequence(obj):
    pass


def issequence_except_str(obj):
    pass


def _compute_underscore_max_num(exps):
    pass


@pg.production('dot_expr : expr DOT_NAME')
def dot_expr(p):
    pass


@pg.production('get_expr : binop_expr LBRACK binop_expr RBRACK')
def get_expr(p):
    pass


@pg.production('get_expr : binop_expr LBRACK range_start COLON range_end RBRACK')
def get_slice_expr(p):
    pass


@pg.production('get_expr : binop_expr LBRACK range_start COLON range_end COLON range_interval RBRACK')
def get_slice_expr(p):
    pass


@pg.production('range_start : ')
@pg.production('range_end : ')
@pg.production('range_interval : ')
def range_start_none(p):
    pass


@pg.production('range_start : binop_expr')
@pg.production('range_end : binop_expr')
@pg.production('range_interval : binop_expr')
def range_start_none(p):
    pass


@pg.production('send_msg_expr : expr BANG expr')
def dot_expr(p):
    pass


@pg.production('for_expr : LBRACK binop_expr FOR pattern IN binop_expr RBRACK')
def for_expr(p):
    pass


@pg.production('for_expr : LBRACK binop_expr FOR pattern IN binop_expr IF binop_expr RBRACK')
def for_expr_if(p):
    pass


@pg.production('tuple_expr : LBRACK tuple_elts binop_expr RBRACK')
def tuple_expr(p):
    pass


@pg.production('tuple_expr : LBRACK binop_expr RBRACK')
def tuple_expr_one(p):
    pass


@pg.production('tuple_expr : LBRACK tuple_elts binop_expr RBRACK')
def tuple_expr(p):
    pass


@pg.production('tuple_expr : LBRACK binop_expr RBRACK')
def tuple_expr_one(p):
    pass


@pg.production('tuple_expr : LBRACK RBRACK')
def tuple_expr_empty(p):
    pass


@pg.production('tuple_elts : tuple_elts tuple_elt')
def tuple_elts(p):
    pass


@pg.production('tuple_elts : tuple_elt')
def tuple_elts_elt(p):
    pass


@pg.production('tuple_elt : binop_expr COMMA')
def tuple_elt(p):
    pass


@pg.production('deco_expr : decorators def_expr')
def deco_expr(p):
    # return p[1][:2] + p[0] + p[1][2:]
    pass


@pg.production('decorators : decorators decorator')
def decorators(p):
    pass


@pg.production('decorators : decorator')
def decorators_single(p):
    pass


@pg.production('decorator : AT binop_expr NEWLINE')
def decorator(p):
    pass


@pg.production('def_expr : DEF fun_header doc_string COLON suite')
def fun_expr(p):
    pass


@pg.production('defm_expr : DEF NAME doc_string COLON NEWLINE INDENT defm_case_branches DEDENT')
def fun_expr(p):
    pass


@pg.production('defm_case_branches : defm_case_branches defm_case_branch')
def case_branches(p):
    pass


@pg.production('defm_case_branches : defm_case_branch')
def case_branches_branch(p):
    pass


@pg.production('defm_case_branch : defm_pattern COLON NEWLINE INDENT stmts DEDENT')
def case_branch(p):
    pass


@pg.production('defm_case_branch : defm_pattern COLON binop_expr NEWLINE')
def case_branch(p):
    pass


@pg.production('defm_case_branch : defm_pattern COLON binop_expr SEMI')
def case_branch(p):
    pass


@pg.production('defm_pattern : app_nc_args')
def pattern(p):
    pass


@pg.production('defm_pattern : pattern')
def app_args(p):
    pass


@pg.production('defm_pattern : pattern COMMA defm_pattern')
def app_args(p):
    pass


@pg.production('fun_header : NAME args')
def fun_header(p):
    pass


@pg.production('fn_expr : args THINARROW suite')
def fun_expr(p):
    pass


@pg.production('args : LPAREN list_arg_elts id_expr RPAREN')
def args(p):
    pass


@pg.production('args : LPAREN id_expr RPAREN')
def args_one(p):
    pass


@pg.production('args : LPAREN RPAREN')
def args_empty(p):
    pass


@pg.production('nc_args : list_arg_elts id_expr')
def args(p):
    pass


@pg.production('nc_args : id_expr')
def args_one(p):
    pass


@pg.production('list_arg_elts : list_arg_elts list_arg_elt')
def list_arg_elts(p):
    pass


@pg.production('list_arg_elts : list_arg_elt')
def list_arg_elts_elt(p):
    pass


@pg.production('list_arg_elt : id_expr COMMA')
def list_arg_elt(p):
    pass


def _create_underscore_args(exps):
    pass


@pg.production('block_expr : THINARROW suite')
def block_expr(p):
    pass


@pg.production('doc_string : DOC string')
@pg.production('doc_string : ')
def doc_string(p):
    pass


@pg.production('app_expr : expr app_args')
def app_expr(p):
    pass


@pg.production('app_args : LPAREN app_args_elts RPAREN')
def app_args(p):
    pass


@pg.production('app_args : LPAREN RPAREN')
def app_args(p):
    pass


@pg.production('app_args_elts : app_args_elts COMMA app_args_elt')
def app_args_elts(p):
    pass


@pg.production('app_args_elts : app_args_elt')
def app_args_elts(p):
    pass


@pg.production('app_args_elt : NAME EQUALS binop_expr')
def app_args_elt(p):
    pass


@pg.production('app_args_elt : EQUALS NAME')
def app_args_elt_short(p):
    pass


@pg.production('app_args_elt : binop_expr')
def app_args_elt(p):
    pass


@pg.production('app_expr : expr app_args fn_expr')
@pg.production('app_expr : expr app_args block_expr')
def trailing_closure_expr(p):
    pass


@pg.production('app_expr : expr app_args app_args')
@pg.production('app_expr : expr app_args app_args')
def trailing_closure_expr(p):
    pass


@pg.production('app_expr : expr app_args AT fn_expr')
@pg.production('app_expr : expr app_args AT block_expr')
def trailing_closure_expr(p):
    pass


@pg.production('app_nc_expr : expr app_nc_args')
def app_expr(p):
    pass


@pg.production('app_nc_args : app_nc_arg')
def app_args(p):
    pass


@pg.production('app_nc_args : app_nc_arg COMMA app_nc_args')
def app_args(p):
    pass


@pg.production('app_nc_arg : binop_expr')
def app_nc_arg(p):
    pass


@pg.production('left_app_expr : expr CALET left_app_fun_expr app_args')
def left_app_expr(p):
    pass


@pg.production('left_app_fun_expr : id_expr')
def left_app_fun_expr(p):
    pass


@pg.production('dict_expr : LBRACE RBRACE')
def dict_expr_empty(p):
    pass


@pg.production('dict_expr : LBRACE fields RBRACE')
def dict_expr(p):
    pass


@pg.production('fields : field')
def fields_one(p):
    pass


@pg.production('fields : list_fields field')
def fields(p):
    pass


@pg.production('list_fields : list_field')
def list_fields_one(p):
    pass


@pg.production('list_fields : list_fields list_field')
def list_fields(p):
    pass


@pg.production('list_field : field COMMA')
def list_field(p):
    pass


@pg.production('field : key COLON binop_expr')
def field(p):
    pass


@pg.production('field : EQUALS NAME')
def field(p):
    pass


@pg.production('key : binop_expr')
def key(p):
    pass


@pg.production('match_expr : MATCH binop_expr COLON NEWLINE INDENT case_branches DEDENT')
def case(p):
    pass


@pg.production('case_branches : case_branches case_branch')
def case_branches(p):
    pass


@pg.production('case_branches : case_branch')
def case_branches_branch(p):
    pass


@pg.production('case_branch : pattern COLON NEWLINE INDENT stmts DEDENT')
def case_branch(p):
    pass


@pg.production('case_branch : pattern COLON binop_expr NEWLINE')
def case_branch(p):
    pass


@pg.production('case_branch : pattern COLON binop_expr SEMI')
def case_branch(p):
    pass


# @pg.production('pattern : fn_expr')
@pg.production('pattern : prim_pattern')
@pg.production('pattern : dict_pattern')
@pg.production('pattern : sequence_pattern')
@pg.production('pattern : sequence_type_pattern')
@pg.production('pattern : type_pattern')
@pg.production('pattern : id_pattern')
@pg.production('pattern : ref_pattern')
@pg.production('pattern : and_pattern')
@pg.production('pattern : or_pattern')
@pg.production('pattern : quote_pattern')
# TODO @pg.production('defm_pattern : app_nc_args')
def pattern(p):
    pass


@pg.production('prim_pattern : NUMBER')
def pattern_num(p):
    pass


@pg.production('prim_pattern : string')
def pattern_string(p):
    pass


@pg.production('prim_pattern : bool_expr')
def pattern_bool(p):
    pass


@pg.production('dict_pattern : LBRACE RBRACE')
def dict_pattern_empty(p):
    pass


@pg.production('dict_pattern : LBRACE dict_pattern_fields RBRACE')
def dict_pattern(p):
    pass


@pg.production('dict_pattern_fields : dict_pattern_field')
def fields_one(p):
    pass


@pg.production('dict_pattern_fields : dict_pattern_list_fields dict_pattern_field')
def fields(p):
    pass


@pg.production('dict_pattern_list_fields : dict_pattern_list_field')
def list_fields_one(p):
    pass


@pg.production('dict_pattern_list_fields : dict_pattern_list_fields dict_pattern_list_field')
def list_fields(p):
    pass


@pg.production('dict_pattern_list_field : dict_pattern_field COMMA')
def list_field(p):
    pass


@pg.production('dict_pattern_field : dict_pattern_key COLON pattern')
def field(p):
    pass


@pg.production('dict_pattern_field : EQUALS NAME')
def field(p):
    pass


@pg.production('dict_pattern_key : binop_expr')
def key(p):
    pass


@pg.production('id_pattern : NAME')
def id_pattern(p):
    pass


@pg.production('id_pattern : AMP')
def id_pattern(p):
    pass


@pg.production('sequence_pattern : LBRACK sequence_pattern_elts pattern RBRACK')
def sequence_pattern(p):
    pass


@pg.production('sequence_pattern : LBRACK pattern RBRACK')
def sequence_pattern_one(p):
    pass


@pg.production('sequence_pattern : LBRACK RBRACK')
def sequence_pattern_empty(p):
    pass


@pg.production('sequence_pattern_elts : sequence_pattern_elts sequence_pattern_elt')
def sequence_pattern_elts(p):
    pass


@pg.production('sequence_pattern_elts : sequence_pattern_elt')
def sequence_pattern_elts_elt(p):
    pass


@pg.production('sequence_pattern_elt : pattern COMMA')
def sequence_pattern_elt(p):
    pass


@pg.production('sequence_type_pattern : names LPAREN sequence_pattern_elts pattern RPAREN')
def sequence_type_pattern(p):
    pass


@pg.production('sequence_type_pattern : names LPAREN pattern RPAREN')
def sequence_type_pattern_one(p):
    pass


@pg.production('and_pattern : pattern OPAND pattern')
def and_pattern(p):
    pass


@pg.production('or_pattern : pattern OPOR pattern')
def or_pattern(p):
    pass


@pg.production('type_pattern : NAME pattern')
def type_pattern(p):
    pass


@pg.production('ref_pattern : REF NAME')
def ref_pattern(p):
    pass


@pg.production('quote_pattern : QUOTE LPAREN pattern RPAREN')
def quote_pattern(p):
    pass


@pg.production('receive_expr : RECEIVE COLON NEWLINE INDENT case_branches DEDENT')
def case(p):
    pass


@pg.production('vector_expr : VECTOR NAME LBRACK vector_type RBRACK')
def vector_expr(p):
    pass


@pg.production('vector_type : binop_expr')
def vector_type(p):
    pass


@pg.production('record_expr : RECORD NAME')
def record_expr(p):
    pass


@pg.production('record_expr : RECORD NAME OPLT NAME')
def record_expr(p):
    pass


@pg.production('record_expr : RECORD NAME LPAREN record_fields RPAREN')
def record_expr(p):
    pass


@pg.production('record_expr : RECORD NAME LPAREN record_fields RPAREN OPLT NAME')
def record_expr(p):
    pass


@pg.production('record_expr : RECORD NAME COLON NEWLINE INDENT record_body DEDENT')
def record_expr(p):
    pass


@pg.production('record_expr : RECORD NAME OPLT NAME COLON NEWLINE INDENT record_body DEDENT')
def record_expr(p):
    pass


@pg.production('record_expr : RECORD NAME LPAREN record_fields RPAREN COLON NEWLINE INDENT record_body DEDENT')
def record_expr(p):
    pass


@pg.production('record_expr : RECORD NAME LPAREN record_fields RPAREN OPLT NAME COLON NEWLINE INDENT record_body DEDENT')
def record_expr(p):
    pass


@pg.production('record_body : def_expr')
def record_body(p):
    pass


@pg.production('record_body : record_body def_expr')
def record_body(p):
    pass


@pg.production('record_fields : record_field')
def record_expr(p):
    pass


@pg.production('record_fields : record_field COMMA record_fields')
def record_expr(p):
    pass


@pg.production('record_field : id_expr')
def record_expr(p):
    pass


@pg.production('record_field : id_expr COLON binop_expr')
def record_expr(p):
    pass


@pg.production('data_expr : DATA NAME COLON NEWLINE INDENT data_record_expr_list DEDENT')
def data_expr(p):
    pass


@pg.production('data_record_expr_list : data_record_expr')
def record_expr(p):
    pass


@pg.production('data_record_expr_list : data_record_expr data_record_expr_list')
def record_expr(p):
    pass


@pg.production('data_record_expr : NAME LPAREN record_fields RPAREN NEWLINE')
def record_expr(p):
    pass


@pg.production('binop_expr : NOT binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr OPPLUS binop_expr')
@pg.production('binop_expr : binop_expr OPMINUS binop_expr')
@pg.production('binop_expr : binop_expr OPTIMES binop_expr')
@pg.production('binop_expr : binop_expr PERCENT binop_expr')
@pg.production('binop_expr : binop_expr OPDIV binop_expr')
@pg.production('binop_expr : binop_expr OPLEQ binop_expr')
@pg.production('binop_expr : binop_expr OPGEQ binop_expr')
@pg.production('binop_expr : binop_expr OPEQ binop_expr')
@pg.production('binop_expr : binop_expr OPNEQ binop_expr')
@pg.production('binop_expr : binop_expr OPLT binop_expr')
@pg.production('binop_expr : binop_expr OPGT binop_expr')
@pg.production('binop_expr : binop_expr OPBITOR binop_expr')
@pg.production('binop_expr : binop_expr OPBITXOR binop_expr')
@pg.production('binop_expr : binop_expr OPBITAND binop_expr')
@pg.production('binop_expr : binop_expr OPFLOORDIV binop_expr')
@pg.production('binop_expr : binop_expr OPPOW binop_expr')
@pg.production('binop_expr : binop_expr OPRSHIFT binop_expr')
@pg.production('binop_expr : binop_expr OPLSHIFT binop_expr')
@pg.production('binop_expr : binop_expr OPAND binop_expr')
@pg.production('binop_expr : binop_expr OPOR binop_expr')
@pg.production('binop_expr : binop_expr OPIS binop_expr')
@pg.production('binop_expr : binop_expr IN binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr NOT IN binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr PIPELINE binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr PIPELINE_BIND binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr PIPELINE_FIRST binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr PIPELINE_FIRST_BIND binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr PIPELINE_SEND binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : binop_expr PIPELINE_MULTI_SEND binop_expr')
def binop_expr(p):
    pass


@pg.production('binop_expr : expr')
def binop_expr(p):
    pass



