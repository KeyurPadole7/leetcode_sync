
class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        bool adj[62][62] = {};

        auto getId = [](char c) {
            if (c >= 'a' && c <= 'z')
                return c - 'a';

            if (c >= 'A' && c <= 'Z')
                return c - 'A' + 26;

            return c - '0' + 52;
        };

        // A character can match itself without replacement.
        for (int i = 0; i < 62; i++) {
            adj[i][i] = true;
        }

        // Store direct replacements only.
        for (auto &m : mappings) {
            int u = getId(m[0]);
            int v = getId(m[1]);

            adj[u][v] = true;
        }

        int n = s.size();
        int m = sub.size();

        // Try every possible starting position.
        for (int i = 0; i <= n - m; i++) {
            bool possible = true;

            for (int j = 0; j < m; j++) {
                int a = getId(sub[j]);
                int b = getId(s[i + j]);

                if (!adj[a][b]) {
                    possible = false;
                    break;
                }
            }

            if (possible)
                return true;
        }

        return false;
    }
};
