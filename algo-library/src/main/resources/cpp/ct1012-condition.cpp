class Solution {
public:
    vector<int> replay(int cap, vector<vector<int>>& ops) { // @5
        int n = int(ops.size()); // @6
        vector<int> out; // @7
        vector<int> values(n); // @8
        mutex lock; // @9
        deque<int> q; // @10
        condition_variable ready; // @11
        int i = 0; // @12
        while (i < n) { // @13
            int size = int(q.size()); // @14
            int type = ops[i][0]; // @15
            bool blocked = (type == 0 && size == cap) || (type == 1 && size == 0); // @16
            int count = blocked ? 2 : 1; // @17
            vector<thread> jobs; // @18
            for (int j = 0; j < count; ++j) { // @19
                int index = i + j; // @20
                jobs.emplace_back([&, index]() { // @21
                    int op = ops[index][0]; // @22
                    unique_lock<mutex> guard(lock); // @23
                    if (op == 0) { // @24
                        while (int(q.size()) == cap) { // @25
                            ready.wait(guard); // @26
                        }
                        q.push_back(ops[index][1]); // @28
                        ready.notify_all(); // @29
                    }
                    if (op == 1) { // @31
                        while (q.empty()) { // @32
                            ready.wait(guard); // @33
                        }
                        values[index] = q.front(); q.pop_front(); // @35
                        ready.notify_all(); // @36
                    }
                    if (op == 2) { // @38
                        values[index] = int(q.size()); // @39
                    }
                    guard.unlock(); // @41
                }); // @42
            }
            for (int j = 0; j < count; ++j) { // @44
                jobs[j].join(); // @45
            }
            for (int j = 0; j < count; ++j) { // @47
                int pos = i + j; // @48
                if (ops[pos][0] != 0) { // @49
                    out.push_back(values[pos]); // @50
                }
            }
            i += count; // @53
        }
        return out; // @55
    }
};
%%
int cap=in.range(in.num(),1,6);auto a=in.grid();
in.check(int(a.size()) <= 18 && (int(a.size()) == 0 || int(a[0].size()) == 2),"每个操作需要两个整数，最多十八条。");
int size=0,pending=-1;for(auto& p:a){int t=p[0];in.check(t>=0 && t<=2 && (t==0 || p[1]==0),"操作格式无效。");if(pending!=-1){in.check(t==1-pending,"阻塞操作后需要紧邻相反操作。");pending=-1;}else if((t==0 && size==cap)||(t==1 && size==0))pending=t;else if(t==0)size++;else if(t==1)size--;}








in.check(pending == -1,"末尾操作会持续等待。");
return s.replay(cap,a);
