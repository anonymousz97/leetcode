class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        nums = edges[0] + edges[1]
        most_frequent = Counter(nums).most_common(1)[0][0]
        return most_frequent
        