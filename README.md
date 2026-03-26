# Two Sum

## Problem Overview

Given an array of integers and a target sum, the goal is to find two distinct elements in the array whose values add up to the target. The program should return the indices of these two elements. The indices can be returned in any order.

This problem is a classic algorithm problem and is commonly used to demonstrate different approaches to problem-solving, including brute force and optimized methods using data structures such as hash tables.

---

## Problem Description

### Input
- An integer `n`, representing the number of elements in the array
- A list of `n` integers
- An integer `target`, representing the desired sum

### Output
- Two distinct indices `i` and `j` such that: array[i] + array[j] = target

---

## Requirements

- The two indices must refer to different elements
- Each input has at most one valid solution
- The same element cannot be used twice
- The output indices may be printed in any order

---

## Example

### Input
```text
Array:[2 7 11 15]
Target:9 

---
```
### Output
```text
[0,1]
```