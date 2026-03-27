"""
Simple gem5 SE-mode configuration for Assignment 6.
Runs a multi-threaded DAXPY workload using MinorCPU on a configurable
number of cores. Designed as a clear, editable template.
"""

import argparse

import m5
from m5.objects import (
    AddrRange,
    DDR4_2400_8x8,
    Process,
    Root,
    SrcClockDomain,
    System,
    VoltageDomain,
    SystemXBar,
    MinorCPU,
    L2XBar,
    Cache,
    MemCtrl,
    SEWorkload,
)


class L1ICache(Cache):
    assoc = 2
    tag_latency = 2
    data_latency = 2
    response_latency = 2
    mshrs = 4
    tgts_per_mshr = 8
    size = "32kB"


class L1DCache(Cache):
    assoc = 2
    tag_latency = 2
    data_latency = 2
    response_latency = 2
    mshrs = 4
    tgts_per_mshr = 8
    size = "32kB"


class L2Cache(Cache):
    assoc = 8
    tag_latency = 20
    data_latency = 20
    response_latency = 20
    mshrs = 20
    tgts_per_mshr = 12
    size = "256kB"


def build_system(args):
    system = System()
    system.clk_domain = SrcClockDomain()
    system.clk_domain.clock = args.cpu_clock
    system.clk_domain.voltage_domain = VoltageDomain()

    system.mem_mode = "timing"
    system.mem_ranges = [AddrRange(args.mem_size)]

    system.membus = SystemXBar()
    system.l2bus = L2XBar()

    system.cpu = [MinorCPU(cpu_id=i) for i in range(args.num_cpus)]

    for cpu in system.cpu:
        cpu.createInterruptController()
        cpu.icache = L1ICache()
        cpu.dcache = L1DCache()
        cpu.icache.cpu_side = cpu.icache_port
        cpu.dcache.cpu_side = cpu.dcache_port
        cpu.icache.mem_side = system.l2bus.cpu_side_ports
        cpu.dcache.mem_side = system.l2bus.cpu_side_ports

    system.l2cache = L2Cache()
    system.l2cache.cpu_side = system.l2bus.mem_side_ports
    system.l2cache.mem_side = system.membus.cpu_side_ports

    system.mem_ctrl = MemCtrl()
    system.mem_ctrl.dram = DDR4_2400_8x8()
    system.mem_ctrl.dram.range = system.mem_ranges[0]
    system.mem_ctrl.port = system.membus.mem_side_ports

    process = Process()
    process.cmd = [args.cmd] + args.options.split()
    process.env = [f"OMP_NUM_THREADS={args.threads}"]

    for cpu in system.cpu:
        cpu.workload = process
        cpu.createThreads()

    system.workload = SEWorkload.init_compatible(args.cmd)
    system.system_port = system.membus.cpu_side_ports

    return system


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cmd", type=str, required=True, help="Path to workload binary")
    parser.add_argument("--options", type=str, default="", help="Command-line args passed to workload")
    parser.add_argument("--num-cpus", type=int, default=4, help="Number of MinorCPU cores")
    parser.add_argument("--threads", type=int, default=4, help="OMP_NUM_THREADS value")
    parser.add_argument("--cpu-clock", type=str, default="2GHz")
    parser.add_argument("--mem-size", type=str, default="2GB")
    args = parser.parse_args()

    system = build_system(args)
    root = Root(full_system=False, system=system)
    m5.instantiate()

    print("Beginning simulation...")
    exit_event = m5.simulate()
    print(f"Exiting @ tick {m5.curTick()} because {exit_event.getCause()}")


if __name__ == "__m5_main__":
    main()
