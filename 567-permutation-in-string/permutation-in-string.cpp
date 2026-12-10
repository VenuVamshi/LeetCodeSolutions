class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        int m = s1.size();
        int n = s2.size();

        if (m > n) return false;

        vector<int> patternFreq(26, 0);

        for (char c : s1) {
            patternFreq[c - 'a']++;
        }

        for (int i = 0; i <= n - m; i++) {
            vector<int> windowFreq(26, 0);

            for (int j = i; j < i + m; j++) {
                windowFreq[s2[j] - 'a']++;
            }

            if (windowFreq == patternFreq) {
                return true;
            }
        }

        return false;
    }
};
