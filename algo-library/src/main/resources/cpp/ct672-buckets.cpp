class Solution {
public:
    vector<int> numSmallerByFrequency(const vector<string>& q,const vector<string>& words) { // @5
        vector<int> out(q.size()); // @6
        vector<int> bins(12); // @7
        for (const auto& w : words) { // @8
            int f = visit(w); // @9
            bins[f]++; // @10
        }
        for (int i = 10; i >= 1; i--) { // @12
            bins[i] += bins[i+1]; // @13
        }
        for (int i = 0; i < int(q.size()); i++) { // @15
            int k = visit(q[i]); // @16
            out[i] = bins[k+1]; // @17
        }
        return out; // @19
    }
    int visit(const string& word) { // @21
        char low = 'z'; // @22
        int count = 0; // @23
        for (char c : word) { // @24
            if (c < low) { // @25
                low = c; // @26
                count = 0; // @27
            }
            if (c == low) { // @29
                count++; // @30
            }
        }
        return count; // @33
    }
};
%%
auto q=in.words(), w=in.words();
for(const auto& a:{q,w}){
    in.check(!a.empty() && a.size()<=20,"每行 1 至 20 项。");
    for(const auto& s0:a) in.check(!s0.empty() && s0.size()<=10 && all_of(s0.begin(),s0.end(),[](char c){return c>='a' && c<='z';}),"每词 1 至 10 个小写字母。");
}
return s.numSmallerByFrequency(q,w);
