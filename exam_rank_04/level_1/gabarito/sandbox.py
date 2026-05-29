import os
import signal


def sandbox(f, timeout, verbose):
    pid = os.fork()
    if pid == -1:
        return -1
    if pid == 0:
        try:
            f()
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 0
            os._exit(code)
        except BaseException:
            os._exit(1)
        os._exit(0)

    class _Timeout(Exception):
        pass

    def _handler(signum, frame):
        raise _Timeout()

    old = signal.signal(signal.SIGALRM, _handler)
    signal.alarm(timeout)
    try:
        _, status = os.waitpid(pid, 0)
    except _Timeout:
        os.kill(pid, signal.SIGKILL)
        os.waitpid(pid, 0)
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old)
        if verbose:
            print("Bad function: timed out after %d seconds" % timeout)
        return 0
    signal.alarm(0)
    signal.signal(signal.SIGALRM, old)

    if os.WIFSIGNALED(status):
        if verbose:
            print("Bad function: %s" % signal.strsignal(os.WTERMSIG(status)))
        return 0
    code = os.WEXITSTATUS(status)
    if code == 0:
        if verbose:
            print("Nice function!")
        return 1
    if verbose:
        print("Bad function: exited with code %d" % code)
    return 0
