class Solution {
public:
    vector<string> expand(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<string> groups; // @7
        int pos = 0; // @8
        while (pos < n) { // @9
            string choices = ""; // @10
            if (s[pos] == '{') { // @11
                ++pos; // @12
                while (s[pos] != '}') { // @13
                    if (s[pos] != ',') { // @14
                        choices += s[pos]; // @15
                    }
                    ++pos; // @17
                }
                string letters = choices; // @19
                sort(letters.begin(), letters.end()); // @20
                choices = letters; // @21
            } else { // @22
                choices += s[pos]; // @23
            }
            groups.push_back(choices); // @25
            ++pos; // @26
        }
        vector<string> ans; // @28
        ans.push_back(""); // @29
        for (const auto& group : groups) { // @30
            vector<string> next; // @31
            for (const auto& old : ans) { // @32
                for (int i = 0; i < int(group.size()); ++i) { // @33
                    next.push_back(old + group[i]); // @34
                }
            }
            ans.swap(next); // @37
        }
        return ans; // @39
    }
};
%%
auto text=in.line();
int n=in.range(int(text.size()),1,48), count=1;
for(int i=0;i<n;){
    char c=text[i++];
    if(c=='{'){
        set<char> seen;
        while(true){
            in.check(i+1<n,"需要字母和结束括号。");
            char v=text[i++];
            in.check(v>='a'&&v<='z'&&seen.insert(v).second,"组内只允许不重复的小写字母。");
            char sep=text[i++];
            if(sep=='}') break;
            in.check(sep==',',"需要逗号。");
        }
        count*=int(seen.size());
        in.range(count,1,96);
    } else in.check(c>='a'&&c<='z',"请输入合法分组。");
}
return s.expand(text);
