import sys
import base64
import socket
import types
from collections import Mapping, Set
from abc import ABCMeta, abstractmethod

import cloudpickle
from msgpack import packb, unpackb, ExtType
from eventlet.queue import LightQueue
from eventlet.green import zmq
from pyrsistent import (PVector, PList, PBag,
                        pvector, pmap, pset, plist, pbag)


_native_builtin_types = (int, float, str, bool, type(None))

TYPE_PSET = 1
TYPE_PLIST = 2
TYPE_PBAG = 3
TYPE_MBOX = 4
TYPE_FUNC = 5


def decode(obj):
    pass


def encode(obj):
    pass


def decode_func(obj):
    pass


def encode_func(obj):
    pass


class Receiver(metaclass=ABCMeta):
    @abstractmethod
    def encode(self):
        pass

    @staticmethod
    @abstractmethod
    def decode(params):
        pass


class Mailbox(Receiver, metaclass=ABCMeta):
    @abstractmethod
    def put(self, message):
        pass

    @abstractmethod
    def get(self):
        pass

    @abstractmethod
    def encode(self):
        pass

    @staticmethod
    @abstractmethod
    def decode(params):
        pass

    def __ne__(self, other):
        return not self.__eq__(other)


class AckableMailbox(Mailbox,
                     metaclass=ABCMeta):
    @abstractmethod
    def put(self, message):
        pass

    @abstractmethod
    def get(self):
        pass

    @abstractmethod
    def ack(self):
        pass

    @abstractmethod
    def encode(self):
        pass

    @staticmethod
    @abstractmethod
    def decode(params):
        pass


Mailbox.register(LightQueue)


class LocalMailbox(Mailbox):
    __slots__ = ['_queue']

    def __init__(self):
        self._queue = LightQueue()

    def put(self, message):
        pass

    def get(self):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass


class KombuMailbox(AckableMailbox):
    __slots__ = ['_address', '_conn', '_queue', '_no_ack', '_last_msg']

    def __init__(self,
                 address,
                 name,
                 transport_options,
                 ssl=False,
                 no_ack=True,
                 queue_opts=None,
                 exchange_opts=None):
        from kombu import Connection
        self._address = address
        self._conn = Connection(address,
                                transport_options=transport_options,
                                ssl=ssl)
        self._queue = self._conn.SimpleQueue(name, no_ack, queue_opts, exchange_opts)
        self._no_ack = no_ack
        self._last_msg = None

    def get(self):
        pass

    def put(self, message):
        pass

    def ack(self):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        if hasattr(self, '_queue'):
            self._queue.close()
        if hasattr(self, '_conn'):
            self._conn.close()

    def __str__(self):
        return self._address

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._address == other._address)


class SQSMailbox(AckableMailbox):
    __slots__ = ['_name', '_queue', '_last_msg', '_last_msgs', '_no_ack']

    def __init__(self, name, no_ack=True):
        import boto3
        sqs = boto3.resource('sqs')
        self._name = name
        self._queue = sqs.get_queue_by_name(QueueName=name)
        self._last_msg = None
        self._last_msgs = None
        self._no_ack = no_ack

    def get(self, **kwargs):
        pass

    def put(self, message, **kwargs):
        pass

    def ack(self):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        pass

    def __str__(self):
        return str(self._queue.url)

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._queue.url == other._queue.url)

    def __hash__(self):
        return hash(self._queue.url)


class ZmqInbox(Mailbox):
    __slots__ = ['_url', '_context', '_recv_sock']

    def __init__(self, url='tcp://*:9999', **kwargs):
        self._url = url
        self._context = zmq.Context(**kwargs)
        self._recv_sock = self._context.socket(zmq.PULL)
        self._recv_sock.bind(url)

    def get(self):
        pass

    def put(self, message):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._recv_sock.close()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)


class ZmqOutbox(Mailbox):
    __slots__ = ['_url', '_context', '_send_sock']

    def __init__(self, url, **kwargs):
        self._url = url
        self._context = zmq.Context(**kwargs)
        self._send_sock = self._context.socket(zmq.PUSH)
        self._send_sock.connect(self._url)

    def get(self):
        pass

    def put(self, msg):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._send_sock.close()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)


def get_hostname():
    pass


class TcpInbox(Mailbox):
    __slots__ = ['_port', '_url', '_context', '_recv_sock']

    def __init__(self, port=9999, **kwargs):
        self._port = port
        self._url = 'tcp://*:' + str(port)
        self._context = zmq.Context(**kwargs)
        self._recv_sock = self._context.socket(zmq.PULL)
        self._recv_sock.bind(self._url)

    def get(self):
        pass

    def put(self, message):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._recv_sock.close()
        self._context.term()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)


class TcpOutbox(Mailbox):
    __slots__ = ['_url', '_context', '_send_sock']

    def __init__(self, address, port, **kwargs):
        self._url = 'tcp://' + address + ':' + str(port)
        self._context = zmq.Context(**kwargs)
        self._send_sock = self._context.socket(zmq.PUSH)
        self._send_sock.connect(self._url)

    def get(self):
        pass

    def put(self, msg):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._send_sock.close()
        self._context.term()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)


class IpcInbox(Mailbox):
    __slots__ = ['_port', '_url', '_context', '_recv_sock']

    def __init__(self, address, **kwargs):
        self._url = 'ipc://' + address
        self._context = zmq.Context(**kwargs)
        self._recv_sock = self._context.socket(zmq.PULL)
        self._recv_sock.bind(self._url)

    def get(self):
        pass

    def put(self, message):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._recv_sock.close()
        self._context.term()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)


class IpcInboxR(Mailbox):
    __slots__ = ['_port', '_url', '_context', '_recv_sock']

    def __init__(self, address, zmq_context=zmq.Context.instance()):
        self._url = 'ipc://' + address
        self._context = zmq_context
        self._recv_sock = self._context.socket(zmq.PULL)
        self._recv_sock.connect(self._url)

    def get(self):
        pass

    def put(self, message):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._recv_sock.close()
        self._context.term()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)


class IpcOutbox(Mailbox):
    __slots__ = ['_url', '_context', '_send_sock']

    def __init__(self, address, **kwargs):
        self._url = 'ipc://' + address
        self._context = zmq.Context(**kwargs)
        self._send_sock = self._context.socket(zmq.PUSH)
        self._send_sock.connect(self._url)

    def get(self):
        pass

    def put(self, msg):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._send_sock.close()
        self._context.term()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)


class IpcOutboxR(Mailbox):
    __slots__ = ['_url', '_context', '_send_sock']

    def __init__(self, address, zmq_context=zmq.Context.instance()):
        self._url = 'ipc://' + address
        self._context = zmq_context
        self._send_sock = self._context.socket(zmq.PUSH)
        self._send_sock.bind(self._url)

    def get(self):
        pass

    def put(self, msg):
        pass

    def encode(self):
        pass

    @staticmethod
    def decode(params):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc_details):
        self.__del__()

    def __del__(self):
        self._send_sock.close()
        self._context.term()

    def __str__(self):
        return self._url

    def __eq__(self, other):
        return (self.__class__ is other.__class__
                and self._url == other._url)

    def __hash__(self):
        return hash(self._url)
