class Solution:
    def busiestServers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:
        heap = []
        servers = []
        free = []
        for i in range(k):
            free.append(i)
            servers.append(0)
        for i in range(len(arrival)):
            a = arrival[i]
            while heap and heap[0][0] <= a:
                _, server = heapq.heappop(heap)
                heapq.heappush(free, i + (server - i) % k)
            if free:
                server = heapq.heappop(free) % k
                finish_time = a + load[i]
                heapq.heappush(heap, (finish_time, server))
                servers[server] += 1
        max_requests = max(servers)
        return [i for i in range(k) if servers[i] == max_requests]