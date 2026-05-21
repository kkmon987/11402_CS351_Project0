# Two Sum Test Case Design

## Problem Description

Given an integer array `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.

## Assumptions

- 回傳的是 index，不是數值。
- 同一個元素不能使用兩次。
- 若有多組答案，任一組合法答案皆可接受。
- 若無解，本測試假設回傳 `None`。

## Test Case Summary

| Case ID | nums | target | Expected | Purpose |
|---|---|---:|---|---|
| TC01 | [2, 7, 11, 15] | 9 | [0, 1] | 基本案例 |
| TC02 | [3, 2, 4] | 6 | [1, 2] | 避免重複使用同一元素 |
| TC03 | [3, 3] | 6 | [0, 1] | 測試重複數值 |
| TC04 | [-1, -2, -3, -4, -5] | -8 | [2, 4] | 測試負數 |
| TC05 | [0, 4, 3, 0] | 0 | [0, 3] | 測試 0 |
| TC06 | [1, 2, 3, 4] | 5 | Any valid pair | 測試多組可能答案 |
| TC07 | [1000000000, -1000000000, 5] | 0 | [0, 1] | 測試大數 |
| TC08 | [1, 2, 3] | 7 | None | 測試無解情況 |

## How to Run

```bash
pytest test_two_sum.py