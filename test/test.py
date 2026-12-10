import cocotb
from cocotb.triggers import Timer

@cocotb.test()
async def full_adder_truth_table(dut):
    """Check all eight combinations, including carry-in and carry-out."""
    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 1
    dut.uio_in.value = 0
    for cin in range(2):
        for b in range(2):
            for a in range(2):
                dut.ui_in.value = a | (b << 1) | (cin << 2)
                await Timer(20, unit="ns")
                expected = a + b + cin
                actual = int(dut.uo_out.value)
                assert actual == expected, f"A={a} B={b} Cin={cin}: got {actual}, expected {expected}"
                assert int(dut.uio_out.value) == 0
                assert int(dut.uio_oe.value) == 0
                dut._log.info("A=%d B=%d Cin=%d -> Cout=%d Sum=%d PASS", a,b,cin,actual >> 1,actual & 1)
    dut._log.info("PASS: all 8 full-adder input combinations")
