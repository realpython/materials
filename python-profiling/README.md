# Profiling in Python: How to Find Performance Bottlenecks

This folder holds sample code that supplements the Real Python tutorial [Profiling in Python: How to Find Performance Bottlenecks](https://realpython.com/python-profiling/).

## Profiler 1: `time`

```shell
$ python profile_time.py 
sleeper()
 Real time: 1.75 seconds
 CPU time: 0.00 seconds

spinlock()
 Real time: 1.80 seconds
 CPU time: 1.80 seconds
```

## Profiler 2: `timeit`

```shell
$ python profile_timeit.py 
Average time is 0.15 seconds
```

## Profiler 3: `cProfile`

```shell
$ python profile_cprofile.py 
fib(35) = 9227465
         29860712 function calls (10 primitive calls) in 9.487 seconds

   Ordered by: call count

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
29860703/1    9.487    0.000    9.487    9.487 profile_cprofile.py:5(fib)
        1    0.000    0.000    0.000    0.000 pstats.py:118(init)
        1    0.000    0.000    0.000    0.000 pstats.py:137(load_stats)
        1    0.000    0.000    0.000    0.000 pstats.py:108(__init__)
        1    0.000    0.000    0.000    0.000 cProfile.py:51(create_stats)
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.hasattr}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.isinstance}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.len}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.print}
```

## Profiler 4: `pyinstrument`

Make sure to install the third-party library [`pyinstrument`](https://pypi.org/project/pyinstrument/) from the supplied `requirements.txt` file into a virtual environment first:

```shell
$ python3 -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Then, you can run the sample script while you're still in the same virtual environment:

```shell
(venv) $ python profile_pyinstrument.py 
n = 10         [2.4, 4.0, 2.4, 3.2, 2.8]
n = 100        [3.0, 3.08, 3.36, 3.4, 3.12]
n = 1,000      [3.232, 3.236, 3.24, 3.148, 3.116]
n = 10,000     [3.1652, 3.1564, 3.1456, 3.1384, 3.1224]
n = 100,000    [3.14624, 3.14944, 3.14312, 3.15296, 3.13664]
n = 1,000,000  [3.141892, 3.144464, 3.142312, 3.141688, 3.14666]
n = 10,000,000 [3.141908, 3.1420804, 3.1410588, 3.1421388, 3.1410916]

  _     ._   __/__   _ _  _  _ _/_   Recorded: 02:43:12  Samples:  160
 /_//_/// /_\ / //_// / //_'/ //     Duration: 16.048    CPU time: 15.994
/   _/                      v5.1.4

Profile at /home/realpython/python-profiling/profile_pyinstrument.py:24

16.0 <module>  profile_pyinstrument.py:1
└─ 16.0 estimate_pi  profile_pyinstrument.py:6
   ├─ 15.4 <genexpr>  profile_pyinstrument.py:7
   │  ├─ 10.3 point  profile_pyinstrument.py:14
   │  │  ├─ 5.4 [self]  profile_pyinstrument.py
   │  │  └─ 4.9 Random.uniform  random.py:500
   │  │     ├─ 3.9 [self]  random.py
   │  │     └─ 1.0 Random.random  <built-in>
   │  ├─ 3.3 [self]  profile_pyinstrument.py
   │  └─ 1.8 hits  profile_pyinstrument.py:10
   │     ├─ 1.1 [self]  profile_pyinstrument.py
   │     └─ 0.7 abs  <built-in>
   └─ 0.6 [self]  profile_pyinstrument.py
```

## Profiler 5: `perf`

Make sure to follow the setup instructions in the [Python 3.12 Preview: Support For the Linux perf Profiler](https://realpython.com/python312-perf-profiler/) tutorial.

Next, record samples into a local binary file named `perf.data`:

```shell
$ sudo perf record -g -F 999 $HOME/python-custom-build/bin/python3 -X perf profile_perf.py
```

Finally, display a report by issuing the following command while you're in the same folder:

```shell
$ sudo perf report
```

For an alternative view, try this instead:

```shell
$ sudo perf report --hierarchy --sort comm,dso,sample
```
