# FloatSimdFU Modification Notes

Your assignment asks you to explore combinations where:

- `opLat + issueLat = 7`

Typical location in the gem5 source tree:

```python
src/cpu/minor/MinorDefaultFUPool.py
```

Look for the `FloatSimdFU` definition. Depending on gem5 version, it may look similar to this:

```python
MinorFU(
    opClasses=["FloatAdd", "FloatCmp", "FloatCvt", "FloatMult", "FloatDiv", ...],
    opLat=3,
    issueLat=1,
)
```

Update the values for each experiment, for example:

## Configuration C1
```python
opLat = 1
issueLat = 6
```

## Configuration C2
```python
opLat = 2
issueLat = 5
```

## Configuration C3
```python
opLat = 3
issueLat = 4
```

## Configuration C4
```python
opLat = 4
issueLat = 3
```

## Configuration C5
```python
opLat = 5
issueLat = 2
```

## Configuration C6
```python
opLat = 6
issueLat = 1
```

After each change, rebuild gem5:

```bash
scons build/X86/gem5.opt -j$(nproc)
```

Record the exact setting used in your report and keep screenshots of the edited file and terminal output.
