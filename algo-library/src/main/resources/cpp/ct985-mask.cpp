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
    unordered_map<string,int> masks; // @14
    void buildDict(const vector<string>& book) { // @15
        masks.clear(); // @16
        for (const auto& w:book) { // @17
            for (int i=0;i<int(w.size());i++) { // @18
                string key = w.substr(0,i)+"*"+w.substr(i+1); // @19
                int bit = 1<<(w[i]-'a'); // @20
                masks[key] |= bit; // @21
            }
        }
    }
    bool search(const string& w) { // @25
        for (int i=0;i<int(w.size());i++) { // @26
            string key = w.substr(0,i)+"*"+w.substr(i+1); // @27
            int bit = 1<<(w[i]-'a'); // @28
            int choices = masks.count(key)?masks.at(key):0; // @29
            if ((choices|bit)!=bit) { // @30
                return true; // @31
            }
        }
        return false; // @34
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
