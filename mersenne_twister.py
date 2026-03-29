#!/usr/bin/env python3
"""Mersenne Twister PRNG — Python's random module algorithm."""
import sys

class MT19937:
    def __init__(self, seed=5489):
        self.mt = [0]*624; self.idx = 624
        self.mt[0] = seed & 0xFFFFFFFF
        for i in range(1, 624):
            self.mt[i] = (1812433253 * (self.mt[i-1] ^ (self.mt[i-1] >> 30)) + i) & 0xFFFFFFFF
    def _generate(self):
        for i in range(624):
            y = (self.mt[i] & 0x80000000) + (self.mt[(i+1)%624] & 0x7FFFFFFF)
            self.mt[i] = self.mt[(i+397)%624] ^ (y >> 1)
            if y % 2: self.mt[i] ^= 0x9908B0DF
        self.idx = 0
    def extract(self):
        if self.idx >= 624: self._generate()
        y = self.mt[self.idx]; self.idx += 1
        y ^= y >> 11; y ^= (y << 7) & 0x9D2C5680
        y ^= (y << 15) & 0xEFC60000; y ^= y >> 18
        return y
    def random(self): return self.extract() / 0xFFFFFFFF
    def randint(self, lo, hi): return lo + self.extract() % (hi - lo + 1)

def main():
    mt = MT19937(42)
    print("MT19937 random floats:")
    for _ in range(5): print(f"  {mt.random():.10f}")
    print("Integers [1,100]:")
    for _ in range(5): print(f"  {mt.randint(1,100)}")

if __name__ == "__main__": main()
