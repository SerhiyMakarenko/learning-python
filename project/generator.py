import csv
from datetime import datetime, timedelta, timezone
from random import getrandbits, randint, choices, uniform, sample, gauss, seed

NUM_DEVICES = 1000
NUM_READINGS = 60
OUTPUT_FILE = "telemetry.csv"
models = [
    {'model': 'stb-100', 'share': 20, 'idle_temp': 36, 'idle_power': 20, 'max_power': 26},
    {'model': 'stb-200', 'share': 50, 'idle_temp': 30, 'idle_power': 18, 'max_power': 26},
    {'model': 'stb-300', 'share': 30, 'idle_temp': 28, 'idle_power': 12, 'max_power': 20}
]
regions = [
    {'region': 'us-west', 'share': 30, 'temp_offset': 0},
    {'region': 'us-east', 'share': 30, 'temp_offset': 1},
    {'region': 'eu', 'share': 25, 'temp_offset': -1},
    {'region': 'apac', 'share': 15, 'temp_offset': 3}
]

class Device:
    def __init__(self, model, region, base_load, device_id, uptime):
        self._model = model
        self._power = 0
        self._reboot = None
        self._overheat = None
        self._uptime = uptime
        self._region = region
        self._cpu_load = 0
        self._cpu_temp = 0
        self._base_load = base_load
        self._device_id = device_id

    def __str__(self):
        return f'{self._device_id}, {self._region["region"]}, {self._model["model"]}, {self._cpu_load}, {self._cpu_temp}, {self._uptime}, {self._power}'

    @property
    def device_id(self):
        return self._device_id

    def set_reboot_minute(self, minute):
        self._reboot = minute

    def set_overheat_start(self, minute):
        self._overheat = minute

    def readings(self, minute):
        self._uptime += 60
        if self._reboot == minute:
            self._uptime = 0
        raw_cpu_load = self._base_load + gauss(0, 0.05)
        self._cpu_load = round(max(0, min(raw_cpu_load, 1)), 2)
        self._cpu_temp = round(self._model["idle_temp"] + self._region["temp_offset"] + 30 * self._cpu_load + gauss(0, 1), 1)
        if self._overheat is not None and self._overheat <= minute:
            self._cpu_temp = self._cpu_temp + 20
        self._power = round(self._model["idle_power"] + (self._model["max_power"] - self._model["idle_power"]) * self._cpu_load + gauss(0, 0.3), 1)
        return { "device_id": self._device_id, "region": self._region["region"], "model":self._model["model"], "cpu_load_ratio": self._cpu_load, "cpu_temperature_celsius": self._cpu_temp, "uptime_seconds": self._uptime, "power_watts": self._power}


def make_device(device_id, model_weights, region_weights):
    cpu_load = uniform(0.05, 0.35)
    starting_uptime = round(uniform(0, 2592000))
    return Device(choices(models, model_weights)[0], choices(regions, region_weights)[0], cpu_load, device_id, starting_uptime)


def main():
    seed(42)
    seen = set()
    devices = []
    model_weights = [model["share"] for model in models]
    region_weights = [region["share"] for region in regions]
    start_time = datetime(2026, 12, 15, tzinfo=timezone.utc)
    i = 0
    while i < NUM_DEVICES:
        device_id = "d-" + format(getrandbits(24), "06x")
        if device_id in seen:
            continue
        seen.add(device_id)
        devices.append(make_device(device_id, model_weights, region_weights))
        i += 1
    anomaly_devices = sample(devices, 15)
    overheat_devices = anomaly_devices[0:10]
    reboot_devices = anomaly_devices[10:15]
    print("-------------- Overheating Device List --------------")
    for overheat_device in overheat_devices:
        overheat_start_minute = randint(10, 50)
        overheat_device.set_overheat_start(overheat_start_minute)
        print(f"Device ID: {overheat_device.device_id}, Minute: {overheat_start_minute}")
    print("---------------- Reboot Device List ----------------")
    for reboot_device in reboot_devices:
        reboot_start_minute = randint(1, 59)
        reboot_device.set_reboot_minute(reboot_start_minute)
        print(f"Device ID: {reboot_device.device_id}, Minute: {reboot_start_minute}")
    with open(OUTPUT_FILE, "w", newline="") as csv_file:
        fieldnames = ['timestamp', 'device_id', 'region', 'model', 'cpu_load_ratio', 'cpu_temperature_celsius', 'uptime_seconds', 'power_watts']
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for minute in range(NUM_READINGS):
            device_time = start_time + timedelta(minutes=minute)
            for device in devices:
                row = device.readings(minute)
                row["timestamp"] = device_time.strftime("%Y-%m-%dT%H:%M:%SZ")
                writer.writerow(row)


if __name__ == "__main__":
    main()