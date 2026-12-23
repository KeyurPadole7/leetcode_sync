class Solution {
public:
    long long appealSum(string s) {
        long long n = s.length();
        long long totalAppeal = 0;
        vector<int> lastPos(26, -1); // Stores the last seen index for 'a'-'z'

        for (int i = 0; i < n; ++i) {
            int ch = s[i] - 'a';
            long long leftChoices = i - lastPos[ch];
            long long rightChoices = n - i;
            
            totalAppeal += leftChoices * rightChoices;
            lastPos[ch] = i;
        }

        return totalAppeal;
    }
};