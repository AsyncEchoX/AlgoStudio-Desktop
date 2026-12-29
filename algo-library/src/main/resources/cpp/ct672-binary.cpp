class Solution {
public:
    vector<int> numSmallerByFrequency(const vector<string>& q,const vector<string>& words) { // @5
        vector<int> out(q.size()); // @6
        int n = int(words.size()); // @7
        vector<int> a(n); // @8
        for (int i = 0; i < n; i++) { // @9
            a[i] = visit(words[i]); // @10
        }
        sort(a.begin(),a.end()); // @12
        for (int i = 0; i < int(q.size()); i++) { // @13
            int k = visit(q[i]); // @14
            int l = 0, r = n; // @15
            while (l < r) { // @16
                int m = (l+r)/2; // @17
                if (a[m] <= k) { // @18
                    l = m+1; // @19
                } else { // @20
                    r = m; // @21
                }
            }
            out[i] = n-l; // @24
        }
        return out; // @26
    }
    int visit(const string& word) { // @28
        char low = 'z'; // @29
        int count = 0; // @30
        for (char c : word) { // @31
            if (c < low) { // @32
                low = c; // @33
                count = 0; // @34
            }
            if (c == low) { // @36
                count++; // @37
            }
        }
        return count; // @40
    }
};
%%
auto q=in.words(), w=in.words();
for(const auto& a:{q,w}){
    in.check(!a.empty() && a.size()<=20,"每行 1 至 20 项。");
    for(const auto& s0:a) in.check(!s0.empty() && s0.size()<=10 && all_of(s0.begin(),s0.end(),[](char c){return c>='a' && c<='z';}),"每词 1 至 10 个小写字母。");
}
return s.numSmallerByFrequency(q,w);
