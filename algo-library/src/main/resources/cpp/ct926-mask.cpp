class Solution {
public:
    int maxLength(const vector<string>& words) { // @5
        vector<int> states; // @6
        states.push_back(0); // @7
        int best = 0; // @8
        for (const auto& word:words) { // @9
            int mask = 0; // @10
            for (char c:word) { // @11
                int bit = 1<<(c-'a'); // @12
                if ((mask&bit)!=0) { // @13
                    mask = 0; // @14
                    break; // @15
                }
                mask |= bit; // @17
            }
            if (mask!=0) { // @19
                int limit = states.size(); // @20
                for (int i=0;i<limit;i++) { // @21
                    int old = states[i]; // @22
                    if ((old&mask)==0) { // @23
                        int joined = old|mask; // @24
                        states.push_back(joined); // @25
                        best = max(best,popcount(unsigned(joined))); // @26
                    }
                }
            }
        }
        return best; // @31
    }
};
%%
auto a=in.words();
in.check(a.size()>=1 && a.size()<=7,"课堂输入 1 至 7 个单词。");
for(const auto& x:a) in.check(!x.empty() && x.size()<=12 && all_of(x.begin(),x.end(),[](char c){return c>='a' && c<='z';}),"每词 1 至 12 个小写字母。");
return s.maxLength(a);
