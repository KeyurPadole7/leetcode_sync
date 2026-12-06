class Solution {
public:
    vector<vector<int>> validArrangement(vector<vector<int>>& pairs) {
        unordered_map<int, vector<int>> adj;
        unordered_map<int, int> balance; // out_degree - in_degree

        adj.reserve(pairs.size());
        balance.reserve(pairs.size());

        for (const auto& p : pairs) {
            int u = p[0], v = p[1];
            adj[u].push_back(v);
            balance[u]++;
            balance[v]--;
        }

        // Start at the node with out_degree - in_degree == 1, or default to pairs[0][0]
        int startNode = pairs[0][0];
        for (const auto& [node, deg] : balance) {
            if (deg == 1) {
                startNode = node;
                break;
            }
        }

        // Iterative Hierholzer's Algorithm to avoid recursion stack overflow
        vector<int> path;
        path.reserve(pairs.size() + 1);
        vector<int> st = {startNode};

        while (!st.empty()) {
            int u = st.back();
            if (!adj[u].empty()) {
                int v = adj[u].back();
                adj[u].pop_back();
                st.push_back(v);
            } else {
                path.push_back(u);
                st.pop_back();
            }
        }

        reverse(path.begin(), path.end());

        vector<vector<int>> result;
        result.reserve(pairs.size());
        for (size_t i = 0; i + 1 < path.size(); ++i) {
            result.push_back({path[i], path[i + 1]});
        }

        return result;
    }
};