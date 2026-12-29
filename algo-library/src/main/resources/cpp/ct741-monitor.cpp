class Solution {
public:
    vector<vector<int>> dine(int n) { // @5
        int size = 25 * n; // @6
        vector<vector<int>> log(size, vector<int>(3)); // @7
        vector<int> busy(5); // @8
        mutex lock; // @9
        condition_variable ready; // @10
        vector<thread> jobs; // @11
        for (int i = 0; i < 5; ++i) { // @12
            int p = i; // @13
            jobs.emplace_back([&, p]() { // @14
                int left = (p + 1) % 5; // @15
                int right = p; // @16
                for (int turn = 0; turn < n; ++turn) { // @17
                    unique_lock<mutex> guard(lock); // @18
                    while (busy[left] == 1 || busy[right] == 1) { // @19
                        ready.wait(guard); // @20
                    }
                    busy[left] = busy[right] = 1; // @22
                    guard.unlock(); // @23
                    int base = (p * n + turn) * 5; // @24
                    log[base+0] = {p,1,1}; // @25
                    log[base+1] = {p,2,1}; // @26
                    log[base+2] = {p,0,3}; // @27
                    log[base+3] = {p,1,2}; // @28
                    log[base+4] = {p,2,2}; // @29
                    guard.lock(); // @30
                    busy[left] = busy[right] = 0; // @31
                    ready.notify_all(); // @32
                    guard.unlock(); // @33
                }
            }); // @35
        }
        for (auto& job : jobs) { // @37
            job.join(); // @38
        }
        for (int i = 0; i < size; ++i) { // @40
            const auto& action = log[i]; // @41
        }
        return log; // @43
    }
};
%%
int n=in.range(in.num(),1,4);
return s.dine(n);
