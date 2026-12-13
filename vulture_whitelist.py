# Клиентский API вызывается извне пакета src.
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client
from javaobj.v1.beans import JavaClass, JavaObject

Client.get_account_manager
ApiClient.ping

# Эти атрибуты читает JavaObjectMarshaller из javaobj-py3.
descriptor = JavaClass()
descriptor.name
descriptor.flags
descriptor.serialVersionUID
descriptor.superclass
descriptor.fields_names
descriptor.fields_types
JavaObject().classdesc
