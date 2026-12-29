class Solution {
public:
    vector<int> replay(int cap, vector<vector<int>>& ops) { // @5
        int n = int(ops.size()); // @6
        vector<int> out; // @7
        vector<int> values(n); // @8
        mutex lock; // @9
        vector<int> buf(cap); // @10
        vector<int> state(3); // @11
        counting_semaphore<6> slots(cap); // @12
        counting_semaphore<6> items(0); // @13
        int i = 0; // @14
        while (i < n) { // @15
            int size = state[2]; // @16
            int type = ops[i][0]; // @17
            bool blocked = (type == 0 && size == cap) || (type == 1 && size == 0); // @18
            int count = blocked ? 2 : 1; // @19
            vector<thread> jobs; // @20
            for (int j = 0; j < count; ++j) { // @21
                int index = i + j; // @22
                jobs.emplace_back([&, index]() { // @23
                    int op = ops[index][0]; // @24
                    if (op == 0) { // @25
                        slots.acquire(); // @26
                    }
                    if (op == 1) { // @28
                        items.acquire(); // @29
                    }
                    unique_lock<mutex> guard(lock); // @31
                    if (op == 0) { // @32
                        buf[state[1]] = ops[index][1]; // @33
                        state[1] = (state[1] + 1) % cap; // @34
                        state[2] += 1; // @35
                    }
                    if (op == 1) { // @37
                        values[index] = buf[state[0]]; // @38
                        state[0] = (state[0] + 1) % cap; // @39
                        state[2] -= 1; // @40
                    }
                    if (op == 2) { // @42
                        values[index] = state[2]; // @43
                    }
                    guard.unlock(); // @45
                    if (op == 0) { // @46
                        items.release(); // @47
                    }
                    if (op == 1) { // @49
                        slots.release(); // @50
                    }
                }); // @52
            }
            for (int j = 0; j < count; ++j) { // @54
                jobs[j].join(); // @55
            }
            for (int j = 0; j < count; ++j) { // @57
                int pos = i + j; // @58
                if (ops[pos][0] != 0) { // @59
                    out.push_back(values[pos]); // @60
                }
            }
            i += count; // @63
        }
        return out; // @65
    }
};
%%
int cap=in.range(in.num(),1,6);auto a=in.grid();
in.check(int(a.size()) <= 18 && (int(a.size()) == 0 || int(a[0].size()) == 2),"每个操作需要两个整数，最多十八条。");
int size=0,pending=-1;for(auto& p:a){int t=p[0];in.check(t>=0 && t<=2 && (t==0 || p[1]==0),"操作格式无效。");if(pending!=-1){in.check(t==1-pending,"阻塞操作后需要紧邻相反操作。");pending=-1;}else if((t==0 && size==cap)||(t==1 && size==0))pending=t;else if(t==0)size++;else if(t==1)size--;}








in.check(pending == -1,"末尾操作会持续等待。");
return s.replay(cap,a);
