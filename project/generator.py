import csv
import datetime
from random import getrandbits, choices, uniform, gauss, seed

NUM_DEVICES = 5
NUM_READINGS = 3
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
        self._uptime = uptime
        self._region = region
        self._cpu_load = 0
        self._cpu_temp = 0
        self._base_load = base_load
        self._device_id = device_id

    def __str__(self):
        return f'{self._device_id}, {self._region["region"]}, {self._model["model"]}, {self._cpu_load}, {self._cpu_temp}, {self._uptime}, {self._power}'

    def readings(self):
        self._uptime += 60
        raw_cpu_load = self._base_load + gauss(0, 0.05)
        self._cpu_load = round(max(0, min(raw_cpu_load, 1)), 2)
        self._cpu_temp = round(self._model["idle_temp"] + self._region["temp_offset"] + 30 * self._cpu_load + gauss(0, 1), 1)
        self._power = round(self._model["idle_power"] + (self._model["max_power"] - self._model["idle_power"]) * self._cpu_load + gauss(0, 0.3), 1)
        return self._device_id, self._region["region"], self._model["model"], self._cpu_load, self._cpu_temp, self._uptime, self._power


def make_device(device_id, model_weights, region_weights):
    cpu_load = uniform(0.05, 0.35)
    starting_uptime = round(uniform(0, 2592000))
    return Device(choices(models, model_weights)[0], choices(regions, region_weights)[0], cpu_load, device_id, starting_uptime)


def main():
    seen = set()
    devices = []
    model_weights = [model["share"] for model in models]
    region_weights = [region["share"] for region in regions]
    i = 0
    while i < NUM_DEVICES:
        device_id = "d-" + format(getrandbits(24), "06x")
        if device_id in seen:
            continue
        seen.add(device_id)
        devices.append(make_device(device_id, model_weights,region_weights))
        i += 1
    for _ in range(NUM_READINGS):
        for device in devices:
            print(device.readings())


if __name__ == "__main__":
    main()