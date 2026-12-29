class Solution {
public:
    vector<string> braceExpansionII(const string& expression) { // @5
        int n = int(expression.size()); // @6
        vector<string> pending; // @7
        pending.push_back(expression); // @8
        set<string> result; // @9
        while (!pending.empty()) { // @10
            string text = pending.back(); pending.pop_back(); // @11
            int l = -1; // @12
            int r = 0; // @13
            while (r < int(text.size()) && text[r] != '}') { // @14
                if (text[r] == '{') { // @15
                    l = r; // @16
                }
                ++r; // @18
            }
            if (r == int(text.size())) { // @20
                result.insert(text); // @21
            } else { // @22
                string prefix = text.substr(0, l); // @23
                string suffix = text.substr(r + 1); // @24
                int start = l + 1; // @25
                for (int i = start; i <= r; ++i) { // @26
                    if (i == r || text[i] == ',') { // @27
                        string item = text.substr(start, i - start); // @28
                        pending.push_back(prefix + item + suffix); // @29
                        start = i + 1; // @30
                    }
                }
            }
        }
        return vector<string>(result.begin(), result.end()); // @35
    }
};
%%
auto text=in.line();
in.range(int(text.size()),1,40);
int depth=0, count=0;
vector<int> parts(41);
bool ready=false;
for(char ch:text){
    if(ch=='{'){parts[++depth]=0; ready=false;}
    else if(ch==','){
        in.check(depth>0 && ready && ++count<=8,"逗号应位于括号内且不超过八个。");
        ++parts[depth]; ready=false;
    }else if(ch=='}'){
        in.check(depth>0 && ready && parts[depth]>0,"每组应有至少两项。");
        --depth;
    }else{
        in.check(ch>='a' && ch<='z',"需要小写字母。");
        ready=true;
    }
}
in.check(ready && depth==0,"请补全表达式。");
return s.braceExpansionII(text);
