class Solution {
public:
    vector<string> braceExpansionII(const string& expression) { // @5
        int n = int(expression.size()); // @6
        vector<set<string>> sums; // @7
        vector<set<string>> terms; // @8
        for (int i = 0; i <= n; ++i) { // @9
            sums.emplace_back(); // @10
            terms.emplace_back(); // @11
        }
        int depth = 0; // @13
        terms[0].insert(""); // @14
        for (int i = 0; i < n; ++i) { // @15
            char ch = expression[i]; // @16
            if (ch == '{') { // @17
                ++depth; // @18
                sums[depth].clear(); // @19
                terms[depth].clear(); // @20
                terms[depth].insert(""); // @21
            } else { // @22
                if (ch == ',') { // @23
                    sums[depth].insert(terms[depth].begin(), terms[depth].end()); // @24
                    terms[depth].clear(); // @25
                    terms[depth].insert(""); // @26
                } else { // @27
                    set<string> factor; // @28
                    if (ch == '}') { // @29
                        factor.insert(sums[depth].begin(), sums[depth].end()); // @30
                        factor.insert(terms[depth].begin(), terms[depth].end()); // @31
                        --depth; // @32
                    } else { // @33
                        factor.insert(string(1, ch)); // @34
                    }
                    set<string> merged; // @36
                    for (const auto& left : terms[depth]) { // @37
                        for (const auto& right : factor) { // @38
                            merged.insert(left + right); // @39
                        }
                    }
                    terms[depth] = merged; // @42
                }
            }
        }
        const auto& result = terms[0]; // @46
        return vector<string>(result.begin(), result.end()); // @47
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
