class Solution {
public:
    int maxLength(const vector<string>& words) { // @5
        int best = visit(words,0,""); // @6
        return best; // @7
    }
    int visit(const vector<string>& words,int i,const string& text) { // @9
        if (i==int(words.size())) { // @10
            return int(text.size()); // @11
        }
        int best = visit(words,i+1,text); // @13
        string next = text+words[i]; // @14
        int unique = set<char>(next.begin(),next.end()).size(); // @15
        if (unique==int(next.size())) { // @16
            int take = visit(words,i+1,next); // @17
            best = max(best,take); // @18
        }
        return best; // @20
    }
};
%%
auto a=in.words();
in.check(a.size()>=1 && a.size()<=7,"课堂输入 1 至 7 个单词。");
for(const auto& x:a) in.check(!x.empty() && x.size()<=12 && all_of(x.begin(),x.end(),[](char c){return c>='a' && c<='z';}),"每词 1 至 12 个小写字母。");
return s.maxLength(a);
