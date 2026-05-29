import os


def picoshell(cmds):
    if not cmds:
        return 0
    n = len(cmds)
    prev_read = None
    pids = []
    for i, cmd in enumerate(cmds):
        pipe_r = pipe_w = None
        if i < n - 1:
            pipe_r, pipe_w = os.pipe()
        pid = os.fork()
        if pid == 0:
            if prev_read is not None:
                os.dup2(prev_read, 0)
                os.close(prev_read)
            if pipe_w is not None:
                os.dup2(pipe_w, 1)
                os.close(pipe_w)
                os.close(pipe_r)
            try:
                os.execvp(cmd[0], cmd)
            except Exception:
                os._exit(1)
            os._exit(1)
        if prev_read is not None:
            os.close(prev_read)
        if pipe_w is not None:
            os.close(pipe_w)
            prev_read = pipe_r
        pids.append(pid)
    status = 0
    for pid in pids:
        _, st = os.waitpid(pid, 0)
        if not (os.WIFEXITED(st) and os.WEXITSTATUS(st) == 0):
            status = 1
    return status
