class Solution {
public:
    vector<string> browserHistory(string home, vector<string>& ops, vector<string>& args) { // @5
        int n = int(ops.size()); // @6
        vector<string> out; // @7
        vector<string> pages(n + 1); // @8
        pages[0] = home; // @9
        int pos = 0; // @10
        int last = 0; // @11
        for (int i = 0; i < n; ++i) { // @12
            if (ops[i] == "visit") { // @13
                pos += 1; // @14
                pages[pos] = args[i]; // @15
                last = pos; // @16
            }
            else { // @18
                int steps = stoi(args[i]); // @19
                if (ops[i] == "back") { // @20
                    pos = max(0, pos - steps); // @21
                }
                else { // @23
                    pos = min(last, pos + steps); // @24
                }
                out.push_back(pages[pos]); // @26
            }
        }
        return out; // @29
    }
};
%%
auto h=in.line();auto op=in.words(),args=in.words();
in.check(int(op.size()) == int(args.size()) && int(op.size()) <= 28,"操作数量或参数数量无效。");
in.check(regex_match(h,regex("[a-zA-Z0-9./-]{1,32}")),"首页名无效。");
for(int i=0;i<int(op.size());i++){if(op[i]=="visit")in.check(regex_match(args[i],regex("[a-zA-Z0-9./-]{1,32}")),"页面名无效。");else in.check((op[i]=="back"||op[i]=="forward") && regex_match(args[i],regex("[1-9][0-9]{0,5}|1000000")),"操作或步数无效。");}

return s.browserHistory(h,op,args);
