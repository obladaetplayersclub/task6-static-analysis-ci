# pytest activates this fixture by name via autouse=True.
from TestServerClientSystem import TestServerClientSystem
from unittest.mock import Mock

TestServerClientSystem.setup_client

# Mock reads these attributes when the object is called.
mock = Mock()
mock.side_effect
mock.return_value
