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