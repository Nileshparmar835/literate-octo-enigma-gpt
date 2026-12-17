"""Deny network syscalls in the local synthesis process and children."""

import ctypes as c, sys, os


def isolate():
    if sys.platform == "linux":
        s = c.CDLL("libseccomp.so.2")
        s.seccomp_init.restype = c.c_void_p
        s.seccomp_rule_add.argtypes = [c.c_void_p, c.c_uint32, c.c_int, c.c_uint]
        s.seccomp_load.argtypes = [c.c_void_p]
        s.seccomp_release.argtypes = [c.c_void_p]
        f = s.seccomp_init(0x7FFF0000)
        if not f:
            raise RuntimeError("seccomp init")
        for call in [
            b"socket",
            b"connect",
            b"sendto",
            b"sendmsg",
            b"sendmmsg",
            b"io_uring_setup",
        ]:
            ix = s.seccomp_syscall_resolve_name(call)
            if ix >= 0 and s.seccomp_rule_add(f, 0x00050001, ix, 0):
                raise RuntimeError(call)
        if s.seccomp_load(f) != 0:
            raise RuntimeError("Network isolation failed")
        s.seccomp_release(f)
        import socket

        try:
            socket.socket()
        except PermissionError:
            pass
        else:
            raise RuntimeError("Network isolation check failed")
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    import onnxruntime as ort

    ort.disable_telemetry_events()
