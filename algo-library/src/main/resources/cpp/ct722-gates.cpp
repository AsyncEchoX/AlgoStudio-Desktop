class Solution {
public:
    string zeroEvenOdd(int n) { // @5
        int size = 2 * n; // @6
        vector<int> owner(size); // @7
        for (int i = 0; i < size; ++i) { // @8
            owner[i] = i % 2 == 0 ? 0 : 1 + (i / 2) % 2; // @9
        }
        vector<string> log; // @11
        array<binary_semaphore, 3> gates = {binary_semaphore(0), binary_semaphore(0), binary_semaphore(0)}; // @12
        gates[owner[0]].release(); // @14
        vector<thread> jobs; // @15
        for (int r = 0; r < 3; ++r) { // @16
            int role = r; // @17
            jobs.emplace_back([&, role]() { // @18
                for (int i = 0; i < size; ++i) { // @19
                    if (owner[i] != role) { // @20
                        continue; // @21
                    }
                    gates[role].acquire(); // @23
                    string token = role == 0 ? "0" : to_string(i / 2 + 1); // @24
                    log.push_back(token); // @25
                    if (i + 1 < size) { // @26
                        gates[owner[i + 1]].release(); // @27
                    }
                }
            }); // @30
        }
        for (auto& job : jobs) { // @32
            job.join(); // @33
        }
        string out; // @35
        for (int i = 0; i < size; ++i) { // @36
            out += log[i]; // @37
        }
        return out; // @39
    }
};
%%
int n=in.range(in.num(),1,20);
return s.zeroEvenOdd(n);
