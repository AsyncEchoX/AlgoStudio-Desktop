class Solution {
public:
    vector<int> queries(const vector<string>& book,const vector<string>& asks) { // @5
        vector<int> out(asks.size()); // @6
        for (int i=0;i<int(asks.size());i++) { // @7
            const string& word = asks[i]; // @8
            for (const auto& x:book) { // @9
                if (word==x) { // @10
                    out[i]++; // @11
                }
            }
        }
        return out; // @15
    }
};
%%
auto book=in.words(), asks=in.words();
for(const auto& seq:{book,asks}){
    in.check(seq.size()<=40,"每行至多 40 个词。");
    for(const auto& x:seq) in.check(!x.empty() && x.size()<=16 && all_of(x.begin(),x.end(),[](char c){return c>='a' && c<='z';}),"每个单词由 1 至 16 个小写字母组成。");
}
return s.queries(book,asks);
