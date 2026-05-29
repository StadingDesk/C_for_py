import sys
import socket
import select


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("Wrong number of arguments\n")
        sys.exit(1)
    port = int(sys.argv[1])
    try:
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind(("127.0.0.1", port))
        srv.listen(128)
    except OSError:
        sys.stderr.write("Fatal error\n")
        sys.exit(1)

    ids = {}      # socket -> id
    bufs = {}     # socket -> buffer
    next_id = 0
    sockets = [srv]

    def broadcast(msg, exclude):
        data = msg.encode()
        for s in list(ids):
            if s is exclude:
                continue
            try:
                s.sendall(data)
            except OSError:
                pass

    while True:
        try:
            readable, _, _ = select.select(sockets, [], [])
        except (InterruptedError, OSError):
            continue
        for s in readable:
            if s is srv:
                conn, _ = srv.accept()
                cid = next_id
                next_id += 1
                ids[conn] = cid
                bufs[conn] = b""
                sockets.append(conn)
                broadcast("server: client %d just arrived\n" % cid, conn)
            else:
                try:
                    data = s.recv(65536)
                except OSError:
                    data = b""
                if not data:
                    cid = ids[s]
                    broadcast("server: client %d just left\n" % cid, s)
                    sockets.remove(s)
                    del ids[s]
                    del bufs[s]
                    s.close()
                    continue
                bufs[s] += data
                cid = ids[s]
                while b"\n" in bufs[s]:
                    line, bufs[s] = bufs[s].split(b"\n", 1)
                    broadcast("client %d: %s\n" % (cid, line.decode()), s)


if __name__ == "__main__":
    main()
