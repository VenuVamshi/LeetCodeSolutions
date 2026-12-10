class Solution {
public:
    string removeOccurrences(string s, string part) {
        int pos;
        while ( ( pos = s.find(part) ) != -1 ) s.erase (pos,part.length());
        return s;
        
    }
};