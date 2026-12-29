class Solution {
public:
    vector<bool> queries(const vector<string>& book,const vector<string>& asks) { // @5
        buildDict(book); // @6
        vector<bool> out; // @7
        for (const auto& word:asks) { // @8
            bool ok = search(word); // @9
            out.push_back(ok); // @10
        }
        return out; // @12
    }
    vector<string> words; // @14
    void buildDict(const vector<string>& book) { // @15
        words = book; // @16
    }
    bool search(const string& w) { // @18
        for (const auto& x:words) { // @19
            if (x.size()==w.size()) { // @20
                int diff = 0; // @21
                for (int i=0;i<int(w.size());i++) { // @22
                    if (w[i]!=x[i]) { // @23
                        diff++; // @24
                        if (diff>1) { // @25
                            break; // @26
                        }
                    }
                }
                if (diff==1) { // @30
                    return true; // @31
                }
            }
        }
        return false; // @35
    }
};
%%
auto book=in.words(), asks=in.words();
for(const auto& seq:{book,asks}){
    in.check(seq.size()<=12,"每行至多 12 个词。");
    for(const auto& x:seq) in.check(!x.empty() && x.size()<=10 && all_of(x.begin(),x.end(),[](char c){return c>='a' && c<='z';}),"每个单词由 1 至 10 个小写字母组成。");
}
in.check(!book.empty() && set<string>(book.begin(),book.end()).size()==book.size(),"字典要求非空且不重复。");
return s.queries(book,asks);
