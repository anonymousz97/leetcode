class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        free = [0]*len(items)
        for idx, i in enumerate(items):
            for idx2, j in enumerate(items):
                if idx == idx2:
                    continue
                if items[idx2][0] % items[idx][0] == 0:
                    free[idx] += 1
        dp = [float("-inf")] * (budget + 1)
        dp[0] = 0
        for i in range(len(items)):
            price = items[i][1]
            reward = 1 + free[i]

            take = [float("-inf")] * (budget + 1)

            for b in range(price, budget + 1):
                # Mua bản đầu tiên
                take[b] = dp[b - price] + reward

                # Mua thêm bản thứ 2, 3, 4...
                take[b] = max(
                    take[b],
                    take[b - price] + 1
                )

            # Gộp hai lựa chọn
            for b in range(budget + 1):
                dp[b] = max(dp[b], take[b])
        return max(dp)


                