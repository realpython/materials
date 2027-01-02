def get_response(server, ports=(443, 80)):
    assert len(ports) > 0, f"ports expected a non-empty tuple, got {ports}"
    for port in ports:
        if server.connect(port):
            return server.get()
    return None


class DemoServer:
    """A stand-in server that only accepts connections on port 80."""

    def connect(self, port):
        return port == 80

    def get(self):
        return "Response from the server"


if __name__ == "__main__":
    print(get_response(DemoServer()))

    # Fails in normal mode and returns None in optimized mode
    print(get_response(DemoServer(), ports=()))
