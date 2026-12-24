class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(n ** 0.5)
        # (Each round toggles bulbs at multiples of its round number, so a bulb is toggled once for every divisor of its position. Only perfect-square positions have an odd number of divisors and remain ON; therefore, sqrt(n) gives the total number of bulbs that remain ON.)