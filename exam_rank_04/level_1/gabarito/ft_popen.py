import os


def ft_popen(file, argv, type):
    if type not in ("r", "w"):
        return -1
    try:
        r, w = os.pipe()
    except OSError:
        return -1
    pid = os.fork()
    if pid == -1:
        os.close(r)
        os.close(w)
        return -1
    if pid == 0:
        if type == "r":
            os.dup2(w, 1)
        else:
            os.dup2(r, 0)
        os.close(r)
        os.close(w)
        try:
            os.execvp(file, argv)
        except Exception:
            os._exit(1)
        os._exit(1)
    if type == "r":
        os.close(w)
        return r
    os.close(r)
    return w
