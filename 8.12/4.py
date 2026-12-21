import cProfile
import pstats

def slow_function():
    total=0
    for i in range(10_000_000):
        total += i*i
    return total
profiler=cProfile.Profile()
profiler.enable()
slow_function()
profiler.disable()

stats=pstats.Stats(profiler)
stats.sort_stats('cumulative')
stats.print_stats(10)
