from abc import ABCMeta, abstractmethod
import uuid

import eventlet

from .message import (Down, Monitor, Unmonitor, Cancel, Kill, Fork,
                      ForkWithMonitor, ForkResponse)
from .mailbox import Mailbox, AckableMailbox, LocalMailbox, Receiver


_actor_map = {}

_actor_pool = eventlet.GreenPool(size=1000000)


class ActorBase(Receiver, metaclass=ABCMeta):
    @abstractmethod
    def encode(self):
        pass

    @staticmethod
    @abstractmethod
    def decode(params):
        pass


class Actor(ActorBase):
    __slots__ = ['_ack', '_inbox', '_outbox',
                 '_callback', '_greenlet', '_observers']

    def __init__(self, callback, mailbox=None):
        if mailbox is None:
            mailbox = LocalMailbox()
        assert isinstance(mailbox, Mailbox)
        self._ack = isinstance(mailbox, AckableMailbox)
        self._inbox = mailbox
        self._outbox = mailbox
        self._callback = callback
        self._greenlet = None
        self._observers = {}

    def run(self, *args, **kwargs):
        pass

    def spawn(self, *args, **kwargs):
        pass

    def _link(self, func, *args, **kwargs):
        pass

    def _unlink(self, func, *args, **kwargs):
        pass

    def _cancel(self, *throw_args):
        pass

    def _kill(self, *throw_args):
        pass

    def wait(self):
        pass

    def send(self, message):
        pass

    def receive(self):
        pass

    def ack_last_msg(self):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __del__(self):
        del self._observers

    def __str__(self):
        return str(id(self._greenlet)) + '@' + str(self._inbox)

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._inbox == other._inbox)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(str(self))


def observe(target, observer):
    pass


def make_ref():
    pass

default_mailbox = LocalMailbox()


def send(message, target=None):
    pass


def recv(target=None):
    pass


def ack_last_msg(target=None):
    pass


def ack():
    pass


def link(receiver: Receiver):
    pass

monitor = link


def unlink(receiver: Receiver):
    pass

unmonitor = unlink


def cancel(receiver: Receiver):
    pass


def kill(receiver: Receiver):
    pass


def fork(receiver: Receiver, func, *args, **kwargs):
    pass


def fork_with_monitor(receiver: Receiver, func, *args, **kwargs):
    pass


def self():
    pass


def spawn(func, *args, **kwargs):
    pass


def spawn_with_mailbox(func, mailbox, *args, **kwargs):
    pass


def sleep(seconds):
    pass


def wait_all():
    pass


def wait(actor):
    pass
