
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build graphs
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:

                # Item-level dependency
                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                # Group-level dependency
                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topoSort(graph, indegree):

            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(order) != len(indegree):
                return []

            return order

        # Sort groups
        groupOrder = topoSort(groupGraph, groupIndegree)

        if not groupOrder:
            return []

        # Sort items
        itemOrder = topoSort(itemGraph, itemIndegree)

        if not itemOrder:
            return []

        # Collect items belonging to each group
        groupItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        # Construct final answer following group order
        ans = []

        for g in groupOrder:
            ans.extend(groupItems[g])

        return ans
