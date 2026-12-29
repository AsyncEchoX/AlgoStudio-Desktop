class Solution {
public:
    vector<string> simulate(const vector<string>& ops) { // @5
        int cap = int(ops.size())+1; // @6
        vector<int> prev(cap); // @7
        vector<int> next(cap); // @8
        unordered_map<string,int> count; // @9
        vector<string> out; // @10
        vector<vector<string>> buckets; // @11
        for (int i=0;i<cap;i++) { // @12
            buckets.emplace_back(); // @13
        }
        unordered_map<string,int> pos; // @15
        for (const auto& op:ops) { // @16
            if (op=="min" || op=="max") { // @17
                int f = op=="min" ? next[0] : prev[0]; // @18
                string answer=f==0?"":buckets[f][0]; // @19
                out.push_back(answer); // @20
            } else { // @21
                string key=op.substr(1); // @22
                int old=count.count(key)?count.at(key):0; // @23
                int f=old+(op[0]=='+'?1:-1); // @24
                if (f>0 && buckets[f].empty()) { // @25
                    int l = f>old ? old : prev[old]; // @26
                    int r = next[l]; // @27
                    prev[f] = l; // @28
                    next[f] = r; // @29
                    next[l] = f; // @30
                    prev[r] = f; // @31
                }
                if (old>0) { // @33
                    auto& row=buckets[old]; // @34
                    int i=pos.at(key); // @35
                    string last=row.back(); // @36
                    row[i]=last; // @37
                    pos[last]=i; // @38
                    row.pop_back(); // @39
                    pos.erase(key); // @40
                    if (row.empty()) { // @41
                        next[prev[old]] = next[old]; // @42
                        prev[next[old]] = prev[old]; // @43
                    }
                }
                if (f>0) { // @46
                    count[key]=f; // @47
                    pos[key]=int(buckets[f].size()); // @48
                    buckets[f].push_back(key); // @49
                } else { // @50
                    count.erase(key); // @51
                }
            }
        }
        return out; // @55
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
