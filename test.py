import ctypes
from ctypes import c_void_p, c_int, POINTER, byref
import sys
import os


class CppListWrapper:
    def __init__(self):

        if sys.platform == "win32":
            lib_name = "cpp_list.dll"
        elif sys.platform == "darwin":  # macOS
            lib_name = "cpp_list.dylib"
        else:  # Linux
            lib_name = "cpp_list.so"

        lib_path = os.path.join(os.path.dirname(__file__), lib_name)


        self.lib = ctypes.CDLL(lib_path)


        self.lib.createList.restype = c_void_p
        self.lib.destroyList.argtypes = [c_void_p]

        self.lib.listAddToBegin.argtypes = [c_void_p, c_int]
        self.lib.listAddToBegin.restype = c_int

        self.lib.listAddToEnd.argtypes = [c_void_p, c_int]
        self.lib.listAddToEnd.restype = c_int

        self.lib.listAddAtPosition.argtypes = [c_void_p, c_int, c_int]
        self.lib.listAddAtPosition.restype = c_int

        self.lib.listRemoveFromBegin.argtypes = [c_void_p]
        self.lib.listRemoveFromBegin.restype = c_int

        self.lib.listRemoveFromEnd.argtypes = [c_void_p]
        self.lib.listRemoveFromEnd.restype = c_int

        self.lib.listRemoveAtPosition.argtypes = [c_void_p, c_int]
        self.lib.listRemoveAtPosition.restype = c_int

        self.lib.listClear.argtypes = [c_void_p]

        self.lib.listGetSize.argtypes = [c_void_p]
        self.lib.listGetSize.restype = c_int

        self.lib.listGetArray.argtypes = [c_void_p, POINTER(c_int)]
        self.lib.listGetArray.restype = POINTER(c_int)

        self.lib.listGetLastError.argtypes = [c_void_p]
        self.lib.listGetLastError.restype = ctypes.c_char_p


        self.obj = self.lib.createList()

    def add_to_begin(self, value):
        return self.lib.listAddToBegin(self.obj, value) == 1

    def add_to_end(self, value):
        return self.lib.listAddToEnd(self.obj, value) == 1

    def add_at_position(self, value, position):
        return self.lib.listAddAtPosition(self.obj, value, position) == 1

    def remove_from_begin(self):
        result = self.lib.listRemoveFromBegin(self.obj)
        if result == 0:
            error = self.get_last_error()
            raise IndexError(error)
        return True

    def remove_from_end(self):
        result = self.lib.listRemoveFromEnd(self.obj)
        if result == 0:
            error = self.get_last_error()
            raise IndexError(error)
        return True

    def remove_at_position(self, position):
        result = self.lib.listRemoveAtPosition(self.obj, position)
        if result == 0:
            error = self.get_last_error()
            raise IndexError(error)
        return True

    def clear(self):
        self.lib.listClear(self.obj)
        return True

    @property
    def size(self):
        return self.lib.listGetSize(self.obj)

    def get_list(self):
        length = c_int()
        arr = self.lib.listGetArray(self.obj, byref(length))
        result = [arr[i] for i in range(length.value)]
        return result

    def get_last_error(self):
        error = self.lib.listGetLastError(self.obj)
        if error:
            try:
                return error.decode('utf-8')
            except UnicodeDecodeError:
                try:
                    return error.decode('windows-1251')
                except:
                    return str(error)
        return ""

    def __del__(self):
        if hasattr(self, 'obj') and self.obj:
            self.lib.destroyList(self.obj)