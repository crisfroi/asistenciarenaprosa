class DeviceStatus:
    def __init__(self, device_sn=None, web_socket=None, status=None):
        self.device_sn = device_sn
        self.web_socket = web_socket  # This should be an instance of a WebSocket class
        self.status = status

    def __str__(self):
        return f"DeviceStatus [deviceSn={self.device_sn}, webSocket={self.web_socket}, status={self.status}]"
