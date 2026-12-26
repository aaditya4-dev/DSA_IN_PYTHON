"""
Problem: Best Time to Buy and Sell Stock

You are given an array prices where prices[i] is the price of a given stock
on the ith day.

You want to maximize your profit by choosing a single day to buy one stock and
choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot
achieve any profit, return 0.

Examples:
    Input: prices = [7, 1, 5, 3, 6, 4]
    Output: 5

    Input: prices = [7, 6, 4, 3, 1]
    Output: 0
"""


# Brute Force Approach
# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         max_profit = 0
#         n = len(prices)
#
#         for i in range(n - 1):
#             for j in range(i + 1, n):
#                 profit = prices[j] - prices[i]
#                 if profit > max_profit:
#                     max_profit = profit
#
#         return max_profit


# Optimal Approach
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if not prices:
            return 0

        min_price = prices[0]
        max_profit = 0

        for price in prices:
            profit = price - min_price
            if profit > max_profit:
                max_profit = profit
            if price < min_price:
                min_price = price

        return max_profit
