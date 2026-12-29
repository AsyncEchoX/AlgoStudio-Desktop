class Solution {
public:
    string zeroEvenOdd(int n) { // @5
        int size = 2 * n; // @6
        vector<int> owner(size); // @7
        for (int i = 0; i < size; ++i) { // @8
            owner[i] = i % 2 == 0 ? 0 : 1 + (i / 2) % 2; // @9
        }
        vector<string> log; // @11
        mutex lock; // @12
        condition_variable ready; // @13
        int turn = 0; // @14
        vector<thread> jobs; // @15
        for (int r = 0; r < 3; ++r) { // @16
            int role = r; // @17
            jobs.emplace_back([&, role]() { // @18
                for (int i = 0; i < size; ++i) { // @19
                    if (owner[i] != role) { // @20
                        continue; // @21
                    }
                    unique_lock<mutex> guard(lock); // @23
                    while (turn != i) { // @24
                        ready.wait(guard); // @25
                    }
                    string token = role == 0 ? "0" : to_string(i / 2 + 1); // @27
                    log.push_back(token); // @28
                    ++turn; // @29
                    ready.notify_all(); // @30
                    guard.unlock(); // @31
                }
            }); // @33
        }
        for (auto& job : jobs) { // @35
            job.join(); // @36
        }
        string out; // @38
        for (int i = 0; i < size; ++i) { // @39
            out += log[i]; // @40
        }
        return out; // @42
    }
};
%%
int n=in.range(in.num(),1,20);
return s.zeroEvenOdd(n);
