## How it works

This combinational circuit adds A, B and carry-in. Sum is the low bit and Cout is the high bit of the two-bit answer. There is no stored state or clock latency.

Sum = A XOR B XOR Cin

Cout = AB + A Cin + B Cin

| A | B | Cin | Cout | Sum |
|---|---|-----|------|-----|
|0|0|0|0|0|
|0|0|1|0|1|
|0|1|0|0|1|
|0|1|1|1|0|
|1|0|0|0|1|
|1|0|1|1|0|
|1|1|0|1|0|
|1|1|1|1|1|

## How to test

Apply all eight combinations to ui_in[2:0] = {Cin,B,A}. Compare uo_out[1:0] = {Cout,Sum} with A+B+Cin. The cocotb test performs this comparison with assertions. Other outputs stay zero. A full adder is a building block for wider adders and arithmetic units.

## External hardware

None. This assignment uses simulation and GDS generation.
