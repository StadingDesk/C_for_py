import sys
import os
import socket
import select
import signal


def handle(db, line):
    parts = line.split(" ")
    cmd = parts[0]
    if cmd == "POST" and len(parts) >= 3:
        db[parts[1]] = parts[2]
        return "0"
    if cmd == "GET" and len(parts) >= 2:
        if parts[1] in db:
            return "0 " + db[parts[1]]
        return "1"
    if cmd == "DELETE" and len(parts) >= 2:
        if parts[1] in db:
            del db[parts[1]]
            return "0"
        return "1"
    return "2"


def main():
    if len(sys.argv) != 3:
        sys.exit(1)
    port = int(sys.argv[1])
    path = sys.argv[2]
    db = {}
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                line = line.rstrip("\n")
                if not line:
                    continue
                k, _, v = line.partition(" ")
                db[k] = v

    def save_and_exit(signum, frame):
        with open(path, "w") as f:
            for k, v in db.items():
                f.write("%s %s\n" % (k, v))
        sys.exit(0)

    signal.signal(signal.SIGINT, save_and_exit)

    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", port))
    srv.listen(128)
    sys.stdout.write("ready\n")
    sys.stdout.flush()

    bufs = {}
    sockets = [srv]
    while True:
        try:
            readable, _, _ = select.select(sockets, [], [])
        except (InterruptedError, OSError):
            continue
        for s in readable:
            if s is srv:
                conn, _ = srv.accept()
                bufs[conn] = b""
                sockets.append(conn)
            else:
                try:
                    data = s.recv(65536)
                except OSError:
                    data = b""
                if not data:
                    sockets.remove(s)
                    del bufs[s]
                    s.close()
                    continue
                bufs[s] += data
                while b"\n" in bufs[s]:
                    line, bufs[s] = bufs[s].split(b"\n", 1)
                    resp = handle(db, line.decode())
                    try:
                        s.sendall((resp + "\n").encode())
                    except OSError:
                        pass


if __name__ == "__main__":
    main()
