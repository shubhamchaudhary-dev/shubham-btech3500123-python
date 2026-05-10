# analysis.md – Internship Assessment Answers

---

## Q1. Why can't 2850 fit in one byte? What is the maximum value a single byte can hold, and why?

One byte contains 8 bits, and each bit can store either 0 or 1.

So the total number of possible values is:

2^8 = 256

Since counting starts from 0, the actual range of one byte is **0 to 255**.

The number 2850 is much bigger than 255, so a single byte is not enough to store it.

To store 2850, we need at least 2 bytes (16 bits), which can store values up to 65535.

---

## Q2. For value = 2850, show step-by-step what `value >> 8` and `value & 0xFF` give you.

First, convert 2850 into binary:

`0000 1011 0010 0010`

### 1. `value >> 8`

This shifts the bits 8 places to the right.

Before shift:

`0000 1011 0010 0010`

After shift:

`0000 0000 0000 1011`

This becomes:

`11`

So the high byte is **11**.

### 2. `value & 0xFF`

`0xFF` in binary is:

`0000 0000 1111 1111`

The AND operation keeps only the last 8 bits.

```text
0000 1011 0010 0010
0000 0000 1111 1111
-------------------
0000 0000 0010 0010
```

The result is:

`34`

So:

- High byte = 11
- Low byte = 34

---

## Q3. Explain what `(high << 8) | low` does during decoding. How does it reverse what `encode()` did?

`high << 8` moves the high byte back to its original position by shifting it 8 bits to the left.

Example:

```text
11 << 8 = 2816
```

Then the OR operator (`|`) combines the high byte and low byte together.

```text
2816 | 34 = 2850
```

So decoding basically rebuilds the original number from the two separate bytes.

During encoding, the value was split into:

- high byte
- low byte

During decoding, those two parts are joined back together again.

---

## Q4. What is the difference between a running average of the last 10 values and the total average of all values so far? Why does it matter for live data?

A running average only uses the most recent values, like the last 10 readings.

Because of this, it changes quickly when new data comes in.

A total average uses every value collected since the beginning.

As more values are added, older readings keep affecting the result, so changes happen more slowly.

For live sensor systems, a running average is usually more useful because it can detect sudden spikes or drops faster.

For example, if a sensor suddenly starts giving very high readings:

- the running average will increase quickly,
- but the total average may barely change because older normal values still affect it.

That makes the running average better for real-time monitoring.

---

## Q5. Why use `queue.Queue` between threads instead of a plain Python list?

A normal Python list is not designed for safe communication between multiple threads.

If one thread is adding data while another thread is removing data at the same time, problems like race conditions can happen. This can lead to missing values or unexpected behavior.

`queue.Queue` is made specifically for thread communication.

It automatically handles synchronization and locking internally, so both threads can safely access the data without interfering with each other.

It also supports blocking operations, meaning:

- the producer thread can keep adding values,
- and the consumer thread can wait until data is available instead of constantly checking.

Because of this, `queue.Queue` is a much safer and cleaner option for producer-consumer tasks.
