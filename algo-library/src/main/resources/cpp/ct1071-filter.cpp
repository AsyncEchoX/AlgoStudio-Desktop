class Solution {
public:
    vector<string> getValidT9Words(const string& num,const vector<string>& words) { // @5
        vector<string> out; // @6
        int n=num.size(); // @7
        array<string,8> groups={"abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"}; // @8
        for (const string& word:words) { // @9
            if (int(word.size())==n) { // @10
                out.push_back(word); // @11
            }
        }
        for (int i=0;i<n;i++) { // @14
            const string& group=groups[num[i]-'2']; // @15
            int write=0; // @16
            for (int j=0;j<int(out.size());j++) { // @17
                if (group.find(out[j][i])!=string::npos) { // @18
                    out[write]=out[j]; // @19
                    write++; // @20
                }
            }
            out.resize(write); // @23
        }
        return out; // @25
    }
};
%%
string a=in.line();
auto words=in.words();
auto valid=[](const string& w){return all_of(w.begin(),w.end(),[](char ch){return ch>='a' && ch<='z';});};
in.check(!a.empty() && a.size()<=24 && all_of(a.begin(),a.end(),[](char ch){return ch>='2' && ch<='9';}) && words.size()<=20,"首行输入 1 至 24 个数字 2 至 9，词数至多 20。");
for(const auto& w:words) in.check(!w.empty() && w.size()<=24 && valid(w),"单词为 1 至 24 个小写字母。");
return s.getValidT9Words(a,words);
