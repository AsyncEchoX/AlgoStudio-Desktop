class Solution {
public:
    vector<string> simulate(const vector<string>& ops) { // @5
        int cap = int(ops.size())+1; // @6
        vector<int> prev(cap); // @7
        vector<int> next(cap); // @8
        unordered_map<string,int> count; // @9
        vector<string> out; // @10
        vector<string> first(cap); // @11
        fill(first.begin(),first.end(),""); // @12
        unordered_map<string,string> before; // @13
        unordered_map<string,string> after; // @14
        for (const auto& op:ops) { // @15
            if (op=="min" || op=="max") { // @16
                int f = op=="min" ? next[0] : prev[0]; // @17
                string answer=first[f]; // @18
                out.push_back(answer); // @19
            } else { // @20
                string key=op.substr(1); // @21
                int old=count.count(key)?count.at(key):0; // @22
                int f=old+(op[0]=='+'?1:-1); // @23
                if (f>0 && first[f].empty()) { // @24
                    int l = f>old ? old : prev[old]; // @25
                    int r = next[l]; // @26
                    prev[f] = l; // @27
                    next[f] = r; // @28
                    next[l] = f; // @29
                    prev[r] = f; // @30
                }
                if (old>0) { // @32
                    string a=before.at(key); // @33
                    before.erase(key); // 清除旧前驱。
                    string b=after.at(key); // @34
                    after.erase(key); // 清除旧后继。
                    if (a.empty()) { // @35
                        first[old] = b; // @36
                    } else { // @37
                        after[a]=b; // @38
                    }
                    if (!b.empty()) { // @40
                        before[b]=a; // @41
                    }
                    if (first[old].empty()) { // @43
                        next[prev[old]] = next[old]; // @44
                        prev[next[old]] = prev[old]; // @45
                    }
                }
                if (f>0) { // @48
                    count[key]=f; // @49
                    string b=first[f]; // @50
                    if (!b.empty()) { // @51
                        before[b]=key; // @52
                    }
                    before[key]=""; // @54
                    after[key]=b; // @55
                    first[f] = key; // @56
                } else { // @57
                    count.erase(key); // @58
                }
            }
        }
        return out; // @62
    }
};
%%
auto ops=in.words();
in.check(ops.size()<=60,"最多 60 个指令。");
unordered_map<string,int> counts;
for(auto& op:ops){
    if(op=="min" || op=="max") continue;
    in.check(op.size()>=2 && op.size()<=11 && (op[0]=='+' || op[0]=='-') && all_of(op.begin()+1,op.end(),[](char x){return x>='a' && x<='z';}),"键为 1 至 10 个小写字母。");
    counts[op.substr(1)]+=op[0]=='+'?1:-1;
    in.check(counts[op.substr(1)]>=0,"不能减少不存在的键。");
}
auto out=s.simulate(ops);
for(auto& v:out) if(v.empty()) v="-";
return out;
