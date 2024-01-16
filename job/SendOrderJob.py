import threading
import time
from datetime import datetime

from Models.MachineCommand import MachineCommand,find_pending_command,update_command_status,update_machine_command
from Models.Device import Device,get_device_by_serial_num
from web_socket.WebSocketPool import WebSocketPool,ws_device
class SendOrderJob(threading.Thread):
    def __init__(self):
        threading.Thread.__init__(self)
        self.stop_event = threading.Event()
        # self.machine_command_mapper = machine_command_mapper
        # self.device_mapper = device_mapper
        self.wd_list = {}  # WebSocketPool.wsDevice
        self._thread=None

    def run_job(self):
        print("SendOrderJob start running")
        while not self.stop_event.is_set():
            # print("SendOrderJob start running-----"+datetime.now().strftime('%Y-%m-%d %H:%M:%S') +" wd_list len:"+ str(len(self.wd_list)))
            for key, device_status in self.wd_list.items():
                try:
                    in_sending = find_pending_command(0, key)
                    print("in_sending",in_sending)
                    if in_sending:
                        pending_command = find_pending_command(1, key)
                        if not pending_command:
                            device_status.get('web_socket').send(in_sending[0].get('content'))
                            update_command_status(0, 1, time.time(),in_sending[0].get('id'))
                        elif len(pending_command) == 1:
                            if time.time() - pending_command[0].get('run_time') > 20:
                                if pending_command[0].get('err_count') < 3:
                                    machine_command = pending_command[0]
                                    machine_command['err_count'] += 1
                                    machine_command['run_time'] = time.time()
                                    update_machine_command(**machine_command)
                                    device = get_device_by_serial_num(pending_command[0].get('serial'))
                                    if device.get('status') != 0:
                                        device_status.get('web_socket').send(pending_command[0].get('content'))
                                else:
                                    machine_command = pending_command[0]
                                    machine_command['err_count'] += 1
                                    update_machine_command(**machine_command)
                except Exception as e:
                    pass
            time.sleep(1)  # Avoid high CPU usage

    def stop(self):
        self.stop_event.set()

    # def start_thread(self):
    #     self.start()

    def start_thread(self):
        if self._thread is None or not self._thread.is_alive():
            print("SendOrderJob start running-start_thread")
            self.wd_list=ws_device
            self._thread = threading.Thread(target=self.run_job)
            self._thread.start()

    def is_running(self):
        return self._thread is not None and self._thread.is_alive()
    def stop_thread(self):
        self.stop()
