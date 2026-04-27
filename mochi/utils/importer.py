import sys
from pathlib import Path
from .pycloader import get_module


def is_package(full_name):
    pass


class Loader(object):
    def __init__(self, path):
        self.path = path

    def load_module(self, full_name):
        pass


def find_file(full_name):
    pass


class Importer(object):
    def find_module(self, fullname, path=None):
        pass


def set_importer():
    pass
