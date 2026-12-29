class Solution {
public:
    vector<vector<int>> dine(int n) { // @5
        int size = 25 * n; // @6
        vector<vector<int>> log(size, vector<int>(3)); // @7
        array<mutex,5> forks; // @8
        vector<thread> jobs; // @10
        for (int i = 0; i < 5; ++i) { // @11
            int p = i; // @12
            jobs.emplace_back([&, p]() { // @13
                int left = (p + 1) % 5; // @14
                int right = p; // @15
                for (int turn = 0; turn < n; ++turn) { // @16
                    int low = min(left, right); // @17
                    int high = max(left, right); // @18
                    forks[low].lock(); // @19
                    forks[high].lock(); // @20
                    int base = (p * n + turn) * 5; // @21
                    log[base+0] = {p,1,1}; // @22
                    log[base+1] = {p,2,1}; // @23
                    log[base+2] = {p,0,3}; // @24
                    log[base+3] = {p,1,2}; // @25
                    log[base+4] = {p,2,2}; // @26
                    forks[high].unlock(); // @27
                    forks[low].unlock(); // @28
                }
            }); // @30
        }
        for (auto& job : jobs) { // @32
            job.join(); // @33
        }
        for (int i = 0; i < size; ++i) { // @35
            const auto& action = log[i]; // @36
        }
        return log; // @38
    }
};
%%
int n=in.range(in.num(),1,4);
return s.dine(n);
