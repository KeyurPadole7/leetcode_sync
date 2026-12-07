class Solution {
public:
    int minimumBuckets(string ham) {
        int n = ham.size();
        int ans = 0;
        for(int i=0; i<n; i++){
            if(ham[i]=='.' || ham[i]=='B') continue;
            if(ham[i]=='H'){
                if(i>0 && ham[i-1]=='B') continue;
                if(i<n && ham[i+1]=='.'){
                    ham[i+1] = 'B';
                    ans++;
                    continue;
                }
                if(i>0 && ham[i-1]=='.'){
                    ham[i-1] = 'B';
                    ans++;
                    continue;
                }
                else return -1;
            }
        }
        return ans;
    }
};