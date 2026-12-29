class Solution {
public:
    vector<string> getValidT9Words(const string& num,const vector<string>& words) { // @5
        vector<string> out; // @6
        int n=num.size(); // @7
        string keys="22233344455566677778889999"; // @8
        for (const string& word:words) { // @9
            if (int(word.size())==n) { // @10
                int i=0; // @11
                while (i<n) { // @12
                    int code=word[i]-'a'; // @13
                    if (keys[code]!=num[i]) { // @14
                        break; // @15
                    }
                    i++; // @17
                }
                if (i==n) { // @19
                    out.push_back(word); // @20
                }
            }
        }
        return out; // @24
    }
};
%%
string a=in.line();
auto words=in.words();
auto valid=[](const string& w){return all_of(w.begin(),w.end(),[](char ch){return ch>='a' && ch<='z';});};
in.check(!a.empty() && a.size()<=24 && all_of(a.begin(),a.end(),[](char ch){return ch>='2' && ch<='9';}) && words.size()<=20,"首行输入 1 至 24 个数字 2 至 9，词数至多 20。");
for(const auto& w:words) in.check(!w.empty() && w.size()<=24 && valid(w),"单词为 1 至 24 个小写字母。");
return s.getValidT9Words(a,words);
