# Python Idioms
## Multiplication Instead of a Loop
Something like that:
```
class Jar:
    def __init__(self, capacity=12):
        ...

    def __str__(self):
        cookies = []
        for i in range(self._size):
            cookies.append("🍪")
        emoji_cookies = "".join(cookies)
        return f"{emoji_cookies}"
```
Can be replaced with this:
```
class Jar:
    def __init__(self, capacity=12):
        ...

    def __str__(self):
        return "🍪" * self._size
```
## Shorter Version of Clamping:
Something like that:
```
0 if raw_cpu_load < 0 else 1 if raw_cpu_load > 1 else raw_cpu_load
```
Can be replaced with this:
```
max(0, min(raw_cpu_load, 1))
```
## Shorter Version of if Statement:
Something like that:
```
        if self._overheat is not None:
            if self._overheat <= minute:
```
Can be replaced with this:
```
        if self._overheat is not None and self._overheat <= minute:
```
# f-strings Make the Printed Lines Shorter:
Something like that:
```
        print("Device ID: " + overheat_device.device_id + ", " + "Minute: " + str(overheat_start_minute))
```
Can be replaced with this:
```
        print(f"Device ID: {overheat_device.device_id}, Minute: {overheat_start_minute}")
```