import os
import time
import socket
import pytest
import requests
from subprocess import Popen, PIPE, TimeoutExpired  # nosec B404
from shutil import which
from pathlib import Path
from secrets import token_hex

from ru.hse.client.Client import Client


def _wait_server(host: str, port: int, timeout_s: float = 10.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            if requests.get(f"http://{host}:{port}/", timeout=0.5).ok:
                return
        except requests.RequestException:
            time.sleep(0.1)
        else:
            time.sleep(0.1)
    raise RuntimeError(f"Server did not start on {host}:{port} within {timeout_s}s")


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_for_tests(self, tmp_path_factory):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield server_url
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"

        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]

        java = which("java")
        if not java:
            raise RuntimeError("Java is required for system tests")

        # Only the bundled JAR is started, with no shell or user arguments.
        with Popen(  # nosec B603
            [str(Path(java).resolve()), "-jar", str(jar_path), str(port)],
            cwd=tmp_path_factory.mktemp("server"),
            stdin=PIPE,
            text=True,
        ) as process:
            try:
                _wait_server("127.0.0.1", port, timeout_s=12)
                if process.poll() is not None:
                    raise RuntimeError("Java server exited during startup")
                yield f"http://127.0.0.1:{port}"
            finally:
                if process.poll() is None and process.stdin:
                    try:
                        process.stdin.write("stop\n")
                        process.stdin.flush()
                    except BrokenPipeError:
                        process.terminate()
                try:
                    process.wait(timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.wait()

    @pytest.fixture(autouse=True)
    def setup_client(self, server_for_tests):
        self.client = Client(server_for_tests, None)

    def test_client_register_success(self):
        # arrange
        rand_value = token_hex(8)
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int) and account.active_session >= 0

        assert self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = token_hex(8)
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        assert self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int) and account.active_session >= 0

        assert self.client.logout(account)
