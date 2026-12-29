class Solution {
public:
    vector<int> simulate(const vector<int>& ops) { // @5
        vector<int> out; // @6
        deque<int> q; // @7
        unordered_map<int,int> counts; // @8
        int total = 0; // @9
        for (int op:ops) { // @10
            int now = abs(op); // @11
            while (!q.empty() && q.front()<=now-300) { // @12
                int expired = q.front(); q.pop_front(); // @13
                total -= counts.at(expired); counts.erase(expired); // @14
            }
            if (op>0) { // @16
                if (!counts.count(now)) { // @17
                    q.push_back(now); // @18
                }
                counts[now]++; // @20
                total++; // @21
            } else { // @22
                out.push_back(total); // @23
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
