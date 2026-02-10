# The Art of Writing Efficient Programs

## Synopsis

The Art of Writing Efficient Programs: An Advanced Programmer's Guide to Efficient Hardware Utilization and Compiler Optimizations Using C++ Examples by Fedor Pikus is a comprehensive guide to writing high-performance C++ programs. The book covers performance fundamentals, measurement techniques, CPU architecture, memory performance, concurrency, thread-safe data structures, compiler optimizations, and design for performance. It provides practical guidance on understanding hardware behavior, profiling code, optimizing algorithms, and making informed design decisions. The book emphasizes the relationship between code design and performance, teaching readers how to write efficient programs that make optimal use of modern hardware.

## Table of Contents

**Preface**

**Section 1 - Performance Fundamentals**

**1. Introduction to Performance and Concurrency**  1
- Why focus on performance?  4
- Why performance matters  6
- What is performance?  9
  - Performance as throughput  10
  - Performance as power consumption  10
  - Performance for real-time applications  11
  - Performance as dependent on context  13
- Evaluating, estimating, and predicting performance  13
- Learning about high performance  15
- Summary  17
- Questions  18

**2. Performance Measurements**  20
- Technical requirements  20
- Performance measurements by example  21
- Performance benchmarking  29
  - C++ chrono timers  29
  - High-resolution timers  30
- Performance profiling  35
  - The perf profiler  37
  - Detailed profiling with perf  39
  - The Google Performance profiler  43
  - Profiling with call graphs  44
- Optimization and inlining  48
- Practical profiling  50
- Micro-benchmarking  52
  - Basics of micro-benchmarking  52
  - Micro-benchmarking and compiler optimizations  55
  - Google Benchmark  59
  - Micro-benchmarks are lies  63
- Summary  67
- Questions  68

**3. CPU Architecture, Resources, and Performance**  70
- Technical requirements  70
- The performance begins with the CPU  70
- Probing performance with micro-benchmarks  72
- Visualizing instruction-level parallelism  78
- Data dependencies and pipelining  81
- Pipelining and branches  87
- Branch prediction  90
- Profiling for branch mispredictions  93
- Speculative execution  96
- Optimization of complex conditions  97
- Branchless computing  103
  - Loop unrolling  103
  - Branchless selection  104
  - Branchless computing examples  106
- Summary  110
- Questions  111

**4. Memory Architecture and Performance**  114
- Technical requirements  114
- The performance begins with the CPU but does not end there  114
- Measuring memory access speed  117
  - Memory architecture  118
  - Measuring memory and cache speeds  120
- The speed of memory: the numbers  123
  - The speed of random memory access  124
  - The speed of sequential memory access  127
  - Memory performance optimizations in hardware  129
- Optimizing memory performance  132
  - Memory-efficient data structures  132
  - Profiling memory performance  135
  - Optimizing algorithms for memory performance  137
- The ghost in the machine  144
  - What is Spectre?  144
  - Spectre by example  147
  - Spectre, unleashed  151
- Summary  156
- Questions  157

**Section 2 - Advanced Concurrency**

**5. Threads, Memory, and Concurrency**  160
- Technical requirements  160
- Understanding threads and concurrency  160
  - What is a thread?  160
  - Symmetric multi-threading  161
  - Threads and memory  162
  - Memory-bound programs and concurrency  166
- Understanding the cost of memory synchronization  168
- Why data sharing is expensive  173
- Learning about concurrency and order  180
  - The need for order  180
  - Memory order and memory barriers  183
  - Memory order in C++  188
- Memory model  191
- Summary  195
- Questions  196

**6. Concurrency and Performance**  200
- Technical requirements  200
- What is needed to use concurrency effectively?  200
- Locks, alternatives, and their performance  202
  - Lock-based, lock-free, and wait-free programs  205
  - Different locks for different problems  207
  - Lock-based versus lock-free, what is the real difference?  212
- Building blocks for concurrent programming  215
  - The basics of concurrent data structures  216
  - Counters and accumulators  219
  - Publishing protocol  225
  - Smart pointers for concurrent programming  228
- Summary  235
- Questions  235

**7. Data Structures for Concurrency**  238
- Technical requirements  238
- What is a thread-safe data structure?  238
- The best kind of thread safety  238
- The real thread safety  240
- The thread-safe stack  241
  - Interface design for thread safety  242
  - Performance of mutex-guarded data structures  245
  - Performance requirements for different uses  247
  - Stack performance in detail  252
  - Performance estimates for synchronization schemes  255
  - Lock-free stack  259
- The thread-safe queue  267
  - Lock-free queue  268
  - Non-sequentially consistent data structures  274
  - Memory management for concurrent data structures  278
- The thread-safe list  280
  - Lock-free list  283
- Summary  290
- Questions  291

**8. Concurrency in C++**  294
- Technical requirements  294
- Concurrency support in C++11  294
- Concurrency support in C++17  296
- Concurrency support in C++20  300
- The foundations of coroutines  300
- Coroutine C++ syntax  306
- Coroutine examples  307
- Summary  314
- Questions  314

**Section 3 - Designing and Coding High-Performance Programs**

**9. High-Performance C++**  318
- Technical requirements  318
- What is the efficiency of a programming language?  318
- Unnecessary copying  319
  - Copying and argument passing  320
  - Copying as an implementation technique  322
  - Copying to store data  324
  - Copying of return values  325
  - Using pointers to avoid copying  329
  - How to avoid unnecessary copying  331
- Inefficient memory management  332
  - Unnecessary memory allocations  333
  - Memory management in concurrent programs  337
  - Avoiding memory fragmentation  338
- Optimization of conditional execution  341
- Summary  344
- Questions  345

**10. Compiler Optimizations in C++**  348
- Technical requirements  348
- Compilers optimizing code  348
- Basics of compiler optimizations  349
- Function inlining  352
- Lifting knowledge from runtime to compile time  365
- What does the compiler really know?  358
- Summary  368
- Questions  369

**11. Undefined Behavior and Performance**  372
- Technical requirements  372
- What is undefined behavior?  372
- Why have undefined behavior?  376
- Undefined behavior and C++ optimization  377
- Using undefined behavior for efficient design  387
- Summary  391
- Questions  392

**12. Design for Performance**  394
- Technical requirements  394
- Interaction between the design and performance  394
- Design for performance  396
  - The minimum information principle  396
  - The maximum information principle  398
- API design considerations  406
  - API design for concurrency  406
  - Copying and sending data  412
- Design for optimal data access  415
- Performance trade-offs  417
  - Interface design  417
  - Component design  419
  - Errors and undefined behavior  420
- Making informed design decisions  421
- Summary  424
- Questions  424

**Assessments**
- Chapter 1: 425
- Chapter 2: 425
- Chapter 3: 426
- Chapter 4: 427
- Chapter 5: 428
- Chapter 6: 429
- Chapter 7: 430
- Chapter 8: 431
- Chapter 9: 431
- Chapter 10: 432
- Chapter 11: 433
- Chapter 12: 434

**Other Books You May Enjoy**

**Index**
