class Solution {
public:
    vector<int> simulate(const vector<int>& ops) { // @5
        vector<int> out; // @6
        vector<int> log; // @7
        for (int op:ops) { // @8
            int now = abs(op); // @9
            if (op>0) { // @10
                log.push_back(now); // @11
            } else { // @12
                int l = 0; // @13
                int r = log.size(); // @14
                while (l<r) { // @15
                    int m = (l+r)/2; // @16
                    if (log[m]<=now-300) { // @17
                        l = m+1; // @18
                    } else { // @19
                        r = m; // @20
                    }
                }
                out.push_back(int(log.size())-l); // @23
            }
        }
        return out; // @26
    }
};
%%
auto ops=in.ints();
in.check(ops.size()<=60,"至多 60 条指令。");
int last=1;
for(int x:ops){ in.range(x,-1000000000,1000000000);
last=in.range(abs(x),last,1000000000);
} return s.simulate(ops);
